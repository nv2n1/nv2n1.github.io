---

title: "ciptool(1)"
name: "ciptool"
section: "1"
letter: "c"
url: "/docs/linux/man/1-ciptool/"
description: "ciptool – Bluetooth Common ISDN Access Profile (CIP)"
---

<p>ciptool - Bluetooth Common ISDN Access Profile (CIP)</p> <h2>SYNOPSIS</h2>
<pre><code>ciptool [OPTIONS] COMMANDS</code></pre><h2>DESCRIPTION</h2>
<p><b><a href="/docs/linux/man/1-ciptool/">ciptool</a>(1)</b> is used to set up, maintain, and inspect the CIP configuration of the Bluetooth subsystem in the Linux kernel.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-i</b><i> &lt;hciX|BDADDR&gt;</i></dt> 
<dd>The command is applied to device <i>hciX</i> , which must be the name or the address of an installed Bluetooth device. <p>If not specified, the command will be use the first available Bluetooth device.</p> </dd> 
<dt><b>-h<i>,</i><b> --help</b></b></dt> 
<dd>Show help options</dd>
</dl><h2>COMMANDS</h2> <dl> 
<dt><b>show</b></dt> 
<dd>Display information about the connected devices.</dd> 
<dt><b>search</b></dt> 
<dd>Search for Bluetooth devices and connect to first one that offers CIP support.</dd> 
<dt><b>connect &lt;<i>BDADDR</i>&gt; [<i>PSM</i>]</b></dt> 
<dd>Connect the local device to the remote Bluetooth device on the specified <i>PSM</i> number. If no <i>PSM</i> is specified, it will use the SDP to retrieve it from the remote device.</dd> 
<dt><b>release [<i>BDADDR</i>]</b></dt> 
<dd>Release a connection to the specific device. If no <i>BDADDR</i> is given and only one device is connected this will be released.</dd> 
<dt><b>loopback &lt;<i>BDADDR</i>&gt; [<i>PSM</i>]</b></dt> 
<dd>Create a connection to the remote device for Bluetooth testing. This command will not provide a CAPI controller, because it is only for testing the CAPI Message Transport Protocol.</dd>
</dl><h2>RESOURCES</h2>
<p>&lt;http://www.bluez.org&gt;</p> <h2>REPORTING BUGS</h2>
<p>&lt;linux-bluetooth@vger.kernel.org&gt;</p> <h2>Author</h2>
<p>Marcel Holtmann &lt;marcel@holtmann.org&gt;</p> <h2>Copyright</h2>
<p>Free use of this software is granted under the terms of the GNU Lesser General Public Licenses (LGPL).</p>
