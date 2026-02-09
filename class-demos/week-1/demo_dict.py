# demo_dict.py

params = {"dt": 0.01, "T": 10.0, "method": "RK4"}
print(f'The time step is {params['dt']} s')
params["TotalSteps"] = int(params["T"] / params["dt"]) 

print(params.items())