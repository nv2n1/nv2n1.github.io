---

title: "grub-kbdcomp(1)"
name: "grub-kbdcomp"
section: "1"
letter: "g"
url: "/docs/linux/man/1-grub-kbdcomp/"
description: "grub-kbdcomp – generate a GRUB keyboard layout file"
---

<p>grub-kbdcomp – generate a GRUB keyboard layout file</p> <h2>SYNOPSIS</h2>
<pre><code>grub-kbdcomp -o OUTPUT CKBMAP_ARGUMENTS...</code></pre><h2>DESCRIPTION</h2>
<p>grub-kbdcomp processes a X keyboard layout description in <b><a href="/docs/linux/man/5-keymaps/">keymaps</a></b>(5) format into a format that can be used by GRUB's <b>keymap</b> command.</p>
<p>Make GRUB keyboard layout file.</p>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>print this message and exit</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>print the version information and exit</dd> 
<dt><b>-o</b>, <b>--output</b>=<i>FILE</i></dt> 
<dd>save output in FILE [required]</dd>
</dl>
<p>grub-kbdcomp generates a keyboard layout for GRUB using ckbcomp</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-grub@gnu.org&gt;.</p> <h2>SEE ALSO</h2>
<p><b>grub-mklayout</b>(8)</p>
<p>The full documentation for <b>grub-kbdcomp</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>grub-kbdcomp</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info grub-kbdcomp</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
