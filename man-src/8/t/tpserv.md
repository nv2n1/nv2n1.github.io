---
title: "tpserv(8)"
name: "tpserv"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tpserv/"
description: "tpserv – program that implements a proxy"
---

<p><b>tpserv </b>- program that implements a proxy <b></b></p> <h2>SYNOPSIS</h2>
<pre><code>tpserv [-V] [-v] [-h] [-D] [-c] [-p port]</code></pre><h2>DESCRIPTION</h2>
<p><b>tpserv</b> is a program that implements a proxy, a attack or whatever you want to call it.</p>
<p>It just listens on DST_PORT_PROXY that is configurable with <b>-p</b> option and receives the reassembled data stream from kernel.</p>
<p>Currently this program supports a mode in which echoes everything back to the src host or the mode in that it connects to destination to which the client wanted to connect and relay everything from client to that destination and everything from destination to the client. See the limitations on how the connection will look like on destination host.</p>
<p>It is possible to insert some code to this program to modify data from/to source/destination (but this you will have to do yourself).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b><b>-h</b></b></dt> 
<dd>Show help message and exit.</dd> 
<dt><b><b>-V</b></b></dt> 
<dd>Print version.</dd> 
<dt><b><b>-v</b></b></dt> 
<dd>Verbose mode (prints connections).</dd> 
<dt><b><b>-vv</b></b></dt> 
<dd>Even more verbose (prints connections and received/send packets).</dd> 
<dt><b><b>-D</b></b></dt> 
<dd>Daemon mode.</dd> 
<dt><b><b>-c</b></b></dt> 
<dd>Connection mode (default is echo mode).</dd> 
<dt><b><b>-p</b> [<i>port</i>]</b></dt> 
<dd>Set DST_PORT_PROXY listen.</dd>
</dl> <h2>EXAMPLES</h2>
<p>HOW IT WORKS TOGETHER - HUNT/TRANSPROXY/TPSERV</p>

<pre>  Here is small example how to use together hunt, transproxy and tpserv.
  1. At the beginning run tpsetup/transproxy program.
     The default destination port is 7000 and redirecting port is 7044.
  2. Run tpserv/tpserv -v (or -vv).
  3. Run hunt and enter arp spoof daemon menu. Do not start the daemon unless
     you modify the tpsetup/transproxy script &quot;i&quot; insert the single arp spoof
     in this order:
          - IP address (name) of your gateway or IP address (name) of destination
            host if the host is in the same IP subnet as source host.
          - as fake mac address enter 'my' or enter your interface MAC address.
          - enter IP address (name) of source host (client) from which you want
            to receive data - connections.
          - optionally enter refresh interval &quot;t&quot; test if the spoof was successful.
  4. from the source host try to run telnet 1.1.1.1 7000 (or telnet
     destination_name 7000) and type some chars. The chars should be echoed back
     by tpserv program.
  You can then play little bit with DST_PORT setting in setup/transproxy script
  and/or -c option of tpserv program or change tpserv to modify data going
  from/to source/destination.
</pre> <h2>SEE ALSO</h2>
<p><b>hunt</b>(8), <b>transproxy</b>(8)</p> <h2>AUTHOR</h2>
<p><b>tpserv</b> was written by Pavel Krauz &lt;kra@gncz.cz&gt;.</p>
<p>This manual page was written by Braulio Henrique Marques Souto &lt;braulio@disroot.org&gt; for the Debian project (but may be used by others).</p>
