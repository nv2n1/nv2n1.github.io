---
title: "crashmaint(1)"
name: "crashmaint"
section: "1"
letter: "c"
url: "/docs/linux/man/1-crashmaint/"
description: "crashmaint – Do maintenence on CrashMail message bases"
---

<p>crashmaint – Do maintenence on CrashMail message bases</p> <h2>SYNOPSIS</h2>
<pre><code>crashmaint [MAINT] [PACK] [VERBOSE] [SETTINGS filename] [PATTERN pattern]</code></pre><h2>DESCRIPTION</h2>
<p>Deletes old messages according to <b>KEEPNUM</b> and <b>KEEPDAYS</b> in <i>crashmail.prefs</i>. The program can do two different operations on a messagebase, <i>MAINT</i> and <i>PACK</i>. The meaning of these two modes are different for different messagebase formats.</p>
<dl> 
<dt><b>*.msg</b></dt> 
<dd><i>MAINT</i> deletes messages and <i>PACK</i> renumbers the area.</dd> 
<dt><b>JAM</b></dt> 
<dd><i>MAINT</i> sets the Deleted flag for the messages. <i>PACK</i> removes all messages with the Deleted flag from the messagebase.</dd>
</dl>
<p>Both <i>MAINT</i> and <i>PACK</i> can be specified at the same time.</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>SETTINGS filename</i></dt> 
<dd>Specifies that another config file than the default should be used. You can use the environment variable CMCONFIGFILE to set the default configuration file.</dd> 
<dt><i>PATTERN pattern</i></dt> 
<dd>Lets you perform the operations on only some of your areas.</dd> 
<dt><i>VERBOSE</i></dt> 
<dd>Gives you a lot of information which you don't really need.</dd>
</dl> <h2>EXAMPLES</h2>
<p>crashmaint MAINT PACK PATTERN R20_AMIGA*</p> <h2>SEE ALSO</h2>
<p><b>crashmail</b>(1)</p> <h2>AUTHOR</h2>
<p>CrashMail is written by Johan Billing &lt;billing@df.lth.se&gt;</p>
<p>This manual page was written by Peter Karlsson &lt;peter@softwolves.pp.se&gt;</p>
