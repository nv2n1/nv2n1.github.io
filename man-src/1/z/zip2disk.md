---
title: "zip2disk(1)"
name: "zip2disk"
section: "1"
letter: "z"
url: "/docs/linux/man/1-zip2disk/"
description: "zip2disk – Commodore 1541 ZipCode extractor"
---

<p>zip2disk – Commodore 1541 ZipCode extractor</p> <h2>SYNOPSIS</h2>
<pre><code>zip2disk zipcodeﬁle [ imageﬁle.d64 ]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents brieﬂy the <b>zip2disk</b> command.</p>
<p>The Commodore 1541 disk archiver ZipCode was developed in order to make it possible to transfer disk images over modem lines. Nowadays it is better to use <b><a href="/docs/linux/man/1-gzip/">gzip</a></b>(1) on the disk images. The <b>zip2disk</b> command can be used to convert ZipCode archives to 1541 disk images.</p> <h2>SECURITY</h2>
<p>The ZipCode ﬁle names must be preﬁxed with the strings <b>1!</b>, <b>2!</b>, <b>3!</b>, and <b>4!</b>, just like ZipCode works on the Commodore 64. Some Unix shells treat the character <b>!</b> specially. To avoid unpleasant situations, please refer to the documentation of the shell you are using.</p> <h2>BUGS</h2>
<p>The sector-level disk identiﬁer stored in the ZipCode ﬁles is not included in the disk image.</p> <h2>AUTHOR</h2>
<p>The <b>zip2disk</b> utility was originally written by Paul David Doherty. It was improved and packaged by Marko Mäkelä.</p> <h2>SEE ALSO</h2>
<p><b>cbmconvert</b>(1), <b>disk2zip</b>(1).</p>
