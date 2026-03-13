def GetIP():
   user_ip = input("Enter your host IP address: ").split(".")
   return user_ip

def IP_to_Binary(IP:list):
   binary_IP = []

   if "/" in IP[-1]:
      last_octet, cidr = IP[-1].split("/")
      IP[-1] = last_octet

   for octet in IP:
      octet = int(octet)
      binary_octet = format(octet, "08b")
      binary_IP.append(binary_octet)
   
   return binary_IP


def Get_Convert_Subnet(IP:list):

   if "/" in IP[-1]:
      last_octet, cidr = IP[-1].split("/")
      IP[-1] = last_octet
      prefix = int(cidr)
      mask = "1"*prefix + "0"*(32-prefix)
      binary_subnet = [mask[0:8],mask[8:16],mask[16:24],mask[24:32]]

   else:
        user_subnet = input("Enter subnet prefix or mask: ")

        if "." in user_subnet:  # user entered full mask
            user_subnet = user_subnet.split(".")

            binary_mask = []
            for octet in user_subnet:
                binary_mask.append(format(int(octet), "08b"))

            binary_subnet = binary_mask

        else:  # user entered prefix
            prefix = int(user_subnet)
            mask = "1"*prefix + "0"*(32-prefix)
            binary_subnet = [mask[0:8],mask[8:16],mask[16:24],mask[24:32]]

   return binary_subnet


def ANDing(binary_IP:list, binary_subnet:list):

    binary_Network = []

    for i in range(4):                 # loop catching octets
        result_octet = ""

        for j in range(8):             # loop catching bits
            if binary_IP[i][j] == "1" and binary_subnet[i][j] == "1":
                result_octet += "1"
            else:
                result_octet += "0"

        binary_Network.append(result_octet)

    return binary_Network
   
def show_Network_Address(binary_network:list):

   network_address = []

   for octet in binary_network:
      decimal_octet = int(octet, 2)
      network_address.append(str(decimal_octet))

   network_address = ".".join(network_address)

   print("Network Address:", network_address)
    
def main():
    user_ip = GetIP()
    binary_ip = IP_to_Binary(user_ip.copy())
    binary_subnet = Get_Convert_Subnet(user_ip)
    binary_network = ANDing(binary_ip, binary_subnet)
    show_Network_Address(binary_network)

if __name__ == "__main__":
    main()
