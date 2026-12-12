---

title: "grub2-mkfont(1)"
name: "grub2-mkfont"
section: "1"
letter: "g"
url: "/docs/linux/man/1-grub2-mkfont/"
description: "grub-mkfont — Convert common font file formats into the PF2 format."
---

<p> <code>grub-mkfont</code> &#8212; Convert common font file formats into the PF2 format. </p>
<h2>SYNOPSIS</h2>
<p> <code>grub-mkfont</code> [--ascii-bitmaps] [-a | --force-autohint]</p>
<dl>
<dd> [-b | --bold] [-c | --asce=<i>NUM</i>] [-d | --desc=<i>NUM</i>]</dd></dl>
<dl>
<dd> [-i | --index=<i>NUM</i>] [-n | --name=<i>NAME</i>] [--no-bitmap]</dd></dl>
<dl>
<dd> [--no-hinting] &lt;-o | --output=<i>FILE</i>&gt;</dd></dl>
<dl>
<dd> [-r | --range=<i>FROM-TO</i>[<i>,FROM-TO</i>]] [-s | --size=<i>SIZE</i>]</dd></dl>
<dl>
<dd> [-v | --verbose] [--width-spec] <i>FONT_FILES</i> </dd>
</dl>
<h2>DESCRIPTION</h2>
<p> <code>grub-mkfont</code> converts font files from common formats into the PF2 format used by GRUB. </p>
<h2>OPTIONS</h2>
<dl>
<dt>--ascii-bitmaps</dt>
<dd> Save only bitmaps for ASCII characters. </dd>
<dt>--force-autohint</dt>
<dd> Force generation of automatic hinting. </dd>
<dt>--bold</dt>
<dd> Convert font to bold. </dd>
<dt>--asce=<i>NUM</i></dt>
<dd> Set font ascent to <i>NUM</i>. </dd>
<dt>--desc=<i>NUM</i></dt>
<dd> Set font descent to <i>NUM</i>. </dd>
<dt>--index=<i>NUM</i></dt>
<dd> Select face index <i>NUM</i>. </dd>
<dt>--name=<i>NAME</i></dt>
<dd> Set font family to <i>NAME</i>. </dd>
<dt>--no-bitmap</dt>
<dd> Ignore bitmap strikes when loading. </dd>
<dt>--no-hinting</dt>
<dd> Disable hinting. </dd>
<dt>--output=<i>FILE</i></dt>
<dd> Save ouptut to <i>FILE</i>. This argument is required. </dd>
<dt>--range=<i>FROM-TO</i><i>,FROM-TO</i></dt>
<dd> Set the font ranges to each pair of <i>FROM</i>,<i>TO</i>. </dd>
<dt>--size=<i>SIZE</i></dt>
<dd> Set font size to <i>SIZE</i>. </dd>
<dt>--verbose</dt>
<dd> Print verbose messages. </dd>
<dt>--width-spec</dt>
<dd> Create a width summary file. </dd>
<dt><i>FONT_FILES</i></dt>
<dd> The input files to be converted. </dd>
</dl>
<h2>SEE ALSO</h2>
<p> <code>info grub</code> </p>
