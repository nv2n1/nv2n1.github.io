---
title: "crashlistout(1)"
name: "crashlistout"
section: "1"
letter: "c"
url: "/docs/linux/man/1-crashlistout/"
description: "crashlistout – List the mail files waiting to go out in the specified directory."
---

<p>crashlistout – List the mail files waiting to go out in the specified directory.</p> <h2>SYNOPSIS</h2>
<pre><code>crashlistout DIRECTORY [outbounddir] ZONE [zonenumber] PATTERN [string] [VERBOSE]</code></pre><h2>DESCRIPTION</h2>
<p>Checks the specified directory for outgoing mail files and prints the information that was found. If no outbound directory is specified, it uses the path specified in the environment variable CMOUTBOUND. If a zone is not specified, it uses that defined the environment variable CMOUTBOUNDZONE or defaults to 2.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><i>(DIRECTORY) &lt;string&gt;</i></dt> 
<dd>The directory being checked.</dd> 
<dt><i>(ZONE) &lt;string&gt;</i></dt> 
<dd>Specify the primary zone. Defaults to 2.</dd> 
<dt><i>(PATTERN) &lt;string&gt;</i></dt> 
<dd>The specific node pattern to listed.</dd> 
<dt><i>VERBOSE</i></dt> 
<dd>If the listing should be verbose.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>crashmail</b>(1),</p> <h2>AUTHOR</h2>
<p>CrashMail is written by Johan Billing &lt;billing@df.lth.se&gt;.</p>
<p>This manual page was written by Robert James Clay &lt;jame@rocasa.us&gt;.</p>
