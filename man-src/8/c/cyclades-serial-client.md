---
title: "cyclades-serial-client(8)"
name: "cyclades-serial-client"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cyclades-serial-client/"
description: "cyclades-serial-client-SerialPortInterfaceforCycladesTerminalServers"
---

<p><b>cyclades-serial-client</b>-<b>Serial</b>Port<b>Interface</b>for<b>Cyclades</b>Terminal<b>Servers</b></p>
 <h2>SYNOPSIS</h2>
<pre><code>cyclades-serial-client (start | stop | restart | status) [devname]</code></pre><h2>DESCRIPTION</h2>
<p>For each physical port listed in cyclades-devices file, cyclades-serial-client controls the status of the corresponding cyclades-ser-cli interface.</p>
 <h2>OPTIONS</h2>
<p>cyclades-serial-client must be invoked with one of the (start, stop, restart or status), and optionally with a argument associated to a specific device. In this case, the action spedified as the option will be performed only for this device.</p>
<p>If this argument was not supplied, the action will be performed for all devices listed in cyclades-devices file. The mandatory options are:</p>

<dl> 
<dt><b>start</b></dt> 
<dd>- Starts the cyclades-ser-cli program, using parameters supplied in the cyclades-devices file. If this program is already running, a message will be displayed, and no additional copy will be started.  </dd> 
<dt><b>stop</b></dt> 
<dd>- Stops the cyclades-ser-cli program(s), by issuing a SIGTERM signal.  </dd> 
<dt><b>restart</b></dt> 
<dd>- Simulates a hangup to cyclades-ser-cli program(s), by issuing a SIGUSR1 signal.  </dd> 
<dt><b>status</b></dt> 
<dd>- Checks the status of cyclades-ser-cli programs(s).   </dd>
</dl> <h2>EXAMPLES</h2>
<p>Assuming the the following cyclades-devices file configuration:</p>
<p>/dev/ctty01:pr3k:1:rtelnet: /dev/ctty02:pr3k:2:socket:</p>
<p>1 . Start all devices: cyclades-serial-client start Messages: &quot;Starting /dev/ctty01 &lt;==&gt; pr3k:1 interface&quot; &quot;Starting /dev/ctty02 &lt;==&gt; pr3k:2 interface&quot;</p>
<p>2 . Try to start them again: cyclades-serial-client start Messages: &quot;cyclades-serial-client : /dev/ctty01 already active&quot; &quot;cyclades-serial-client : /dev/ctty02 already active&quot;</p>
<p>3 . Stop only /dev/ctty01 device: cyclades-serial-client stop /dev/ctty01 Messages: &quot;Stopping /dev/ctty01 &lt;==&gt; pr3k:2 interface&quot;</p>
<p>4 . Checking status: cyclades-serial-client status Messages: &quot;/dev/ctty01 (rtelnet at pr3k:1) is inactive&quot; &quot;/dev/ctty02 ( socket at pr3k:2) active, pid 2983&quot;</p>
<p>5 . Start a non-valid device cyclades-serial-client start /dev/xtty01 Messages: &quot;cyclades-serial-client : device /dev/xtty01 does not exist&quot;</p>
 <h2>SEE ALSO</h2>
<p><b>cyclades-ser-cli</b>(1), <b>cyclades-devices</b>(5)</p>
