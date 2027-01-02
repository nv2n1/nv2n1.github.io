---
title: "mwcfeedserver(1)"
name: "mwcfeedserver"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mwcfeedserver/"
description: "mwc, mwcfeedserver – program for monitoring changes of Websites"
---

<p>mwc, mwcfeedserver – program for monitoring changes of Websites</p> <h2>SYNOPSIS</h2>
<pre><code>mwc [--config[=config] --dry-run[=shortname]]
mwcfeedserver [--config[=config] --port[=port]]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>mwc and</b> <br/> <b>mwcfeedserver</b> commands.</p>
<p><b>mwc</b> is a program that monitor websites and send mails after detect changes.</p> <h2>OPTIONS</h2>
<p>These programs follow the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options is included below.</p>
<dl> 
<dt><b>--config=CONFIG</b></dt> 
<dd>Path and filename of the config - file.</dd> 
<dt><b>--dry-run=SHORTNAME</b></dt> 
<dd>Test the entry SHORTNAME from config without sending a mail.</dd> 
<dt><b>--port=PORT</b></dt> 
<dd>Port (Standard = 8000) where Feedserver is listen</dd>
</dl> <h2>AUTHOR</h2>
<p>The Sleuth Kit was written by Michael Till Beck &lt;Debianguru@gmx.de&gt;.</p>
<p>This manual page was written by Jörg Frings-Fürst &lt;debian@jff-webhosting.net&gt; for the Debian project (but may be used by others).</p>
