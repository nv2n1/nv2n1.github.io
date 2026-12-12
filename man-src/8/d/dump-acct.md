---
title: "dump-acct(8)"
name: "dump-acct"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dump-acct/"
description: "dump-acct – print an acct/pacct file in human-readable format"
---

<p>dump-acct &#8211; print an acct/pacct file in human-readable format</p>
<h2>Synopsis</h2>
<p><code>dump-acct</code> [<code>-r</code>|<code>--reverse</code>] [<code>-R</code>|<code>--raw</code>] [<code>-n</code>|<code>--num</code>&nbsp;<i>recs</i>] [<code>--byte-swap</code>] [<code>--format</code>] [<code>--ahz</code>&nbsp;<i>freq</i>] [<code>-h</code>|<code>--help</code>] [<i>files</i>] </p>
<h2>Description</h2>
<p>The dump-acct command transforms the output <code>file</code> from the accton format to the human-readable format: one record per line. Each record consists of severald fields which are separated by character &quot;|&quot; (the meaning of concreate field depends on the version of kernel package &#8211; with which the accton file was created). </p>
<h2>Options</h2>
<p>The following options are supported:</p>
<dl>
<dt><code>-r, --reverse</code></dt>
<dd>Print the output in reverse order.</dd>
<dt><code>-R, --raw</code></dt>
<dd>The records will be printed without any parsing.</dd>
<dt><code>-n, --num NUMRECS</code></dt>
<dd>Display only the first NUMRECS number of records.</dd>
<dt><code>--byteswap</code></dt>
<dd>Swap the bytes (relative to your system&#8217;s native byte order) in &#8211;raw output.</dd>
<dt><code>--format</code></dt>
<dd>Set output format with &#8211;raw option.</dd>
<dt><code>--ahz FREQ</code></dt>
<dd>Set the AHZ (platform dependent frequency in Hertz) to FREQ.</dd>
<dt><code>-h, --help</code></dt>
<dd>Print a help message and the default location of the process accounting file and exit. </dd>
</dl>
<h2>See Also</h2>
<p>accton (8), lastcomm (1) </p>
