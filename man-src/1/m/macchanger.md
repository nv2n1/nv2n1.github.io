---

title: "macchanger(1)"
name: "macchanger"
section: "1"
letter: "m"
url: "/docs/linux/man/1-macchanger/"
description: "macchanger – MAC Changer"
---

<p>macchanger – MAC Changer</p> <h2>SYNOPSIS</h2>
<pre><code>macchanger [options] device</code></pre><h2>DESCRIPTION</h2>
<p><b>macchanger</b> is a GNU/Linux utility for viewing/manipulating the MAC address for network interfaces.</p> <h2>OPTIONS</h2>
<p><b>macchanger</b> accepts the following options:</p>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Show version of program.</dd> 
<dt><b>-s, --show</b></dt> 
<dd>Prints the current MAC. This is the default action when no other option is specified.</dd> 
<dt><b>-e, --ending</b></dt> 
<dd>Don't change the vendor bytes.</dd> 
<dt><b>-a, --another</b></dt> 
<dd>Set random vendor MAC of the same kind.</dd> 
<dt><b>-A</b></dt> 
<dd>Set random vendor MAC of any kind.</dd> 
<dt><b>-r, --random</b></dt> 
<dd>Set fully random MAC.</dd> 
<dt><b>-p, --permanent</b></dt> 
<dd>Reset MAC address to its original, permanent hardware value.</dd> 
<dt><b>-l, --list[=keyword]</b></dt> 
<dd>Print known vendors (with keyword in the vendor's description string).</dd> 
<dt><b>-b, --bia</b></dt> 
<dd>When setting fully random MAC pretend to be a burned-in-address. If not used, the MAC will have the locally-administered bit set.</dd> 
<dt><b>-m, --mac XX:XX:XX:XX:XX:XX, --mac=XX:XX:XX:XX:XX:XX</b></dt> 
<dd>Set the MAC XX:XX:XX:XX:XX:XX.</dd>
</dl> <h2>EXAMPLE</h2>
<p>macchanger -A eth1</p> <h2>SEE ALSO</h2>
<p>ifconfig (8)</p> <h2>AUTHOR</h2>
<p>Alvaro Lopez Ortega &lt;alvaro@alobbs.com&gt;.</p>
