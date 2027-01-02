---
title: "f3write(1)"
name: "f3write"
section: "1"
letter: "f"
url: "/docs/linux/man/1-f3write/"
description: "f3write, f3read – test real flash memory capacity"
---

<p><b>f3write, f3read </b>- test real flash memory capacity</p> <h2>SYNOPSIS</h2>
<pre><code>f3write [--start-at=NUM] [--end-at=NUM] &lt;PATH&gt;
f3read  [--start-at=NUM] [--end-at=NUM] &lt;PATH&gt;</code></pre><h2>DESCRIPTION</h2>
<p>F3 (Fight Flash Fraud or Fight Fake Flash) tests the full capacity of a flash card (flash drive, flash disk, pendrive). It writes to the card and then checks if can read it. It will assure you haven't been sold a card with a smaller capacity than stated.</p>
<p>When writing to flash drive, <b>f3write</b> fills the filesystem with 1GB files named N.h2w, where N is a number (i.e. /[0-9]+/).</p>
<p>WARNING: all data on the tested disk might be lost!</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--start-at</b>=NUM</dt> 
<dd>Initial number of file names. Default value is 1.</dd> 
<dt><b>--end-at</b>=NUM</dt> 
<dd>Final number of file names. Default value is &quot;infinity&quot;.</dd>
</dl> <h2>EXAMPLE</h2>
<p>To write over a flash drive mounted at /media/TEST:</p>

<pre>      $ f3write /media/TEST
</pre><p>To read this flash drive:</p>
<pre>      $ f3read /media/TEST</pre> <h2>SEE ALSO</h2>
<p>For detailed information about the F3 tools, see:</p>
<p>https://fight-flash-fraud.readthedocs.io/en/stable/</p> <h2>AUTHOR</h2>
<p>F3 was written by Michel Machado &lt;michel@digirati.com.br&gt;. This manual page was first written by Joao Eriberto Mota Filho &lt;eriberto@eriberto.pro.br&gt;.</p>
