---

title: "rfcomm(1)"
name: "rfcomm"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rfcomm/"
description: "rfcomm – RFCOMM configuration utility"
---

<p>rfcomm - RFCOMM configuration utility</p> <h2>SYNOPSIS</h2>
<pre><code>rfcomm [OPTIONS] &lt;COMMAND&gt;
    &lt;dev&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b><a href="/docs/linux/man/1-rfcomm/">rfcomm</a>(1)</b> is used to set up, maintain, and inspect the RFCOMM configuration of the Bluetooth subsystem in the Linux kernel. If no <b>command</b> is given, or if the option <b>-a</b> is used, <b>rfcomm</b> prints information about the configured RFCOMM devices.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-h</b></dt> 
<dd>Gives a list of possible commands.</dd> 
<dt><b>-a</b></dt> 
<dd>Prints information about all configured RFCOMM devices.</dd> 
<dt><b>-r</b></dt> 
<dd>Switch TTY into raw mode (doesn't work with &quot;bind&quot;).</dd>
</dl><dl> 
<dt><b>-i &lt;<i>hciX</i>&gt; | &lt;<i>bdaddr</i>&gt;</b></dt> 
<dd>The command is applied to device <i>hciX</i>, which must be the name or the address of an installed Bluetooth device. If not specified, the command will be use the first available Bluetooth device.</dd>
</dl><dl> 
<dt><b>-A</b></dt> 
<dd>Enable authentication</dd> 
<dt><b>-E</b></dt> 
<dd>Enable encryption</dd> 
<dt><b>-S</b></dt> 
<dd>Secure connection</dd> 
<dt><b>-C</b></dt> 
<dd>Become the central of a piconet</dd> 
<dt><b>-L</b><i> &lt;seconds&gt;</i></dt> 
<dd>Set linger timeout</dd>
</dl><h2>COMMANDS</h2> <dl> 
<dt><b>show &lt;<i>dev</i>&gt;</b></dt> 
<dd>Display the information about the specified device.</dd> 
<dt><b>connect &lt;<i>dev</i>&gt; [<i>bdaddr</i>] [<i>channel</i>]</b></dt> 
<dd>Connect the RFCOMM device to the remote Bluetooth device on the specified channel. If no channel is specified, it will use the channel number <b>1</b>. This command can be terminated with the key sequence CTRL-C.</dd> 
<dt><b>listen &lt;<i>dev</i>&gt; [<i>channel</i>] [<i>cmd</i>]</b></dt> 
<dd>Listen on a specified RFCOMM channel for incoming connections. If no channel is specified, it will use the channel number <b>1</b>, but a channel must be specified before cmd. If cmd is given, it will be executed as soon as a client connects. When the child process terminates or the client disconnect, the command will terminate. Occurrences of {} in cmd will be replaced by the name of the device used by the connection. This command can be terminated with the key sequence CTRL-C.</dd> 
<dt><b>watch &lt;<i>dev</i>&gt; [<i>channel</i>] [<i>cmd</i>]</b></dt> 
<dd>Watch is identical to listen except that when the child process terminates or the client disconnect, the command will restart listening with the same parameters.</dd> 
<dt><b>bind &lt;<i>dev</i>&gt; [<i>bdaddr</i>] [<i>channel</i>]</b></dt> 
<dd>This binds the RFCOMM device to a remote Bluetooth device. The command does not establish a connection to the remote device, it only creates the binding. The connection will be established right after an application tries to open the RFCOMM device. If no channel number is specified, it uses the channel number <b>1</b>.</dd> 
<dt><b>release &lt;<i>dev</i>&gt;</b></dt> 
<dd>This command releases a defined RFCOMM binding. <p>If <b>all</b> is specified for the RFCOMM device, then all bindings will be removed.</p> </dd>
</dl><h2>RESOURCES</h2>
<p>&lt;http://www.bluez.org&gt;</p> <h2>REPORTING BUGS</h2>
<p>&lt;linux-bluetooth@vger.kernel.org&gt;</p> <h2>Author</h2>
<p>Marcel Holtmann &lt;marcel@holtmann.org&gt;</p> <h2>Copyright</h2>
<p>Free use of this software is granted under the terms of the GNU Lesser General Public Licenses (LGPL).</p>
