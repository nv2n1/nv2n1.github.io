---
title: "KySdkNet(3)"
name: "kysdknet"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kysdknet/"
description: "KySdkNet – 生成网络信息dbus信号类 主要用来生成指定网络端口的状态、区间端口状态、网关信息、防火墙信息dbus信号"
---

<p>KySdkNet – 生成网络信息dbus信号类 主要用来生成指定网络端口的状态、区间端口状态、网关信息、防火墙信息dbus信号</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;kysdkdbus.h&gt;</code></pre><p>Inherits QObject.</p><h3>Public Slots</h3><p>int getPortState (int port) const 获取指定网络端口的状态 QStringList getMultiplePortStat (int start, int end) const 获取区间端口状态 QStringList getGatewayInfo () const 获取网关信息 QStringList getFirewallState () const 获取防火墙信息</p><h2>Detailed Description</h2>
<p>生成网络信息dbus信号类 主要用来生成指定网络端口的状态、区间端口状态、网关信息、防火墙信息dbus信号</p> <h2>Public Slots</h2> <h3>QStringList KySdkNet::getFirewallState () const [slot]</h3>
<p>获取防火墙信息</p>
<p><b>Returns</b></p>
<p>QStringList 防火墙信息列表</p> <h3>QStringList KySdkNet::getGatewayInfo () const [slot]</h3>
<p>获取网关信息</p>
<p><b>Returns</b></p>
<p>QStringList 网关信息网卡名和地址列表</p> <h3>QStringList KySdkNet::getMultiplePortStat (int start, int end) const [slot]</h3>
<p>获取区间端口状态</p>
<p><b>Parameters</b></p>
<p><i>start</i> 开始端口
<br/>
<i>end</i> 结束端口</p>
<p><b>Returns</b></p>
<p>QStringList 区间端口状态列表</p> <h3>int KySdkNet::getPortState (int port) const [slot]</h3>
<p>获取指定网络端口的状态</p>
<p><b>Parameters</b></p>
<p><i>port</i> 端口号</p>
<p><b>Returns</b></p>
<p>int 端口状态 TCP_ESTABLISHED:0x1 TCP_SYN_SENT:0x2 TCP_SYN_RECV:0x3 TCP_FIN_WAIT1:0x4 TCP_FIN_WAIT2:0x5 TCP_TIME_WAIT:0x6 TCP_CLOSE:0x7 TCP_CLOSE_WAIT:0x8 TCP_LAST_ACL:0x9 TCP_LISTEN:0xa TCP_CLOSING:0xb</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for kysdkdbus.h from the source code.</p>
