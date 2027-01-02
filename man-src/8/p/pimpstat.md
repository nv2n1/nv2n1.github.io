---
title: "pimpstat(8)"
name: "pimpstat"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pimpstat/"
description: "pimpstat – IMAP Proxy statistics"
---

<p> pimpstat – IMAP Proxy statistics</p> <h2>SYNOPSIS</h2>
<pre><code>pimpstat [-f config filename] [-h] [-c]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>pimpstat</b> command outputs statistics about the running <b>imapproxyd</b> process.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b></dt> 
<dd>Output one round of the &quot;simple command line output format&quot; (plain text) instead of the continuously updating curses interface.</dd> 
<dt><b>-f</b></dt> 
<dd>Specify the location of <i>imapproxy.conf</i> which contains the <i>stat_filename</i> directive, which specifies the file used for statistics.</dd> 
<dt><b>-h</b></dt> 
<dd>Show summary of options.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>imapproxyd</b>(8),</p> <h2>AUTHOR</h2>
<p>This manual page was written by Jose Luis Tallon &lt;jltallon@adv-solutions.net&gt; and Richard Laager &lt;rlaager@wiktel.com&gt; for the Debian GNU/Linux system (but may be used by others).</p>
