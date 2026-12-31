---

title: "grub-mkfont(1)"
name: "grub-mkfont"
section: "1"
letter: "g"
url: "/docs/linux/man/1-grub-mkfont/"
description: "grub-mkfont – make GRUB font files"
---

<p>grub-mkfont – make GRUB font files</p> <h2>SYNOPSIS</h2>
<pre><code>grub-mkfont [OPTION...] [OPTIONS] FONT_FILES</code></pre><h2>DESCRIPTION</h2>
<p>Convert common font file formats into PF2</p>
<dl> 
<dt><b>-a</b>, <b>--force-autohint</b></dt> 
<dd>force autohint</dd> 
<dt><b>-b</b>, <b>--bold</b></dt> 
<dd>convert to bold font</dd> 
<dt><b>-c</b>, <b>--asce</b>=<i>NUM</i></dt> 
<dd>set font ascent</dd> 
<dt><b>-d</b>, <b>--desc</b>=<i>NUM</i></dt> 
<dd>set font descent</dd> 
<dt><b>-i</b>, <b>--index</b>=<i>NUM</i></dt> 
<dd>select face index</dd> 
<dt><b>--no-bitmap</b></dt> 
<dd>ignore bitmap strikes when loading</dd> 
<dt><b>--no-hinting</b></dt> 
<dd>disable hinting</dd> 
<dt><b>-n</b>, <b>--name</b>=<i>NAME</i></dt> 
<dd>set font family name</dd> 
<dt><b>-o</b>, <b>--output</b>=<i>FILE</i></dt> 
<dd>save output in FILE [required]</dd> 
<dt><b>-r</b>, <b>--range</b>=<i>FROM-TO[</i>,FROM-TO]</dt> 
<dd>set font range</dd> 
<dt><b>-s</b>, <b>--size</b>=<i>SIZE</i></dt> 
<dd>set font size</dd> 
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
<p>The full documentation for <b>grub-mkfont</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>grub-mkfont</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info grub-mkfont</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
