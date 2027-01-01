---
title: "cyrus-installsieve(1)"
name: "cyrus-installsieve"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cyrus-installsieve/"
description: "installsieve – Cyrus IMAP documentation"
---

<p>installsieve – Cyrus IMAP documentation</p>
<p>User utility for managing sieve scripts</p> <h2>SYNOPSIS</h2>
<pre><code>installsieve [ -v name ] [ -l ] [ -p port ] [ -i file ]
    [ -a name ] [ -d name ] [ -m mechanism ] [ -g name ]
    [ -u user ]</code></pre><h2>DESCRIPTION</h2>
<p><b>installsieve</b> is a utility that allows users to manage their sieve scripts kept on the server.</p>
<p><b>NOTE:</b></p> <p>This program is deprecated. Please use sieveshell</p><h2>OPTIONS</h2> <dl> 
<dt><b>-v name</b></dt> 
<dd>View script with the given name. The script if retrieved successfully is output to standard output.</dd>
</dl><dl> 
<dt><b>-l</b></dt> 
<dd>List all of the scripts currently on the server. If one of the scripts is active an arrow is printed indicating that it is the active script.</dd>
</dl><dl> 
<dt><b>-p port</b></dt> 
<dd>Port to connect to. If left off this defaults to <b>sieve</b> as defined in <b>/etc/services</b>.</dd>
</dl><dl> 
<dt><b>-i file</b></dt> 
<dd>Install a file onto the server. If a script with the same name already exists on the server it is overwritten. Upon successfully putting the script on the server the script is set active.</dd>
</dl><dl> 
<dt><b>-a name</b></dt> 
<dd>Set <i>name</i> as the active script. The list of available names can be obtained from the <b>-l</b> option.</dd>
</dl><dl> 
<dt><b>-d name</b></dt> 
<dd>Delete the sieve script on the server with <i>name</i>.</dd>
</dl><dl> 
<dt><b>-m mechanism</b></dt> 
<dd>Force <b>installsieve</b> to use <i>mechanism</i> for authentication. If not specified the strongest authentication mechanism supported by the server is chosen. Specify <i>login</i> to use the LOGIN command instead of AUTHENTICATE.</dd>
</dl><dl> 
<dt><b>-g name</b></dt> 
<dd>Get the sieve script with <i>name</i> and save it to disk with a &quot;.script&quot; extension. If a file with that name already exists it is overwritten.</dd>
</dl><dl> 
<dt><b>-u userid</b></dt> 
<dd>Userid/Authname to use for authentication; by default, the current user.</dd>
</dl><h2>HISTORY</h2>
<p><b>NOTE:</b></p> <p>This program is deprecated. Please use sieveshell</p><h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-sieveshell/">sieveshell</a>(1)</i></p> <h2>AUTHOR</h2>
<p>The Cyrus Team, Nic Bernstein (Onlight)</p> <h2>COPYRIGHT</h2>
<p>1993–2026, The Cyrus Team</p>
