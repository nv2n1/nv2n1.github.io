---
title: "dhcping(8)"
name: "dhcping"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dhcping/"
description: "dhcping – send a DHCP request to DHCP server to see if it's up and running"
---

<p><b>dhcping</b> - send a DHCP request to DHCP server to see if it's up and running</p> <h2>SYNOPSIS</h2>
<pre><code>dhcping [-v] [-q] [-i] [-r] -t maxwait -c client-IP-address -s server-IP-address -h client-hardware-address [-g gateway-IP-address]</code></pre><h2>DESCRIPTION</h2>
<p>This command allows the system administrator to check if a remote DHCP server is still functioning.</p>
<p>Options are: <br/>
</p>
<dl> 
<dt><b>-v</b></dt> 
<dd>Verbose, print some information.</dd> 
<dt><b>-V</b></dt> 
<dd>Very verbose, print a lot of information.</dd> 
<dt><b>-i</b></dt> 
<dd>Use DHCPINFORM packets.</dd> 
<dt><b>-r</b></dt> 
<dd>Use DHCPREQUEST packets (default behaviour).</dd> 
<dt><b>-q</b></dt> 
<dd>Quiet, print nothing on the screen.</dd> 
<dt><b>-t</b> <i>maxwait</i></dt> 
<dd>Maximum time to wait for an answer from the server in seconds. Default is 3 seconds.</dd> 
<dt><b>-c</b> <i>client-IP-address</i></dt> 
<dd>Request this IP address. Note that this is also the IP address the answer will be sent to.</dd> 
<dt><b>-s</b> <i>server-IP-address</i></dt> 
<dd>Send the DHCP packet to this IP address.</dd> 
<dt><b>-h</b> <i>client-hardware-address</i></dt> 
<dd>Use this hardware-address in the DHCP request. It can be up to sixteen octets separated by colons (i.e. 01:02:03:04)</dd> 
<dt><b>-g</b> <i>gateway-IP-address</i></dt> 
<dd>Use this IP address for the gateway IP address in the DHCP packet. This option is currently broken.</dd>
</dl> <h2>RETURN VALUES</h2>
<p>If everything goes okay, it returns 0. If there went something wrong, it returns 1.</p> <h2>SETUP</h2>
<p>This program should be installed setuid root or ran by root only. See SECURITY for more information.</p>
<p>On your DHCP server, add these lines to the dhcpd.conf:</p>

<pre>  host &lt;your monitoring host FQDN&gt; {
     hardware ethernet &lt;your monitor host mac address&gt;;
     fixed-address     &lt;your monitoring host IP address&gt;;
  }
</pre><p>Then try it:</p><p>$ dhcping -c <i>your monitoring host IP address</i> \ <br/> -s <i>your DHCP server IP address</i> \ <br/> -h <i>your monitor host mac address</i></p>
<p>It will either respond with &quot;no answer&quot; or &quot;Got answer from: <i>your</i> <i>DHCP server IP address</i>&quot;</p>
<p>The DHCP server logfile will give: <br/> DHCPREQUEST for 192.168.1.1 from 00:20:18:56:29:8f via ed0 <br/> DHCPACK on 192.168.1.1 to 00:20:18:56:29:8f via ed0 <br/> DHCPRELEASE of 192.168.1.1 from 00:20:18:56:29:8f via ed0 (found)</p>
<p>Running in DHCPINFORM mode with <b>-i</b>:</p>
<p>If you see &quot;DHCPINFORM from 192.168.1.1 via xl0: not authoritative for subnet 192.168.1.0&quot;, you should add the authoritative statement to the subnet, See <b><a href="/docs/linux/man/5-dhcpd-conf/">dhcpd.conf</a></b>(5) for details.</p>
<p>When running in very verbose mode, <b>dhcping</b> tries to dump all data of the send and received DHCP packets. It will first dump the packet in hex-format, then decodes the header and finally the options.</p> <h2>HOW IT WORKS</h2>
<p>The client either sends a DHCPREQUEST or DHCPINFORM packet to the server and waits for an answer. Then, if a DHCPREQUEST was send, it will send a DHCPRELEASE back to the server.</p> <h2>SECURITY</h2>
<p>This program is installed setuid root as it requires the privileges to bind itself to port 68 (bootpc). Root privileges are dropped as soon as the program has bound itself to that port.</p> <h2>BUGS</h2>
<p>Currently (this may, or may not, change in the future) the ISC DHCP daemon does not write leases with a fixed IP address in the dhcpd.leases file.</p>
<p>DHCPINFORM packets can only be used on subnets the server is authoritative for. If the monitoring script runs on a subnet the server isn't authoritative for, it should use the DHCPREQUEST packets. I also experienced some problems with ISC DHCPD v2 servers, but that is also in the README of it.</p>
<p>The <b>-V</b> option is still working, but shouldn't be used for debugging of the packets. Better use <i>dhcpdump</i>(8) for that, which is available on my website. I wanted to remove it, but decided only to do it from the documentation, not from the code. Maybe I'll need it one day for debugging.</p> <h2>AUTHOR</h2>
<p>Edwin Groothuis, edwin@mavetju.org (http://www.mavetju.org)</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-dhcpd/">dhcpd</a></b>(8), <b><a href="/docs/linux/man/8-dhclient/">dhclient</a></b>(8), <b><a href="/docs/linux/man/5-dhcpd-conf/">dhcpd.conf</a></b>(5), <b>dhcpdump</b>(8)</p>
