---
title: "grub-reboot(8)"
name: "grub-reboot"
section: "8"
letter: "g"
url: "/docs/linux/man/8-grub-reboot/"
description: "grub-reboot – set the default boot entry for GRUB, for the next boot only"
---

<p>grub-reboot – set the default boot entry for GRUB, for the next boot only</p> <h2>SYNOPSIS</h2>
<pre><code>grub-reboot [OPTION] MENU_ENTRY</code></pre><h2>DESCRIPTION</h2>
<p>Set the default boot menu entry for GRUB, for the next boot only.</p>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>print this message and exit</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>print the version information and exit</dd> 
<dt><b>--boot-directory</b>=<i>DIR</i></dt> 
<dd>expect GRUB images under the directory DIR/grub instead of the <i>/boot/grub</i> directory</dd>
</dl>
<p>MENU_ENTRY is a number, a menu item title or a menu item identifier. Please note that menu items in submenus or sub-submenus require specifying the submenu components and then the menu item component. The titles should be separated using the greater-than character (&gt;) with no extra spaces. Depending on your shell some characters including &gt; may need escaping. More information about this is available in the GRUB Manual in the section about the 'default' command.</p>
<p>NOTE: In cases where GRUB cannot write to the environment block, such as when it is stored on an MDRAID or LVM device, the chosen boot menu entry will remain the default even after reboot.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-grub@gnu.org&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-grub-set-default/">grub-set-default</a></b>(8), <b><a href="/docs/linux/man/1-grub-editenv/">grub-editenv</a></b>(1)</p>
<p>The full documentation for <b>grub-reboot</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>grub-reboot</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info grub-reboot</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
