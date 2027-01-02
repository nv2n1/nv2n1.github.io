---
title: "mancha(1)"
name: "mancha"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mancha/"
description: "mancha – view manual pages via cha(1)"
---

<p>mancha – view manual pages via cha(1)</p> <h2>SYNOPSIS</h2>
<p>mancha [-M path] [section] name</p><p>mancha [-M path] [section] -k keyword</p><p>mancha -l file</p><h2>DESCRIPTION</h2>
<p><b>mancha</b> enables viewing man pages using the Chawan browser. It is analogous to the <b><a href="/docs/linux/man/1-w3mman/">w3mman</a></b>(1) utility.</p>
<p><b>mancha</b> executes <b>cha</b>(1) with the appropriate <i>man:</i>, <i>man-k:</i> or <i>man-l:</i> URLs. The protocol adapter then opens the man page and injects markup into it, e.g. man page references are converted into <i>man:</i> links.</p> <h2>OPTIONS</h2>
<p>Command line options are:</p>
<dl> 
<dt><b>-M</b> <i>path</i></dt> 
<dd>Set <i>path</i> as the MANPATH environment variable. See <b><a href="/docs/linux/man/1-man/">man</a></b>(1) for details of how this is interpreted.</dd> 
<dt><b>-k</b> <i>keyword</i></dt> 
<dd>Use <i>keyword</i> for keyword-based man page search.</dd> 
<dt><b>-l</b> <i>file</i></dt> 
<dd>Open the specified local <i>file</i> as a man page.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>Following environment variables are used:</p>
<dl> 
<dt><b>MANCHA_CHA</b></dt> 
<dd>If set, the contents of the variable are used instead of <i>cha</i>. (Note that the <i>cha</i> command is called through <b><a href="/docs/linux/man/3-system/">system</a></b>(3), so you do not have to override it so long as <i>cha</i> is found in your <b>PATH</b>.)</dd> 
<dt><b>MANCHA_MAN</b></dt> 
<dd>If set, the contents of the variable are used instead of <i>/usr/bin/man</i>.</dd> 
<dt><b>MANCHA_APROPOS</b></dt> 
<dd>If set, the contents of the variable are used instead of <i>/usr/bin/man</i>.</dd>
</dl> <p>(This is not a typo; normally (except on FreeBSD), <b>mancha</b> assumes that <b><a href="/docs/linux/man/1-man/">man</a></b>(1) is compatible with <b><a href="/docs/linux/man/1-apropos/">apropos</a></b>(1) and accepts the <i>-s</i> parameter. Overriding <b>MANCHA_MAN</b> therefore also overrides the command used for <b>man-k</b>, so long as <b>MANCHA_APROPOS</b> is not set.)</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-man/">man</a></b>(1), <b>cha</b>(1), <b>cha-cgi</b>(5), <b><a href="/docs/linux/man/1-w3mman/">w3mman</a></b>(1)</p>
