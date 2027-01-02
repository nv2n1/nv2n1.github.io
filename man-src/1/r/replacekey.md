---
title: "replacekey(1)"
name: "replacekey"
section: "1"
letter: "r"
url: "/docs/linux/man/1-replacekey/"
description: "replacekey – replace keywords in a FITS header"
---

<p>replacekey – replace keywords in a FITS header</p> <h2>SYNOPSIS</h2>
<pre><code>replacekey [options] &lt;in&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>replacekey</b> is aimed at replacing keywords in a FITS file's header by new keywords provided by the user on the command-line.</p> <h2>ALGORITHM</h2>
<p>The user can provide a new_keyword, an old_keyword, a value and a comment. <b>replacekey</b> first searchs for old_keyword if provided. If it finds it, it replaces the associated card by the new one (new_keyword=value/comment). If old_keyword is either not found or not provided, <b>replacekey</b> searchs for new_keyword, and if it finds it, replaces the associated card by the new one (new_keyword=value/comment). new_keyword has to be provided.</p>
<p>Examples: You want to change the value of VALUE from 32 to 16 in myfile.fits: % replacekey -k &quot;VALUE&quot; -v &quot;16&quot; myfile.fits</p>
<p>If you want to replace the card with the keyword OLD by &quot;NEW = 3.14 / This is a usefull key&quot; in myfile.fits: % replacekey -k &quot;NEW&quot; -v &quot;3.14&quot; -c &quot;This is a usefull key&quot; -K &quot;OLD&quot; myfile.fits</p>
<p>If your do not care about the HISTORY cards you have in the header, and want to replace the first one by VALUE=32, you would do: <br/> % replacekey -k &quot;VALUE&quot; -v &quot;32&quot; -K &quot;HISTORY&quot; myfile.fits</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-k or --key key</b></dt> 
<dd>To provide the new keyword.</dd> 
<dt><b>-K or --old key</b></dt> 
<dd>To provide the old keyword.</dd> 
<dt><b>-v or --val val</b></dt> 
<dd>To provide the new value.</dd> 
<dt><b>-c or --com com</b></dt> 
<dd>To provide the new comment.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>hierarch28</b> to convert HIERARCH ESO keywords to regular 8-char keywords.</p> <h2>FILES</h2>
<p>Files shall all comply with FITS format</p> <h2>BUGS</h2>
<p>Modifications are so far only possible in the main header, not in the extensions.</p>
