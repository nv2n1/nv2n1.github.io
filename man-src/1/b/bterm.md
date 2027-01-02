---
title: "bterm(1)"
name: "bterm"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bterm/"
description: "bterm – framebuffer terminal emulator"
---

<p>bterm – framebuffer terminal emulator</p> <h2>SYNOPSIS</h2>
<pre><code>bterm -f font.bgf [-s scale] [-l locale] [program]</code></pre><h2>DESCRIPTION</h2>
<p><b>bterm</b> is a terminal emulator for the Linux framebuffer. It supports multibyte locales and wide characters, in addition to basic terminal features such as cursor positioning.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-f font.bgf</b></dt> 
<dd>Specify the font. BGF fonts are produced by <b>bdftobogl</b>(1) from standard BDF font files.</dd> 
<dt><b>-s scale</b></dt> 
<dd>Specify the font scale factor, 0 for auto.</dd> 
<dt><b>-l locale</b></dt> 
<dd>Specify a locale for <b>bterm</b> and processes run within it. The locale may also be specified normally in the environment. If a locale, especially one with a different character set than the current locale, will be used inside of <b>bterm,</b> it should be specified on the command line.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The following exit values are returned:</p>
<dl> 
<dt>0</dt> 
<dd>Successful completion.</dd> 
<dt>1-125</dt> 
<dd>Exit code from executed program</dd> 
<dt>127</dt> 
<dd>Failed to exec program</dd> 
<dt>&gt;=128</dt> 
<dd>Program terminated by signal.</dd>
</dl> <h2>NOTES</h2>
<p>On Debian systems, one appropriate BDF font can be found in the <b>bf-utf-source</b> package.</p> <h2>SEE ALSO</h2>
<p><b>bdftobogl</b>(1)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Daniel Jacobowitz &lt;dan@debian.org&gt;.</p>
