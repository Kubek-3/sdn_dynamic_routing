#!/usr/bin/env python
import os

from mininet.net import Mininet
from mininet.cli import CLI
from mininet.link import TCLink
from mininet.log import setLogLevel

from project_topology import MyTopo, STPBridge

os.chdir(os.path.dirname(os.path.abspath(__file__)))
setLogLevel('info')

net = Mininet(topo=MyTopo(bw=10, max_queue_size=100), switch=STPBridge,
              controller=None, link=TCLink, autoSetMacs=True)
net.start()
net.waitConnected()
CLI(net, script='traffic/start.mn')
CLI(net)
os.system('pkill ITGSend; pkill ITGRecv')
net.stop()
