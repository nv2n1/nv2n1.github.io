---
title: "tapset::networking(3)"
name: "tapset-networking"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tapset-networking/"
description: "tapset::networking – systemtap networking tapset"
---

<p>tapset::networking – systemtap networking tapset</p>
 <h2>DESCRIPTION</h2><p> This family of probe points is used to probe the activities of the network device.</p>

<dl> 
<dt><b>netdev.receive</b></dt> 
<dd>Data received from network device.</dd>
<dd>See <i>probe::netdev.receive</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>netdev.transmit</b></dt> 
<dd>Network device transmitting buffer</dd>
<dd>See <i>probe::netdev.transmit</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>netdev.change_mtu</b></dt> 
<dd>Called when the netdev MTU is changed</dd>
<dd>See <i>probe::netdev.change_mtu</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>netdev.open</b></dt> 
<dd>Called when the device is opened</dd>
<dd>See <i>probe::netdev.open</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>netdev.close</b></dt> 
<dd>Called when the device is closed</dd>
<dd>See <i>probe::netdev.close</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>netdev.hard_transmit</b></dt> 
<dd>Called when the devices is going to TX (hard)</dd>
<dd>See <i>probe::netdev.hard_transmit</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>netdev.rx</b></dt> 
<dd>Called when the device is going to receive a packet</dd>
<dd>See <i>probe::netdev.rx</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>netdev.change_rx_flag</b></dt> 
<dd>Called when the device RX flag will be changed</dd>
<dd>See <i>probe::netdev.change_rx_flag</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>netdev.set_promiscuity</b></dt> 
<dd>Called when the device enters/leaves promiscuity</dd>
<dd>See <i>probe::netdev.set_promiscuity</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>netdev.ioctl</b></dt> 
<dd>Called when the device suffers an IOCTL</dd>
<dd>See <i>probe::netdev.ioctl</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>netdev.register</b></dt> 
<dd>Called when the device is registered</dd>
<dd>See <i>probe::netdev.register</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>netdev.unregister</b></dt> 
<dd>Called when the device is being unregistered</dd>
<dd>See <i>probe::netdev.unregister</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>netdev.get_stats</b></dt> 
<dd>Called when someone asks the device statistics</dd>
<dd>See <i>probe::netdev.get_stats</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>netdev.change_mac</b></dt> 
<dd>Called when the netdev_name has the MAC changed</dd>
<dd>See <i>probe::netdev.change_mac</i>(3stap) <br/> for details.  </dd></dl> <h2>SEE ALSO</h2>
<p><i>probe::netdev.receive</i>(3stap), <i>probe::netdev.transmit</i>(3stap), <i>probe::netdev.change_mtu</i>(3stap), <i>probe::netdev.open</i>(3stap), <i>probe::netdev.close</i>(3stap), <i>probe::netdev.hard_transmit</i>(3stap), <i>probe::netdev.rx</i>(3stap), <i>probe::netdev.change_rx_flag</i>(3stap), <i>probe::netdev.set_promiscuity</i>(3stap), <i>probe::netdev.ioctl</i>(3stap), <i>probe::netdev.register</i>(3stap), <i>probe::netdev.unregister</i>(3stap), <i>probe::netdev.get_stats</i>(3stap), <i>probe::netdev.change_mac</i>(3stap), <i><a href="/docs/linux/man/1-stap/">stap</a></i>(1), <i>stapprobes</i>(3stap)</p>
