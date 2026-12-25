---
title: "lpmove(8)"
name: "lpmove"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lpmove/"
description: "lpmove – move a job or all jobs to a new destination"
---

<p>lpmove – move a job or all jobs to a new destination</p> <h2>SYNOPSIS</h2>
<pre><code>lpmove [ -h server[:port] ] [
    -E ] [ -U username ] job destination
  
  lpmove [ -h server[:port] ] [ -E ] [
    -U username ] source destination</code></pre><h2>DESCRIPTION</h2>
<p><b>lpmove</b> moves the specified <i>job</i> or all jobs from <i>source</i> to <i>destination</i>. <i>job</i> can be the job ID number or the old destination and job ID.</p> <h2>OPTIONS</h2>
<p>The <b>lpmove</b> command supports the following options:</p>
<dl> 
<dt><b>-E</b></dt> 
<dd>Forces encryption when connecting to the server.</dd> 
<dt><b>-U </b><i>username</i></dt> 
<dd>Specifies an alternate username.</dd> 
<dt><b>-h </b><i>server</i>[<b>:</b><i>port</i>]</dt> 
<dd>Specifies an alternate server. Note: This option must occur before all others.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Move job 123 from &quot;oldprinter&quot; to &quot;newprinter&quot;:</p>
<pre>    lpmove 123 newprinter
            <i>or</i>
    lpmove oldprinter-123 newprinter
</pre>
<p>Move all jobs from &quot;oldprinter&quot; to &quot;newprinter&quot;:</p>
<pre>    lpmove oldprinter newprinter</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-cancel/">cancel</a></b>(1), <b><a href="/docs/linux/man/1-lp/">lp</a></b>(1), <b><a href="/docs/linux/man/1-lpr/">lpr</a></b>(1), <b><a href="/docs/linux/man/1-lprm/">lprm</a></b>(1), <br/> CUPS Online Help (http://localhost:631/help)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2020-2024 by OpenPrinting.</p>
