---
title: "vde_plug(1)"
name: "vde_plug"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vde_plug/"
description: "vde_plug – Virtual Distributed Ethernet plug (two plugs creates a vde cable)"
---

<p>vde_plug – Virtual Distributed Ethernet plug (two plugs creates a vde cable)</p> <h2>SYNOPSIS</h2>
<pre><code>vde_plug [ OPTIONS ] [ vde_plug_url ]
vde_plug [ OPTIONS ] vde_plug_url vde_plug_url
vde_plug [ OPTIONS ] = command [ args ]
vde_plug [ OPTIONS ] vde_plug_url = command [ args ]</code></pre><h2>DESCRIPTION</h2>
<p>A <b>vde_plug</b> is a plug to be connected into a VDE network.</p>
<p>VDE network sockets are named using the vde_plug_url syntax, i.e. <i>module</i><b>://</b><i>specific_address</i>. e.g. <b>vde:///home/user/myswitch</b> or <b>vxvde://239.0.0.1</b>. The default module is <b>libvdeplug_vde(1)</b> (connection to a <b>vde_switch(1)</b>) and can be omitted. e.g. <b>/home/user/myswitch</b> means <b>vde:///home/user/myswitch</b></p>
<p><b>vde_plug</b> can have zero, one or two vde_plug_url arguments. In case of zero or one argument the network communication is converted in a byte stream. Packets from the VDE network are sent to stdout and bytes from stdin are converted into packets and injected in the VDE network. When a vde_plug_url is omitted or it is an empty argument (<b>''</b>) <b>vde_plug</b> tries to connect to a default network (defined by the user in <b>$HOME/.vde2/default.switch</b> otherwise <b>vde:///run/vde.ctl</b> or <b>vde:///tmp/vde.ctl</b>).</p>
<p>This tool has been designed to be used together with <b>dpipe (1)</b> to interconnect a second vde_plug to another switch, working as a virtual ethernet crossed cable between the two switches.</p>
<p>The command</p>
<p><br/>
<b>dpipe vde_plug = vde_plug vde:///tmp/vde2.ctl</b></p><p>connects two local switches: the former is using the standard control socket /tmp/vde.ctl (or /var/run/vde.ctl) while the latter is using /tmp/vde2.ctl.</p><p><b>vde_plug</b> creates a virtual cable between to VDE networks when two vde_plug_url arguments are present in the command line. The previous command is equivalent to:</p>
<p><br/>
<b>vde_plug /tmp/vde.ctl /tmp/vde2.ctl</b></p>
<p>The following example connects a vxvde network to a tap interfave</p>
<p><br/>
<b>vde_plug vxvde://239.1.2.3 tap://mytap</b></p>
<p>The command</p>
<p><br/>
<b>dpipe vde_plug = ssh remote.machine.org vde_plug</b></p><p>connects two remote switches. If for example the two vde_switches run as daemon and they are connected to tap interfaces a level 2 encrypted tunnel is established.</p><p>While <b>dpipe</b> supports more complex vitrual network structures (e.g. including <b>wirefilter(1)</b> to emulate network conditions) <b>vde_plug</b> has been designed to provide simple syntax options to implement the most common virtual network scenarios. It is possible to use an equal sign (<b>=</b>) followed by a command and its optional arguments in place of the second vde_plug_url. In this case the packets from/to the network are converted into a bidirectional byte stream provided as stdin and stdout to the command. The previous command have the same effect of:</p>
<p><br/>
<b>vde_plug = ssh remote.machine.org vde_plug</b></p><p>(the first vde_plug_url is omitted).</p><p>This example:</p>
<p><br/>
<b>vde_plug vxvde://239.1.2.3 = ssh vde_plug tap://remotetap</b></p><p>connects a vxvde network to a tap interface of a remote host.</p><p>vde_plug can also be established as a login shell for users. The following command works as in the previous example</p>
<p><br/>
<b>vde_plug = ssh vdeuser@remote.machine.org vde_plug</b></p><p>where vdeuser is the user with vde_plug as standard shell. All the remote accesses are logged by syslog at the beginning and at the end of each session and the IP address used are logged if <b>vdeuser</b> belongs to the <b>vdeplug_iplog</b> group. Attempts to login without the command vde_plug at the end or to run on the remote host other commands but vde_plug are blocked and the violation is logged by syslog.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b></dt> 
 
<dt><b>--daemon</b></dt> 
<dd>run as a daemon.</dd> 
<dt><b>-p</b> <i>PIDFILE</i></dt> 
 
<dt><b>--pidfile</b> <i>PIDFILE</i></dt> 
<dd>write the process id to the file <i>PIDFILE</i></dd> 
<dt><b>-l</b></dt> 
 
<dt><b>--log</b></dt> 
<dd>log START/STOP of vde_plug on syslog</dd> 
<dt><b>-L</b></dt> 
 
<dt><b>--iplog</b></dt> 
<dd>log START/STOP of vde_plug and the IP addresses of hosts seen on the stream (or on the second vde_plug_url) on syslog.</dd> 
<dt><b>--port &quot;</b><i>portnum</i><b>&quot;</b></dt> 
<dd>Obsolete option, use the syntax of the libvdeplug_vde module instead, add the port number in square brackets suffix (e.g. <b>vde://tmp/myswitch[10]</b>). It is possible to decide which port of the switch to use. When this option is not specified the switch assigns the first available unused port (if any). It is possible to connect several cables in the same switch port: in this way all this cables work concurrently. It means that packet can result as duplicate but no ARP table loops are generated. Is useful when vde is used for mobility. Several physical interfaces can be used at a time during handoffs to prevent hichups in connectivity. log START/STOP of vde_plug on syslog</dd> 
<dt><b>-g </b><i>group</i></dt> 
 
<dt><b>--group </b><i>group</i></dt> 
<dd>group ownership of the communication socket. For security when more want to share a switch it is better to use a unix group to own the comm sockets so that the network traffic cannot be sniffed.</dd> 
<dt><b>-m </b><i>octal-mode</i></dt> 
 
<dt><b>--mod </b><i>octal-mode</i></dt> 
<dd>octal chmod like permissions for the comm sockets</dd> 
<dt><b>-G -M</b></dt> 
 
<dt><b>--port2 --group2 --mod2</b></dt> 
<dd>These options, valid in the syntax with two vde_plug_urls, have the the same meaning of -p -g -m. The uppercase options or the long options with a trailing 2 refer to the second vde_plug_url.</dd> 
<dt><b>-D</b> <i>DESCR</i></dt> 
 
<dt><b>--descr</b> <i>DESCR</i></dt> 
<dd>set the description of this connection to <i>DESCR</i> (e.g. port/print command on a vde_switch shows this description).   </dd>
</dl> <h2>NOTICE</h2>
<p>Virtual Distributed Ethernet is not related in any way with www.vde.com (&quot;Verband der Elektrotechnik, Elektronik und Informationstechnik&quot; i.e. the German &quot;Association for Electrical, Electronic &amp; Information Technologies&quot;).</p>
 <h2>SEE ALSO</h2>
<p><b>vde_switch</b>(1), <b>vdeq</b>(1), <b>dpipe</b>(1), <b>libvdeplug_p2p.1</b>, <b>libvdeplug_udp.1</b>, <b>libvdeplug_vxlan.1</b>, <b>libvdeplug_tap.1</b>, <b>libvdeplug_vde.1</b>, <b>libvdeplug_vxvde.1</b>.</p> <h2>AUTHOR</h2>
<p>VDE is a project by Renzo Davoli &lt;renzo@cs.unibo.it&gt;</p>
