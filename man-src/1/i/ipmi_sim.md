---
title: "ipmi_sim(1)"
name: "ipmi_sim"
section: "1"
letter: "i"
url: "/docs/linux/man/1-ipmi_sim/"
description: "ipmi_sim – IPMI LAN BMC Simulator"
---

<p>ipmi_sim – IPMI LAN BMC Simulator</p>
 <h2>SYNOPSIS</h2>
<pre><code>ipmi_sim [-c config-file] [-f command-file] [-x command] [-s state-dir] [-d] [-n]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ipmi_sim</b> daemon emulates an IPMI BMC simulator that may be accessed using the IPMI 1.5 or 2.0 LAN protocol, or via various serial protocols. It is useful stand-along for prototyping, it may be used with a virtual machine such as QEMU to provide an IPMI BMC emulator, and it may be used to implement an actual BMC (where it's not such a simulator any more)</p>
<p><b>ipmi_sim</b> supports the full authentication capabilities of the IPMI LAN protocol.</p>
<p><b>ipmi_sim</b> supports multiple IP addresses for fault-tolerance. Note that messages coming in on an address are always sent back out on the same address they came in.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-c </b><i>config-file</i></dt> 
<dd>Set the configuration file to one other than the default of <i>/etc/ipmi/lan.conf . See ipmi_lan(5) for details.</i></dd> 
<dt><b>-f </b><i>command-file</i></dt> 
<dd>Specify a command file to execute when <b>ipmi_sim</b> is starting. This is generally used to set up the IPMI environment. See ipmi_sim_cmd(5) for details.</dd> 
<dt><b>-x  command</b></dt> 
<dd>Execute a single command.</dd> 
<dt><b>-s </b><i>state-dir</i></dt> 
<dd>Specify a state directory for <b>ipmi_sim</b> to use instead of the default. The state directory must exist, and <b>ipmi_sim</b> will store information there for when it restarts. For instance, if someone changes user information, then it will store the new user information there and what is in the config file will no longer be used.</dd> 
<dt><b>-d</b></dt> 
<dd>Turns on debugging to standard output (if -n is not specified) and the debug output of syslog.</dd> 
<dt><b>-n</b></dt> 
<dd>Disables console and I/O on standard input and output.   </dd>
</dl> <h2>CONFIGURATION</h2>
<p>Configuration is accomplished through the file <i>/etc/ipmi/lan.conf</i>. A file with another name or path may be specified using the <b>-c</b> option. See the ipmi_lan(5) config file man page for more details.</p>
 <h2>COMMANDS</h2>
<p>When <b>ipmi_sim</b> starts up, it has an empty environment with no BMC or management controllers. You have to execute commands to set things up. The commands can also be used to set sensor states, inject events, and other things you might want to do when simulating a BMC. See the ipmi_sim_cmd(5) man page for details.</p>
 <h2>SECURITY</h2>
<p><b>ipmi_sim</b> implements normal IPMI security. The default is no access for anyone, so the default is pretty safe, but be careful what you add, because this is access to control your box. <b>straight</b> and <b>none</b> authorizations are not recommended, you should probably stick with <b>md2</b> or <b>md5</b> if you are not using <b>RMCP+</b>.</p>
 <h2>PERSISTENCE</h2>
<p>Things that are supposed to be persistent in a BMC are kept in files, generall in /var/ipmi_sim/&lt;name&gt;, where &lt;name&gt; is the name of the BMC specified in the configuration file. The following things are persistent:</p>

<dl> 
<dt><b>SDRs</b></dt> 
<dd>- This is named sdr.&lt;mcnum&gt;.main and is the main SDR repository.</dd> 
<dt><b>SEL</b></dt> 
<dd>- This is named sel.&lt;mcnum&gt;.</dd> 
<dt><b>Users</b></dt> 
<dd>- This is named users.mc&lt;mcnum&gt;.</dd> 
<dt><b>LAN parameters</b></dt> 
<dd>- This is named lanparm.mc&lt;mcnum&gt;.&lt;channel&gt;.</dd> 
<dt><b>SOL parameters</b></dt> 
<dd>- This is named sol.mc&lt;mcnum&gt;.  </dd>
</dl>
<p>The &lt;mcnum&gt; is the hexadecimal number of the MC.</p>
 <h2>Serial Over LAN (SOL)</h2>
<p><b>ipmi_sim</b> implements Serial Over LAN for hooking an RMCP+ connection to a standard Unix serial port. This is configured in the ipmi_lan(5) configuration file.</p>
<p>A SOL interface is done on a per-MC basis. So if the MC is set to a non-BMC, you can define a SOL interface on it and it will work if you reroute the commands to that MC. It's a little weird, but it works. Only interface 1 is supported at the moment.</p>
<p>A SOL interface can also hold history that is kept even if nothing is connected to the SOL interface from the LAN. So if you want to see what has happened on the serial port, you can connect to interface 2 and it will dump the history. The history is optionally persistent, if the program terminates normally and is restarted, the history is restored if it is configured to do so.</p>
<p>A SOL interface can create a FRU on the MC to let you fetch the history via the FRU interface.</p>
 <h2>SIGNALS</h2>
<dl> 
<dt><b>SIGHUP</b></dt> 
<dd><b>ipmi_sim</b> should handle SIGHUP and reread it's configuration files. However, it doesn't right now. It might in the future, for now you will have to kill it and restart it. Clients should handle reconnecting in this case. If they don't, they are broken.  </dd>
</dl> <h2>ERROR OUTPUT</h2>
<p>At startup, all error output goes to stderr. After that, all error output goes to syslog.</p>
 <h2>FILES</h2>
<p>/etc/ipmi_lan.conf</p>
 <h2>SEE ALSO</h2>
<p><b>ipmi_lan</b>(5),<b>ipmi_sim_cmd</b>(5),<b><a href="/docs/linux/man/1-ipmi_ui/">ipmi_ui</a></b>(1),<b><a href="/docs/linux/man/1-openipmish/">openipmish</a></b>(1)</p>
 <h2>AUTHOR</h2>
<p>Corey Minyard &lt;cminyard@mvista.com&gt;</p>
