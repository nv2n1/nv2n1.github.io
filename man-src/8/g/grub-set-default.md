---
title: "grub-set-default(8)"
name: "grub-set-default"
section: "8"
letter: "g"
url: "/docs/linux/man/8-grub-set-default/"
description: "grub-set-default – set the saved default boot entry for GRUB"
---

<p>grub-set-default – set the saved default boot entry for GRUB</p> <h2>SYNOPSIS</h2>
<pre><code>grub-set-default [OPTION] MENU_ENTRY</code></pre><h2>DESCRIPTION</h2>
<p>Set the default boot menu entry for GRUB. This requires setting GRUB_DEFAULT=saved in <i>/etc/default/grub</i>.</p>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>print this message and exit</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>print the version information and exit</dd> 
<dt><b>--boot-directory</b>=<i>DIR</i></dt> 
<dd>expect GRUB images under the directory DIR/grub instead of the <i>/boot/grub</i> directory</dd>
</dl>
<p>MENU_ENTRY is a number, a menu item title or a menu item identifier.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-grub@gnu.org&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-grub-reboot/">grub-reboot</a></b>(8), <b><a href="/docs/linux/man/1-grub-editenv/">grub-editenv</a></b>(1)</p>
<p>The full documentation for <b>grub-set-default</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>grub-set-default</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info grub-set-default</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
