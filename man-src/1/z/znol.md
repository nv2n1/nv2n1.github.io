---
title: "znol(1)"
name: "znol"
section: "1"
letter: "z"
url: "/docs/linux/man/1-znol/"
description: "znol – notify via Zephyr upon login or logout of interesting people"
---

<p>znol – notify via Zephyr upon login or logout of interesting people</p> <h2>SYNOPSIS</h2>
<pre><code>znol [ on|off ] [ -f file ] [ -u username ] [ -l ] [ -q ]</code></pre><h2>DESCRIPTION</h2>
<p><i>Znol</i> provides a way for you to be notified when &quot;interesting&quot; people log in or out. It uses the <i>Zephyr(1)</i> Notification Service, which causes a message to appear on your screen for every person specified in a namelist (which defaults to $HOME/.anyone). The namelist should have one login name per line. Any line starting with `#' is considered a comment and ignored. Anyone in the namelist who is logged in when <i>znol</i> is executed is printed to stdout. The control arguments are as follows:</p>
<dl> 
<dt><b>on|off</b></dt> 
<dd>Turns notification on or off.</dd> 
<dt><b>-f</b></dt> 
<dd>The namelist file is taken to be <i>file.</i> If <i>file</i> is &quot;-&quot;, then the standard input is used instead of a file. If <i>file</i> does not exist, an error message is printed, and <i>znol</i> exits. This option may not be used in conjunction with the <b>-u</b> option.</dd> 
<dt><b>-l</b></dt> 
<dd>Causes <i>znol</i> to just list the people in the namelist who are currently logged in, without subscribing to the login messages. This option may not be used in conjunction with the <b>-q</b> option.</dd> 
<dt><b>-q</b></dt> 
<dd>Disables printing who is currently logged in when subscribing. This option may not be used in conjunction with the <b>-l</b> option.</dd> 
<dt><b>-u</b></dt> 
<dd>Instead of reading a file to specify the &quot;interesting&quot; users, the next argument is used as the only &quot;interesting&quot; user. This option may not be used in conjunction with the <b>-f</b> option.</dd>
</dl> <h2>EXAMPLES</h2>
<pre>znol
</pre>
<p>reads the standard namelist file, prints the locations of any users named therein which can be found on the system, and enters subscriptions for notices about those users.</p>
<pre>znol -l -u foo
</pre>
<p>prints the location (if visible) of the user 'foo'.</p> <h2>FILES</h2>
<p>$HOME/.anyone</p> <h2>SEE ALSO</h2>
<p>anyone(SIPB), nol(SIPB), zctl(1), zephyr(1), zwgc(1), zhm(8), zephyrd(8) <br/> Project Athena Technical Plan Section E.4.1, `Zephyr Notification Service'</p> <h2>AUTHOR</h2>
<p>Robert S. French (MIT-Project Athena)</p>
 <h2>RESTRICTIONS</h2>
<p>Copyright (c) 1987,1988 by the Massachusetts Institute of Technology. All Rights Reserved. <br/> <i>zephyr(1)</i> specifies the terms and conditions for redistribution.</p>
