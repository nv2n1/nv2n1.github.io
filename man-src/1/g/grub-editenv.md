---

title: "grub-editenv(1)"
name: "grub-editenv"
section: "1"
letter: "g"
url: "/docs/linux/man/1-grub-editenv/"
description: "grub-editenv – edit GRUB environment block"
---

<p>grub-editenv – edit GRUB environment block</p> <h2>SYNOPSIS</h2>
<pre><code>grub-editenv [OPTION...] FILENAME COMMAND</code></pre><h2>DESCRIPTION</h2>
<p>Tool to edit environment block.</p>
<dl> 
 
<dd>Commands:</dd>
</dl>
<dl> 
<dt>create</dt> 
<dd>Create a blank environment block file.</dd> 
<dt>list</dt> 
<dd>List the current variables.</dd> 
<dt>set [NAME=VALUE ...]</dt> 
<dd>Set variables.</dd> 
<dt>unset [NAME ...]</dt> 
<dd>Delete variables.</dd>
<dd>Options:</dd></dl>
<dl> 
<dt>-?, <b>--help</b></dt> 
<dd>give this help list</dd> 
<dt><b>--usage</b></dt> 
<dd>give a short usage message</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>print verbose messages.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>print program version</dd>
</dl>
<p>If FILENAME is `-', the default value <i>/boot/grub/grubenv</i> is used.</p>
<p>There is no `delete' command; if you want to delete the whole environment block, use `rm /boot/grub/grubenv'.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-grub@gnu.org&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-grub-reboot/">grub-reboot</a></b>(8), <b><a href="/docs/linux/man/8-grub-set-default/">grub-set-default</a></b>(8)</p>
<p>The full documentation for <b>grub-editenv</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>grub-editenv</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info grub-editenv</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
