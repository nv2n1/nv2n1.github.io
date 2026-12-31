---

title: "grub-mklayout(1)"
name: "grub-mklayout"
section: "1"
letter: "g"
url: "/docs/linux/man/1-grub-mklayout/"
description: "grub-mklayout – generate a GRUB keyboard layout file"
---

<p>grub-mklayout – generate a GRUB keyboard layout file</p> <h2>SYNOPSIS</h2>
<pre><code>grub-mklayout [OPTION...] [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>grub-mklayout processes a keyboard layout description in <b><a href="/docs/linux/man/5-keymaps/">keymaps</a></b>(5) format into a format that can be used by GRUB's <b>keymap</b> command.</p>
<p>Generate GRUB keyboard layout from Linux console one.</p>
<dl> 
<dt><b>-i</b>, <b>--input</b>=<i>FILE</i></dt> 
<dd>set input filename. Default is STDIN</dd> 
<dt><b>-o</b>, <b>--output</b>=<i>FILE</i></dt> 
<dd>set output filename. Default is STDOUT</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>print verbose messages.</dd> 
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
<p>The full documentation for <b>grub-mklayout</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>grub-mklayout</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info grub-mklayout</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
