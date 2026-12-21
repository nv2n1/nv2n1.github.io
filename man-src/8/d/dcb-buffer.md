---
title: "dcb-buffer(8)"
name: "dcb-buffer"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dcb-buffer/"
description: "dcb-buffer – show / manipulate port buffer settings of the DCB (Data Center Bridging) subsystem"
---

<p>dcb-buffer – show / manipulate port buffer settings of the DCB (Data Center Bridging) subsystem</p> <h2>SYNOPSIS</h2>
<p>dcb [ OPTIONS ] buffer { COMMAND | help }</p><p>dcb buffer show dev DEV [ prio-buffer ] [ buffer-size ] [ total-size ]</p><p>dcb buffer set dev DEV [ prio-buffer PRIO-MAP ] [ buffer-size SIZE-MAP ]</p><p>PRIO-MAP := [ PRIO-MAP ] PRIO-MAPPING</p><p>PRIO-MAPPING := { PRIO | all }:BUFFER</p><p>SIZE-MAP := [ SIZE-MAP ] SIZE-MAPPING</p><p>SIZE-MAPPING := { BUFFER | all }:SIZE</p><p>PRIO := { 0 .. 7 }</p><p>BUFFER := { 0 .. 7 }</p><p>SIZE := { INTEGER | INTEGERK | INTEGERM | ... }</p><h2>DESCRIPTION</h2>
<p><b>dcb buffer</b> is used to configure assignment of traffic to port buffers based on traffic priority, and sizes of those buffers. It can also be used to inspect the current configuration, as well as total device memory that the port buffers take.</p>
 <h2>PARAMETERS</h2>
<p>For read-write parameters, the following describes only the write direction, i.e. as used with the <b>set</b> command. For the <b>show</b> command, the parameter name is to be used as a simple keyword without further arguments. This instructs the tool to show the value of a given parameter. When no parameters are given, the tool shows the complete buffer configuration.</p>

<dl> 
<dt><b>total-size</b></dt> 
<dd>A read-only property that shows the total device memory taken up by port buffers. This might be more than a simple sum of individual buffer sizes if there are any hidden or internal buffers.  </dd> 
<dt><b>prio-buffer <i>PRIO-MAP</i></b></dt> 
<dd><i>PRIO-MAP</i> uses the array parameter syntax, see <b><a href="/docs/linux/man/8-dcb/">dcb</a></b>(8) for details. Keys are priorities, values are buffer indices. For each priority, sets a buffer where traffic with that priority is directed to.  </dd> 
<dt><b>buffer-size <i>SIZE-MAP</i></b></dt> 
<dd><i>SIZE-MAP</i> uses the array parameter syntax, see <b><a href="/docs/linux/man/8-dcb/">dcb</a></b>(8) for details. Keys are buffer indices, values are sizes of that buffer in bytes. The sizes can use the notation documented in section PARAMETERS at <b><a href="/docs/linux/man/8-tc/">tc</a></b>(8). Note that the size requested by the tool can be rounded or capped by the driver to satisfy the requirements of the device.  </dd>
</dl> <h2>EXAMPLE &amp; USAGE</h2>
<p>Configure the priomap in a one-to-one fashion:</p>

<p># dcb buffer set dev eth0 prio-buffer 0:0 1:1 2:2 3:3 4:4 5:5 6:6 7:7</p>
<p>Set sizes of all buffers to 10KB, except for buffer 6, which will have the size 1MB:</p>

<p># dcb buffer set dev eth0 buffer-size all:10K 6:1M</p>
<p>Show what was set:</p>

<p># dcb buffer show dev eth0 <br/> prio-buffer 0:0 1:1 2:2 3:3 4:4 5:5 6:6 7:7 <br/> buffer-size 0:10Kb 1:10Kb 2:10Kb 3:10Kb 4:10Kb 5:10Kb 6:1Mb 7:10Kb <br/> total-size 1222Kb</p>
 <h2>EXIT STATUS</h2>
<p>Exit status is 0 if command was successful or a positive integer upon failure.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-dcb/">dcb</a></b>(8)</p>
 <h2>REPORTING BUGS</h2>
<p>Report any bugs to the Network Developers mailing list <b>&lt;netdev@vger.kernel.org&gt;</b> where the development and maintenance is primarily done. You do not have to be subscribed to the list to send a message there.</p>
 <h2>AUTHOR</h2>
<p>Petr Machata &lt;me@pmachata.org&gt;</p>
