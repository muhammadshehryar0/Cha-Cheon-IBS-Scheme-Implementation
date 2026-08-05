from charm.toolbox.pairinggroup import PairingGroup,ZR,G1,pair
from charm.toolbox.hash_module import Hash

P = None
group = None
master_secret = None
master_public_key = None

def setup():
    global P,G1,group,master_public_key,master_secret
    group = PairingGroup('SS512')
    master_secret = group.random(ZR)
    P = group.random(G1)
    master_public_key = master_secret*P
    return master_secret,master_public_key

def Extraction(identity,master_secret):
    user_id_points = group.hash(identity,G1)
    user_privte_key = master_secret*user_id_points
    return user_privte_key

def sign(private_key,message,identity):
    user_id_points = group.hash(identity,G1)
    r = group.random(ZR)
    U = r*user_id_points
    h = group.hash((message,U),ZR)
    V = (r+h) * private_key
    return (U,V)

def verify(identity,message,signature):
    U,V = signature
    user_id_points = group.hash(identity,G1)
    h = group.hash((message,U),ZR)
    lhs = pair(P,V)
    rhs = pair(master_public_key,U+(h*user_id_points))
    if lhs == rhs:
        print("Signature is valid.")
    else:
        print("Signature is invalid.")
        
def signature_size(signature):
    U,V = signature
    u_bytes = len(str(U))
    v_bytes = len(str(V))
    signature_size = u_bytes+v_bytes
    return signature_size

def main():
    print("="*80)
    print("Welcome to the Cha-Cheon IBS scheme implementation presentation by Shehryar")    
    print("="*80)
    #Setup
    
    ms,Ppub = setup()
    
    #Key_Genaration
    identity = b"muhammadshehryarq2@gmail.com"
    private_key = Extraction(identity,ms)
    
    #Signature_Generation
    message = b"Hello I am shehryar, I am implementing Cha-Cheon IBS scheme in python using Charm-Crypto library."
    signature = sign(private_key,message,identity)
    
    #Signture_Verification
    verify(identity,message,signature)
    
    #Signature_Size
    size_of_signature = signature_size(signature)
    print("Signture Size is: ",size_of_signature," bytes")

if __name__=="__main__":
    main() 
