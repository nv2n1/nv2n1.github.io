---
title: "logit(1)"
name: "logit"
section: "1"
letter: "l"
url: "/docs/linux/man/1-logit/"
description: "logit – Write log"
---

<p>logit – Write log</p>

 <h2>SYNOPSIS</h2>
<pre><code>logit [OPTIONS] [MESSAGE]</code></pre><h2>DESCRIPTION</h2>
<p>Write <i>MESSAGE</i> (or stdin) to syslog, or file (with logrotate)</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>This help text  </dd> 
<dt><b>-p</b><i> PRIO</i></dt> 
<dd>Priority (numeric or facility.level pair)  </dd> 
<dt><b>-t</b><i> TAG</i></dt> 
<dd>Log using the specified tag (defaults to user name)  </dd> 
<dt><b>-s</b></dt> 
<dd>Log to stderr as well as the system log  </dd> 
<dt><b>-f</b><i> FILE</i></dt> 
<dd>File to write log messages to, instead of syslog  </dd> 
<dt><b>-n</b><i> SIZE</i></dt> 
<dd>Number of bytes before rotating, default: 200 kB  </dd> 
<dt><b>-r</b><i> NUM</i></dt> 
<dd>Number of rotated files to keep, default: 5  </dd> 
<dt><b>-v</b></dt> 
<dd>Show program version   </dd>
</dl> <h2>AUTHOR</h2>
<p><b>logit</b> is written by <a href="mailto:cmatsuoka@gmail.com">Claudio Matsuoka</a> and <a href="mailto:troglobit@gmail.com">Joachim Nilsson</a>.</p>
<p>This manual page was written by <a href="mailto:mmyangfl@gmail.com">Yangfl</a> for the Debian Project (and may be used by others).</p>
