---

title: "grub2-render-label(1)"
name: "grub2-render-label"
section: "1"
letter: "g"
url: "/docs/linux/man/1-grub2-render-label/"
description: "grub-render-label — Render an Apple disk label."
---

<p> <code>grub-render-label</code> &#8212; Render an Apple disk label. </p>
<h2>SYNOPSIS</h2>
<p> <code>grub-render-label</code> [-b | --bgcolor=<i>COLOR</i>] [-c | --color=<i>COLOR</i>]</p>
<dl>
<dd> [-f | --font=<i>FILE</i>] [-i | --input=<i>FILE</i>]</dd></dl>
<dl>
<dd> [-o | --output=<i>FILE</i>] [-t | --text=<i>STRING</i>]</dd></dl>
<dl>
<dd> [-v | --verbose] </dd>
</dl>
<h2>DESCRIPTION</h2>
<p> <code>grub-render-label</code> renders an Apple disk label (.disk_label) file. </p>
<h2>OPTIONS</h2>
<dl>
<dt><code>--color</code>=<i>COLOR</i></dt>
<dd> Use <i>COLOR as the color for generated labels. </dd>
<dt></i><code>--bgcolor</code>=<i>COLOR</i></dt>
<dd> Use <i>COLOR</i> as the background color for generated labels. </dd>
<dt><code>--font</code>=<i>FILE</i></dt>
<dd> Use <i>FILE</i> as the font file for generated labels. </dd>
<dt>--input=<i>FILE</i></dt>
<dd> Read input text from <i>FILE</i>. </dd>
<dt>--output=<i>FILE</i></dt>
<dd> Render output to <i>FILE</i>. </dd>
<dt>--text=<i>STRING</i></dt>
<dd> Use <i>STRING</i> as input text. </dd>
<dt>--verbose</dt>
<dd> Print verbose output. </dd>
</dl>
<h2>SEE ALSO</h2>
<p> <code>info grub</code> </p>
