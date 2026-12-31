---

title: "grub-mkpasswd-pbkdf2(1)"
name: "grub-mkpasswd-pbkdf2"
section: "1"
letter: "g"
url: "/docs/linux/man/1-grub-mkpasswd-pbkdf2/"
description: "grub-mkpasswd-pbkdf2 – generate hashed password for GRUB"
---

<p>grub-mkpasswd-pbkdf2 – generate hashed password for GRUB</p> <h2>SYNOPSIS</h2>
<pre><code>grub-mkpasswd-pbkdf2 [OPTION...] [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>Generate PBKDF2 password hash.</p>
<dl> 
<dt><b>-c</b>, <b>--iteration-count</b>=<i>NUM</i></dt> 
<dd>Number of PBKDF2 iterations</dd> 
<dt><b>-l</b>, <b>--buflen</b>=<i>NUM</i></dt> 
<dd>Length of generated hash</dd> 
<dt><b>-s</b>, <b>--salt</b>=<i>NUM</i></dt> 
<dd>Length of salt</dd> 
<dt>-?, <b>--help</b></dt> 
<dd>give this help list</dd> 
<dt><b>--usage</b></dt> 
<dd>give a short usage message</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>print program version</dd>
</dl>
<p>Mandatory or optional arguments to long options are also mandatory or optional for any corresponding short options.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-grub@gnu.org&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-grub-mkconfig/">grub-mkconfig</a></b>(8)</p>
<p>The full documentation for <b>grub-mkpasswd-pbkdf2</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>grub-mkpasswd-pbkdf2</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info grub-mkpasswd-pbkdf2</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
