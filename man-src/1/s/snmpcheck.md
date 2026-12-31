---

title: "snmpcheck(1)"
name: "snmpcheck"
section: "1"
letter: "s"
url: "/docs/linux/man/1-snmpcheck/"
description: "snmpcheck – check hosts SNMP access"
---

<p>snmpcheck – check hosts SNMP access</p> <h2>SYNOPSIS</h2>
<pre><code>snmpcheck [options] [[-a] HOSTS]...</code></pre><h2>DESCRIPTION</h2>
<p><b>snmpcheck</b> is a program that checks the SNMP status of the specified hosts</p> <h2>OPTIONS</h2> <h3>Common Options</h3>
<dl> 
<dt><b>-h</b></dt> 
<dd>Display this message.</dd> 
<dt><b>-a</b></dt> 
<dd>check error log file AND hosts specified on command line.</dd> 
<dt><b>-p</b></dt> 
<dd>Don't try and ping-echo the host first</dd> 
<dt><b>-f</b></dt> 
<dd>Only check for things I can fix</dd> 
<dt><i>HOSTS</i></dt> 
<dd>check these hosts for problems.</dd>
</dl> <h3>X Options:</h3>
<dl> 
<dt><b>-x</b></dt> 
<dd>forces ascii base if $DISPLAY set (instead of tk).</dd> 
<dt><b>-H</b></dt> 
<dd>start in hidden mode. (hides user interface)</dd> 
<dt><b>-V</b><i> NUM</i></dt> 
<dd>sets the initial verbosity level of the command log (def: 1)</dd> 
<dt><b>-L</b></dt> 
<dd>Show the log window at startup</dd> 
<dt><b>-d</b></dt> 
<dd>Don't start by checking anything. Just bring up the interface.</dd>
</dl> <h3>Ascii Options:</h3>
<dl> 
<dt><b>-n</b></dt> 
<dd>Don't ever try and fix the problems found. Just list.</dd> 
<dt><b>-y</b></dt> 
<dd>Always fix problems found.</dd>
</dl>
