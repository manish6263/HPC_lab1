import os
import shutil

# Define the path to the gem5 binary
gem5_path = '~/Downloads/gem5/build/X86/gem5.opt'

start_freq = 600
end_freq = 3300
step_size = 200

# cpu_types = ['TimingSimpleCPU', 'MinorCPU', 'AtomicSimpleCPU']
cpu_types = ['O3CPU']

# memory_systems = ['DDR3_1600_8x8', 'DDR4_2400_8x8', 'DDR3_2133_8x8']
# memory_systems = ['DDR3_1600_8x8']
memory_systems = ['DDR3_1600_8x8', 'DDR3_2133_8x8', 'DDR4_2400_8x8', 'DDR5_4400_4x8', 'LPDDR2_S4_1066_1x32', 'LPDDR3_1600_1x32', 'LPDDR5_5500_1x16_8B_BL32', 'HBM_1000_4H_1x64']

# Looping over CPU types, memory systems, and frequencies to run gem5 simulations
for cpu_type in cpu_types:
    for memory_system in memory_systems:
        for freq in range(start_freq, end_freq + step_size, step_size):
            custom_stats_dir = "./Stats/" + "".join([cpu_type, "_", memory_system, "_", str(freq), "_"])
            os.makedirs(custom_stats_dir, exist_ok=True)

            # Constructing the gem5 command line
            cmd = [
                gem5_path,
                '-d ' + custom_stats_dir,
                'config.py', 
                '--cpu-type=' + cpu_type,
                '--cpu-clock=' + str(freq),
                '--mem-type=' + memory_system,
            ]

            # Run the command
            os.system(' '.join(cmd))
