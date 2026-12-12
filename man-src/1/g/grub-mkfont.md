---

title: "grub-mkfont(1)"
name: "grub-mkfont"
section: "1"
letter: "g"
url: "/docs/linux/man/1-grub-mkfont/"
description: "grub-mkfont – make GRUB font files"
---

<p> grub-mkfont &#8211; make GRUB font files </p>
<h2>SYNOPSIS</h2>
<p> <code>grub-mkfont</code> [<i>OPTION</i>&#8230;] [<i>OPTIONS</i>] <i>FONT_FILES</i></p>
<h2>DESCRIPTION</h2>
<p> Convert common font file formats into PF2</p>
<dl>
<dt><code>-a</code>, <code>--force-autohint</code></dt>
<dd> force autohint</dd>
<dt><code>-b</code>, <code>--bold</code></dt>
<dd> convert to bold font</dd>
<dt><code>-c</code>, <code>--asce</code>=<i>NUM</i></dt>
<dd> set font ascent</dd>
<dt><code>-d</code>, <code>--desc</code>=<i>NUM</i></dt>
<dd> set font descent</dd>
<dt><code>-i</code>, <code>--index</code>=<i>NUM</i></dt>
<dd> select face index</dd>
<dt><code>-n</code>, <code>--name</code>=<i>NAME</i></dt>
<dd> set font family name</dd>
<dt><code>--no-bitmap</code></dt>
<dd> ignore bitmap strikes when loading</dd>
<dt><code>--no-hinting</code></dt>
<dd> disable hinting</dd>
<dt><code>-o</code>, <code>--output</code>=<i>FILE</i></dt>
<dd> save output in FILE [required]</dd>
<dt><code>-r</code>, <code>--range</code>=<i>FROM-TO[</i>,FROM-TO]</dt>
<dd> set font range</dd>
<dt><code>-s</code>, <code>--size</code>=<i>SIZE</i></dt>
<dd> set font size</dd>
<dt><code>-v</code>, <code>--verbose</code></dt>
<dd> print verbose messages.</dd>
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
<p> The full documentation for <code>grub-mkfont</code> is maintained as a Texinfo manual. If the <code>info</code> and <code>grub-mkfont</code> programs are properly installed at your site, the command</p>
<dl>
<dd> <code>info grub-mkfont</code></dd></dl>
<p> should give you access to the complete manual. </p>
