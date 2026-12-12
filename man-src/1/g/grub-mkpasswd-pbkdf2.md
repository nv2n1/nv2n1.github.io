---

title: "grub-mkpasswd-pbkdf2(1)"
name: "grub-mkpasswd-pbkdf2"
section: "1"
letter: "g"
url: "/docs/linux/man/1-grub-mkpasswd-pbkdf2/"
description: "grub-mkpasswd-pbkdf2 – generate hashed password for GRUB"
---

<p> grub-mkpasswd-pbkdf2 &#8211; generate hashed password for GRUB </p>
<h2>SYNOPSIS</h2>
<p> <code>grub-mkpasswd-pbkdf2</code> [<i>OPTION</i>&#8230;] [<i>OPTIONS</i>]</p>
<h2>DESCRIPTION</h2>
<p> Generate PBKDF2 password hash.</p>
<dl>
<dt><code>-c</code>, <code>--iteration-count</code>=<i>NUM</i></dt>
<dd> Number of PBKDF2 iterations</dd>
<dt><code>-l</code>, <code>--buflen</code>=<i>NUM</i></dt>
<dd> Length of generated hash</dd>
<dt><code>-s</code>, <code>--salt</code>=<i>NUM</i></dt>
<dd> Length of salt</dd>
<dt>-?, <code>--help</code></dt>
<dd> give this help list</dd>
<dt><code>--usage</code></dt>
<dd> give a short usage message</dd>
<dt><code>-V</code>, <code>--version</code></dt>
<dd> print program version</dd></dl>
<p> Mandatory or optional arguments to long options are also mandatory or optional for any corresponding short options.</p>
<h2>REPORTING BUGS</h2>
<p> Report bugs to &lt;bug-grub [at] gnu.org&gt;.</p>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/8-grub-mkconfig/">grub-mkconfig</a></code>(8) </p>
<p> The full documentation for <code>grub-mkpasswd-pbkdf2</code> is maintained as a Texinfo manual. If the <code>info</code> and <code>grub-mkpasswd-pbkdf2</code> programs are properly installed at your site, the command</p>
<dl>
<dd> <code>info grub-mkpasswd-pbkdf2</code></dd></dl>
<p> should give you access to the complete manual. </p>
