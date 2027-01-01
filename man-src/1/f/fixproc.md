---
title: "fixproc(1)"
name: "fixproc"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fixproc/"
description: "fixproc – Fixes a process by performing the specified action."
---

<p>fixproc – Fixes a process by performing the specified action.</p> <h2>SYNOPSIS</h2>
<pre><code>fixproc [-min n] [-max n] [-check | -kill | -restart | -exist | -fix] proc ...</code></pre><h2>DESCRIPTION</h2>
<p>Fixes a process named &quot;proc&quot; by performing the specified action. The actions can be check, kill, restart, exist, or fix. The action is specified on the command line or is read from a default database, which describes the default action to take for each process. The database format and the meaning of each action are described below.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-min n</b></dt> 
<dd>minimum number of processes that should be running, defaults to 1</dd> 
<dt><b>-max n</b></dt> 
<dd>maximum number of processes that should be running, defaults to 1</dd> 
<dt><b>-check</b></dt> 
<dd>check process against database /local/etc/fixproc.conf.</dd> 
<dt><b>-kill</b></dt> 
<dd>kill process, wait 5 seconds, kill -9 if still exist</dd> 
<dt><b>-restart</b></dt> 
<dd>kill process, wait 5 seconds, kill -9 if still exist, then start again</dd> 
<dt><b>-exist</b></dt> 
<dd>checks if proc exists in ps &amp;&amp; (min &lt;= num. of processes &lt;= max)</dd> 
<dt><b>-fix</b></dt> 
<dd>check process against database /local/etc/fixproc.conf. Perform defined action, if check fails.</dd>
</dl>
