cd [file dirname [info script]]
set proj_name "del_project"
create_project $proj_name $proj_name -part xc7a100tcsg324-1
file mkdir $proj_name/$proj_name.srcs/sources_1
add_files -fileset sources_1 delitel.v
update_compile_order -fileset sources_1
file mkdir $proj_name/$proj_name.srcs/constrs_1
add_files -fileset constrs_1 ccs.xdc
import_files -fileset constrs_1 ccs.xdc
launch_runs impl_1 -to_step write_bitstream -jobs 16
wait_on_run impl_1