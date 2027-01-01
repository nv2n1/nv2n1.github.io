---
title: "kysdk_Net(3)"
name: "kysdk_net"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kysdk_net/"
description: "kysdk.Net – 获取网络信息 主要用来获取指定网络端口的状态、区间端口状态、网关信息、防火墙信息"
---

<p>kysdk.Net – 获取网络信息 主要用来获取指定网络端口的状态、区间端口状态、网关信息、防火墙信息</p>
 <h2>SYNOPSIS</h2>
<p>Inherits kysdk.Base.</p><h3>Public Member Functions</h3><p>def __init__ (self) def getPortState (self, port) 获取指定网络端口的状态 def getMultiplePortStat (self, start_port, end_port) 获取区间端口状态 def getGatewayInfo (self) 获取网关信息 def getFirewallState (self) 获取防火墙信息</p><h3>Additional Inherited Members</h3><h2>Detailed Description</h2>
<p>获取网络信息 主要用来获取指定网络端口的状态、区间端口状态、网关信息、防火墙信息</p>

 <h2>Member Function Documentation</h2> <h3>def kysdk.Net.getFirewallState ( self)</h3>
<p>获取防火墙信息</p>
<p><b>Returns</b></p>
<p>防火墙信息列表</p>
<p>References kysdk.SessionBase.interface, and kysdk.Base.interface.</p> <h3>def kysdk.Net.getGatewayInfo ( self)</h3>
<p>获取网关信息</p>
<p><b>Returns</b></p>
<p>网关信息网卡名和地址列表</p>
<p>References kysdk.SessionBase.interface, and kysdk.Base.interface.</p> <h3>def kysdk.Net.getMultiplePortStat ( self, start_port, end_port)</h3>
<p>获取区间端口状态</p>
<p><b>Parameters</b></p>
<p><i>start_port</i> 开始端口
<br/>
<i>end_port</i> 结束端口</p>
<p><b>Returns</b></p>
<p>区间端口状态列表</p>
<p>References kysdk.SessionBase.interface, and kysdk.Base.interface.</p> <h3>def kysdk.Net.getPortState ( self, port)</h3>
<p>获取指定网络端口的状态</p>
<p><b>Parameters</b></p>
<p><i>port</i> 端口号</p>
<p><b>Returns</b></p>
<p>端口状态 TCP_ESTABLISHED:0x1 TCP_SYN_SENT:0x2 TCP_SYN_RECV:0x3 TCP_FIN_WAIT1:0x4 TCP_FIN_WAIT2:0x5 TCP_TIME_WAIT:0x6 TCP_CLOSE:0x7 TCP_CLOSE_WAIT:0x8 TCP_LAST_ACL:0x9 TCP_LISTEN:0xa TCP_CLOSING:0xb</p>
<p>References kysdk.SessionBase.interface, and kysdk.Base.interface.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for kysdk.py from the source code.</p>
