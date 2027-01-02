---
title: "disk2zip(1)"
name: "disk2zip"
section: "1"
letter: "d"
url: "/docs/linux/man/1-disk2zip/"
description: "disk2zip – Commodore 1541 ZipCode compressor"
---

<p>disk2zip – Commodore 1541 ZipCode compressor</p> <h2>SYNOPSIS</h2>
<pre><code>disk2zip [options] imageﬁle.d64 [ zipcodeﬁle ]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents brieﬂy the <b>disk2zip</b> command.</p>
<p>The Commodore 1541 disk archiver ZipCode was developed in order to make it possible to transfer disk images over modem lines. Nowadays it is better to use <b><a href="/docs/linux/man/1-gzip/">gzip</a></b>(1) on the disk images. The <b>disk2zip</b> command is provided mainly for historical reasons, as a replacement for the ZipCode compressor.</p> <h2>OPTIONS</h2>
<p><b>disk2zip</b> follows the usual Unix command line syntax, with options starting with a dash (`<b>-</b>').</p>
<dl> 
<dt><b>--</b></dt> 
<dd>Stop processing options. This is useful if the ﬁrst ﬁle name argument begins with a dash.</dd> 
<dt><b>-i</b><i>iidd</i></dt> 
<dd>Use 0xii 0xdd (hexadecimal) as the disk identiﬁer. The default is 0x36 0x34, or `64'.</dd>
</dl> <h2>SECURITY</h2>
<p>The names of the created ZipCode ﬁles are preﬁxed with the strings <b>1!</b>, <b>2!</b>, <b>3!</b>, and <b>4!</b>, just like ZipCode works on the Commodore 64. Some Unix shells treat the character <b>!</b> specially. To avoid unpleasant situations, please refer to the documentation of the shell you are using.</p> <h2>AUTHOR</h2>
<p>The <b>disk2zip</b> utility was designed and implemented by Marko Mäkelä.</p> <h2>SEE ALSO</h2>
<p><b>cbmconvert</b>(1), <b>zip2disk</b>(1).</p>
