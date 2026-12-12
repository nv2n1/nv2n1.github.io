---

title: "hdifftopam(1)"
name: "hdifftopam"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hdifftopam/"
description: "hdifftopam – convert horizontal difference image to original PAM image"
---

<p> hdifftopam &#8211; convert horizontal difference image to original PAM image</p>
<h2>SYNOPSIS</h2>
<p> <code>hdifftopam</code>[<i>pamfile</i>] [<code>-pnm</code>] [<code>-verbose</code>] </p>
<p> Minimum unique abbreviation of option is acceptable. You may use double hyphens instead of single hyphen to denote options. You may use white space in place of the equals sign to separate an option name from its value. </p>
<h2>DESCRIPTION</h2>
<p> This program is part of <code><a href="/docs/linux/man/1-netpbm/">Netpbm</a></code>(1) </p>
<p> <code>hdifftopam</code> undoes what <code>pamtohdiff</code> does. </p>
<h2>OPTIONS</h2>
<dl>
<dt><code>-pnm</code></dt>
<dd>
&nbsp;&nbsp;This option tells&nbsp;<code>hdifftopam</code>&nbsp;to create a PNM image&nbsp;(i.e. PGM or<br/>
&nbsp;&nbsp;PPM).&nbsp;&nbsp;Without it,&nbsp;<code>hdifftopam</code>&nbsp;creates a PAM image&nbsp;(with a<br/>
&nbsp;&nbsp;tuple type of&nbsp;&quot;unhdiff&quot;).&nbsp;&nbsp;If the PAM does not have the proper depth<br/>
&nbsp;&nbsp;to be a PGM or PPM&nbsp;(i.e. 1 or 3)&nbsp;and you specify&nbsp;<code>-pnm</code>,<br/>
&nbsp;&nbsp;<code>hdifftopam</code>&nbsp;fails. </dd>
</dl>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/1-pamtohdiff/">pamtohdiff</a></code>(1) </p>
<h2>AUTHOR</h2>
<p> Bryan Henderson </p>
