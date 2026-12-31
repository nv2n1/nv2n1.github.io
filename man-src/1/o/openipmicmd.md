---

title: "openipmicmd(1)"
name: "openipmicmd"
section: "1"
letter: "o"
url: "/docs/linux/man/1-openipmicmd/"
description: "openipmicmd – An IPMI Command Interface"
---

<p>openipmicmd – An IPMI Command Interface</p>
 <h2>SYNOPSIS</h2>
<pre><code>openipmicmd [-k entry-to-execute] &lt;connection parms&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <b>openipmicmd</b> program allows a user to execute direct IPMI commands. It can work with direct interface with the OpenIPMI driver or with IPMI LAN interfaces.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-k </b><i>entry-to-execute</i></dt> 
<dd>Execute a single command an exit.  </dd> 
<dt><b>&lt;connection</b><i>parms&gt;</i></dt> 
<dd>The parameters for the connection depend on the connection type. These are all described in openipmi_conparms (7)  </dd>
</dl> <h2>COMMANDS</h2>
<p>Once up, you can execute commands in the user interface. Note that commands and responses are asynchronous, you issue a command and the interface returns immediately. When the response comes back, it will be dumped on your console. That's a little strange looking, but IPMI is ansychronous underneath. Note that the <b>-k</b> option is synchronous, it will wait for the response or a timeout before returning.</p>

<dl> 
<dt><b>0f</b> <i>lun</i> <i>netfn</i> <i>cmd</i> [<i>data1</i> [<i>data2</i> ...]]</dt> 
<dd>Send a command to the BMC you are connected to.  </dd> 
<dt><i>channel</i> [<b>ipmb</b>] <i>IPMB-addr</i> <i>lun</i> <i>netfn</i> [<b>seq</b>] <i>cmd</i> [<i>data1</i> [<i>data2</i> ...]]</dt> 
<dd>Send a command to a device on the IPMB bus. The &quot;<b>ipmb</b>&quot; string is optional. The <b>seq</b> must be provided if the netfn is a response (an odd number). It must be the same sequence number that came in on the command in the &quot;Command Sequence = seq&quot; part of the command.  </dd> 
<dt><i>channel</i> <b>00</b> <i>IPMB-addr</i> <i>lun</i> <i>netfn</i> <i>cmd</i> [<i>data1</i> [<i>data2</i> ...]]</dt> 
<dd>Send a broadcast command to a device on the IPMB bus.  </dd> 
<dt><i>channel</i> <b>lan</b> <i>handle</i> <i>remote-swid</i> <i>local-swid</i> <i>lun</i> <i>netfn</i> <i>cmd</i> [<i>data1</i> [<i>data</i> ...]]</dt> 
<dd>Send a command to a device over a LAN channel. Note that this not the same as a LAN connection. This sends a message through a local BMC to a remote system that is hooked up with a LAN connection.  </dd> 
<dt><b>test_lat</b> <i>count</i> <i>command</i></dt> 
<dd>Executes the given <i>commands</i> (one of the previous commands) <i>count</i> times and gives the average time per command to execute. Note that &quot;<i>count</i>&quot; is hexadecimal.  </dd> 
<dt><b>help</b></dt> 
<dd>Display some help.  </dd> 
<dt><b>regcmd</b> <i>netfn</i> <i>cmd</i></dt> 
<dd>Register to receive the given command. If the driver receives an external command, it will print it out. This only works with system interface connections, it will not work on LAN connections.  </dd> 
<dt><b>unregcmd</b> <i>netfn</i> <i>cmd</i></dt> 
<dd>Remove a command registration.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ipmi_ui/">ipmi_ui</a></b>(1), <b><a href="/docs/linux/man/8-ipmilan/">ipmilan</a></b>(8), <b><a href="/docs/linux/man/7-openipmi_conparms/">openipmi_conparms</a></b>(7)</p>
 <h2>KNOWN PROBLEMS</h2>
<p>The asychronous nature of the program can be annoying.</p>
 <h2>AUTHOR</h2>
<p>Corey Minyard &lt;cminyard@mvista.com&gt;</p>
