with open("logs(1).txt" , "r" ) as file :
    logs = file.readlines () 



    for line in logs:
     if "Error" in line:


        parts = line.split()

    timestamp = parts[0] + " " + parts[1]    
    message = " ".join(parts[3:])
    errors.append((timestamp, message))

    total_errors = len(errors)

    total_errors =4



     

