---

title: "grub-syslinux2cfg(1)"
name: "grub-syslinux2cfg"
section: "1"
letter: "g"
url: "/docs/linux/man/1-grub-syslinux2cfg/"
description: "grub-syslinux2cfg – transform syslinux config into grub.cfg"
---

<p>grub-syslinux2cfg – transform syslinux config into grub.cfg</p> <h2>SYNOPSIS</h2>
<pre><code>grub-syslinux2cfg [OPTION...] FILE</code></pre><h2>DESCRIPTION</h2>
<p>Transform syslinux config into GRUB one.</p>
<dl> 
<dt><b>-c</b>, <b>--cwd</b>=<i>DIR</i></dt> 
<dd>current directory of syslinux [default is parent directory of input file].</dd> 
<dt><b>-i</b>, <b>--isolinux</b></dt> 
<dd>assume input is an isolinux configuration file.</dd> 
<dt><b>-o</b>, <b>--output</b>=<i>FILE</i></dt> 
<dd>write output to FILE [default=stdout].</dd> 
<dt><b>-p</b>, <b>--pxelinux</b></dt> 
<dd>assume input is a pxelinux configuration file.</dd> 
<dt><b>-r</b>, <b>--root</b>=<i>DIR</i></dt> 
<dd>root directory of the syslinux disk [default=/].</dd> 
<dt><b>-s</b>, <b>--syslinux</b></dt> 
<dd>assume input is a syslinux configuration file.</dd> 
<dt><b>-t</b>, <b>--target-root</b>=<i>DIR</i></dt> 
<dd>root directory as it will be seen on runtime [default=/].</dd> 
<dt><b>-T</b>, <b>--target-cwd</b>=<i>DIR</i></dt> 
<dd>current directory of syslinux as it will be seen on runtime [default is parent directory of input file].</dd> 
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
<p><b>grub-menulst2cfg</b>(8)</p>
<p>The full documentation for <b>grub-syslinux2cfg</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>grub-syslinux2cfg</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info grub-syslinux2cfg</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
