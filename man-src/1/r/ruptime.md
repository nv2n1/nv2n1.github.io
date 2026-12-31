---

title: "ruptime(1)"
name: "ruptime"
section: "1"
letter: "r"
url: "/docs/linux/man/1-ruptime/"
description: "ruptime – show host status of remote machines runame - remote uname rload - remote load rnet - remote network link rhw - remote hardware rsw - remote software rdisk - remote disk rbench - remote benchmark rac..."
---

<p>ruptime – show host status of remote machines <br/> runame - remote uname <br/> rload - remote load <br/> rnet - remote network link <br/> rhw - remote hardware <br/> rsw - remote software <br/> rdisk - remote disk <br/> rbench - remote benchmark <br/> rac - remote accounting <br/> rwho - remote who</p> <h2>SYNOPSIS</h2>
<pre><code>ruptime [option]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>ruptime</b> command.</p>
<p><b>ruptime</b> is a program that reports uptime to a server, making the information remotely accessible using the ruptime client.</p> <h2>OPTIONS</h2>
<p>A summary of options is included below.</p>
<dl> 
<dt><b>-u</b></dt> 
<dd>Update the record of the host.</dd> 
<dt><b>-v</b></dt> 
<dd>Show version of program.</dd> 
<dt><b>-i</b></dt> 
<dd>Install the program to the system.</dd>
</dl> <h2>CONFIGURATION</h2>
<p>The configuration is needed in /etc/ruptime, ruptime.conf defines to which host:port a client reports to, and how the FQDN hostname is read. ruptime.key is the symmetric key for content encryption/decryption.</p> <h2>INTERNET</h2>
<p>https://github.com/alexmyczko/ruptime/</p> <h2>SEE ALSO</h2>
<p><b>ruptimed</b>(8), <b><a href="/docs/linux/man/1-uptime/">uptime</a></b>(1), <b><a href="/docs/linux/man/1-nvme/">nvme</a></b>(1), <b><a href="/docs/linux/man/1-sensors/">sensors</a></b>(1), <b><a href="/docs/linux/man/8-badblocks/">badblocks</a></b>(8).</p>
