---
title: "dhelp(1)"
name: "dhelp"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dhelp/"
description: "dhelp – Debian online help"
---

<p>dhelp – Debian online help</p> <h2>SYNOPSIS</h2>
<pre><code>dhelp [string]</code></pre><h2>DESCRIPTION</h2>
<p>You can use the <b>dhelp</b> program to access the Debian online help system. This online help is based on HTML documents that are registered to the dhelp system.</p>
<p>If you have installed the <b>swish++</b> package, you can search all HTML documents with this program.</p>
<p>To browse the index of the registered HTML documents just enter:</p>

<p>dhelp</p>
<p>To search the HTML documents without a HTTP server you can use:</p>

<p>dhelp <i>string</i></p>
<p>If you've installed a HTTP server, you can browse the dhelp index under the following address:</p>

<p>http://localhost/doc/HTML/index.html</p>
 <h2>ENVIRONMENT</h2>
<dl> 
<dt>BROWSER</dt> 
<dd>Use $BROWSER as WWW browser.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>dhelp_parse(8)</p> <h2>AUTHOR</h2>
<p>This package was written by Marco Budde (Budde@tu-harburg.de) and modified by Stefan Hornburg (Racke) &lt;racke@linuxia.de&gt;.</p>
