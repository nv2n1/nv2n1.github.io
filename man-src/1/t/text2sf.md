---
title: "text2sf(1)"
name: "text2sf"
section: "1"
letter: "t"
url: "/docs/linux/man/1-text2sf/"
description: "sf2text, text2sf – program to convert between SBK or SF2 (SoundFont) and text format"
---

<p>sf2text, text2sf – program to convert between SBK or SF2 (SoundFont) and text format</p> <h2>SYNOPSIS</h2>
<pre><code>sf2text soundfont [outputfile]
txt2sf text-file original-file output-file</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>sf2text</b>, and <b>text2sf</b> commands. This manual page was written for the Debian GNU/Linux distribution (but may be used by others), because the original program does not have a manual page.</p>
<p>All these programs are used for converting from various common patch file formats (SoundFont) into a proprietary format used by older versions of the AWE32 driver. Although newer versions of the driver and utilities are still compatible with these formats, these formats do not support multiple layer voices, and in general, you should use <a href="/docs/linux/man/1-sfxload/">sfxload</a>(1), and gusload(1) to load SoundFonts or GUS patches directly. <b>sf2text</b> is a program which converts SoundFont (.SBK and .SF2) files into an intermediate text format used by text2sf. <b>txt2sf</b> is a program which converts the text format output by sf2text into a binary format &quot;sf2&quot; file. This file can be read by <a href="/docs/linux/man/1-sfxload/">sfxload</a>(1).</p> <h2>OPTIONS</h2>
<p>sf2text, and text2sf do not support any options.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-sfxload/">sfxload</a>(1), gusload(1)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Tom Lees &lt;tom@lpsg.demon.co.uk&gt;, for the Debian GNU/Linux system.</p>
<p>The AWE32 driver and utilities were written by Takashi Iwai &lt;iwai@dragon.mm.t.u-tokyo.ac.jp&gt;.</p>
