---
title: "pppoe-sniff(8)"
name: "pppoe-sniff"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pppoe-sniff/"
description: "pppoe-sniff – examine network for non-standard PPPoE frames"
---

<p>pppoe-sniff – examine network for non-standard PPPoE frames</p> <h2>SYNOPSIS</h2>
<pre><code>pppoe-sniff [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>pppoe-sniff</b> listens for likely-looking PPPoE PADR and session frames and deduces extra options required for <b><a href="/docs/linux/man/8-pppoe/">pppoe</a>(8)</b> to work.</p>
<p>Some DSL providers seem to use non-standard frame types for PPPoE frames, and/or require a certain value in the Service-Name field. It is often easier to sniff those values from a machine which can successfully connect rather than try to pry them out of the DSL provider.</p>
<p>To use <b>pppoe-sniff</b>, you need two computers, a DSL modem and an Ethernet hub (<i>not</i> an Ethernet switch.)</p>
<p>If the DSL modem normally connects directly to your computer's Ethernet card, connect it to the &quot;uplink&quot; port on the Ethernet hub. Plug two computers into normal ports on the hub. On one computer, run whatever software the DSL provider gave you on whatever operating system the DSL provider supports. On the other computer, run Linux and log in as root.</p>
<p>On the Linux machine, put the Ethernet interface into promiscuous mode and start <b>pppoe-sniff</b>. If the ethernet interface is <i>eth0</i>, for example, type these commands:</p>

<pre>	ip link set eth0 promisc on
	pppoe-sniff -I eth0</pre>
<p>On the other machine, start your DSL connection as usual. After a short time, <b>pppoe-sniff</b> should print recommendations for the value of an '-f' option for <b>pppoe</b>.</p>
<p>After <b>pppoe-sniff</b> finishes (or you stop it if it seems hung), remember to turn off promiscuous mode:</p>

<pre>	ip link set eth0 promisc on</pre>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-I <i>interface</i></b></dt> 
<dd>The <b>-I</b> option specifies the Ethernet interface to use. Under Linux, it is typically <i>eth0</i> or <i>eth1</i>. The interface should be &quot;up&quot; and in promiscuous mode before you start <b>pppoe-sniff</b>.  </dd> 
<dt><b>-V</b></dt> 
<dd>The <b>-V</b> option causes <b>pppoe-sniff</b> to print its version number and exit.  </dd>
</dl> <h2>BUGS</h2>
<p><b>pppoe-sniff</b> only works on Linux.</p>
 <h2>AUTHORS</h2>
<p><b>pppoe-sniff</b> was written by Dianne Skoll &lt;dianne@skoll.ca&gt;.</p>
<p>The <b>pppoe</b> home page is <i>https://dianne.skoll.ca/projects/rp-pppoe/</i>.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-pppd/">pppd</a>(8), <a href="/docs/linux/man/8-pppoe/">pppoe</a>(8), <a href="/docs/linux/man/8-pppoe-server/">pppoe-server</a>(8), <a href="/docs/linux/man/8-pppoe-relay/">pppoe-relay</a>(8)</p>
