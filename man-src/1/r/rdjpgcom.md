---

title: "rdjpgcom(1)"
name: "rdjpgcom"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rdjpgcom/"
description: "rdjpgcom – display text comments from a JPEG file"
---

<p>rdjpgcom – display text comments from a JPEG file</p> <h2>SYNOPSIS</h2>
<pre><code>rdjpgcom [ -raw ] [ -verbose ] [ filename ]</code></pre><h2>DESCRIPTION</h2>
<p><b>rdjpgcom</b> reads the named JPEG/JFIF file, or the standard input if no file is named, and prints any text comments found in the file on the standard output.</p>
<p>The JPEG standard allows &quot;comment&quot; (COM) blocks to occur within a JPEG file. Although the standard doesn't actually define what COM blocks are for, they are widely used to hold user-supplied text strings. This lets you add annotations, titles, index terms, etc to your JPEG files, and later retrieve them as text. COM blocks do not interfere with the image stored in the JPEG file. The maximum size of a COM block is 64K, but you can have as many of them as you like in one JPEG file.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-raw</b></dt> 
<dd>Normally <b>rdjpgcom</b> escapes non-printable characters in comments, for security reasons. This option avoids that.</dd>
</dl>
<p><b>-verbose</b> Causes <b>rdjpgcom</b> to also display the JPEG image dimensions.</p>
<p>Switch names may be abbreviated, and are not case sensitive.</p> <h2>HINTS</h2>
<p><b>rdjpgcom</b> does not depend on the IJG JPEG library. Its source code is intended as an illustration of the minimum amount of code required to parse a JPEG file header correctly.</p>
<p>In <b>-verbose</b> mode, <b>rdjpgcom</b> will also attempt to print the contents of any &quot;APP12&quot; markers as text. Some digital cameras produce APP12 markers containing useful textual information. If you like, you can modify the source code to print other APPn marker types as well.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-cjpeg/">cjpeg</a></b>(1), <b><a href="/docs/linux/man/1-djpeg/">djpeg</a></b>(1), <b><a href="/docs/linux/man/1-jpegtran/">jpegtran</a></b>(1), <b><a href="/docs/linux/man/1-wrjpgcom/">wrjpgcom</a></b>(1)</p> <h2>AUTHOR</h2>
<p>Independent JPEG Group</p>
