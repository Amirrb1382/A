R_comp = 4 # array
R_turb = 1.7 # array
eff_comp = 0.78 # array
eff_turb = 0.85 # array 
comp_corrected_speed = [1268,2114,2357,2960,3382,3805,4017,4228,4440] ### corrected_speed_lines_of_compressor
turb_corrected_speed = [834,1112,1389,1528,1667,1806,1945,2084] ### corrected_speed_lines_of_turbine
comp_corrected_flow = 9E-05 #array
turb_corrected_flow = 9E-05 #array
To_1 = 288.15 
Po_1 = 101
eff_mec = 0.99
Cp_air = 1.005
Cp_gas = 1.14
gamma_air = 1.4
gamma_gas = 1.33
R_CC = 0.95
w_diff = [9999999999999]
R_running_comp = [0]*51 
running_corrected_flow_comp = [0]*51 
R_running_turb = [0]*51
running_corrected_flow_turb = [0]*51 
line_number = 0
### Main_Loop
for rpm in range(23000,74000,1000):    ### rpm_selection
    W_diff = 999999
    ### Compressor
    selected_corrected_speed_comp = rpm/To_1**0.5
    i=0
    while selected_corrected_speed_comp>comp_corrected_speed[i] :
        i+=1
    for j in range(20):              ### compressor_point_selection
        R_point_comp = R_comp[i-1][j]+(R_comp[i][j]-R_comp[i-1][j])/(comp_corrected_speed[i]-comp_corrected_speed[i-1])*(selected_corrected_speed_comp-comp_corrected_speed[i-1])
        corrected_flow_point_comp = comp_corrected_flow[i-1][j]+(comp_corrected_flow[i][j]-comp_corrected_flow[i-1][j])/(comp_corrected_speed[i]-comp_corrected_speed[i-1])*(selected_corrected_speed_comp-comp_corrected_speed[i-1])
        eff_point_comp = eff_comp[i-1][j]+(eff_comp[i][j]-eff_comp[i-1][j])/(comp_corrected_speed[i]-comp_corrected_speed[i-1])*(selected_corrected_speed_comp-comp_corrected_speed[i-1])
        Po_2 = Po_1*R_point_comp          ### output_pressure_of_compressor
        delta_To_comp = To_1/eff_point_comp*(R_point_comp**((gamma_air-1)/gamma_air)-1)   ### total_temperature_diff_of_compressor
        m1 = corrected_flow_point_comp*Po_1/(To_1**0.5)  ### m_dot_entering_compressor
        W_comp = Cp_air*delta_To_comp*m1    ### work_done_by_compressor
        
        ### Recuperator
        
        ### Combustion_Chamber
        To_3 = 1200
        Po_3 = Po_2*R_CC ### output_pressure_of_burner
        
        
        ### Turbine
        selected_corrected_speed_turb = rpm/To_3**0.5
        z=0
        while selected_corrected_speed_turb>turb_corrected_speed[z] :
            z+=1
        for k in range(20):     ### turbine_point_selection
            R_point_turb = R_turb[z-1][k]+(R_turb[z][k]-R_turb[z-1][k])/(turb_corrected_speed[z]-turb_corrected_speed[z-1])*(selected_corrected_speed_turb-turb_corrected_speed[z-1])
            corrected_flow_point_turb = turb_corrected_flow[z-1][k]+(turb_corrected_flow[z][k]-turb_corrected_flow[z-1][k])/(turb_corrected_speed[z]-turb_corrected_speed[z-1])*(selected_corrected_speed_turb-turb_corrected_speed[z-1])
            eff_point_turb = eff_turb[z-1][k]+(eff_turb[z][k]-eff_turb[z-1][k])/(turb_corrected_speed[z]-turb_corrected_speed[z-1])*(selected_corrected_speed_turb-turb_corrected_speed[z-1])
            delta_To_turb = eff_point_turb*To_3*(1-(1/R_point_turb)**(gamma_gas-1/gamma_gas))  ### total_temperature_diff_of_turbine
            Po_4 = Po_3/R_point_turb   ### output_pressure_of_turbine
            m3 = corrected_flow_point_turb*Po_3/(To_3**0.5)  ### m_dot_entering_turbine
            W_turb = eff_mec*Cp_gas*delta_To_turb*m3    ### work_recieved_by_turbine
            if (abs(W_turb-W_comp)<W_diff):
                W_diff = abs(W_turb-W_comp)
                R_running_comp[line_number] = R_point_comp
                R_running_turb[line_number] = R_point_turb
                running_corrected_flow_comp[line_number] = corrected_flow_point_comp
                running_corrected_flow_turb[line_number] = corrected_flow_point_turb
    line_number+=1