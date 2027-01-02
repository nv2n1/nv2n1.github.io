---
title: "nspatch(1)"
name: "nspatch"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nspatch/"
description: "nspatch – run `nsdiff | nsupdate` with error handling"
---

<p>nspatch – run `nsdiff | nsupdate` with error handling</p> <h2>SYNOPSIS</h2>
<pre><code>nspatch [-hVv] [-r count]
-- [nsdiff options] -- [nsupdate options]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>nspatch</b> utility runs `&quot;nsdiff | nsupdate&quot;` and checks that both programs complete successfully. It suppresses their output unless there is an error, in a manner suitable for running from <b>cron</b>.</p>
<p>The <b>nsupdate</b> script produced by <b>nsdiff</b> includes a prerequisite check to detect and fail if there is a concurrent update. These failures are detected by <b>nspatch</b> which retries the update.</p>
<p>Rather than using a pipe, <b>nspatch</b> uses temporary files to store the output of <b>nsdiff</b> and <b>nsupdate</b>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Display this documentation.</dd> 
<dt><b>-V</b></dt> 
<dd>Display version information.</dd> 
<dt><b>-r</b> <i>count</i></dt> 
<dd>If the update fails because of a concurrent update, <b>nspatch</b> will retry up to <i>count</i> times. The default retry <i>count</i> is 2.</dd> 
<dt><b>-v</b></dt> 
<dd>Turn on verbose mode, so the output from <b>nsdiff</b> and <b>nsupdate</b> is printed even if they are successful. (By default it is suppressed.) <p>The verbose option is passed on to <b>nsdiff</b>. If <b>nspatch</b> is not given the <b>-v</b> option, it passes the <b>-v ''</b> option to <b>nsdiff</b>. If <b>nspatch</b> is given the <b>-v</b> option, it passes the <b>-v 'qr'</b> option to <b>nsdiff</b>.</p> </dd>
</dl> <h2>EXIT STATUS</h2>
<p>The <b>nspatch</b> utility returns 0 if no change is required or if the update is successful, or 1 if there is an error.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt>&quot;TMPDIR&quot;</dt> 
<dd>Location for temporary files.</dd>
</dl> <h2>VERSION</h2>
<pre>  This is nspatch-1.85 &lt;https://dotat.at/prog/nsdiff/&gt;
  Written by Tony Finch &lt;fanf2@cam.ac.uk&gt; &lt;dot@dotat.at&gt;
  at Cambridge University Information Services.
  You may do anything with this. It has no warranty.
</pre> <h2>SEE ALSO</h2>
<p><b>nsdiff</b>(1), <b><a href="/docs/linux/man/1-nsupdate/">nsupdate</a></b>(1), <b><a href="/docs/linux/man/8-cron/">cron</a></b>(8)</p>
