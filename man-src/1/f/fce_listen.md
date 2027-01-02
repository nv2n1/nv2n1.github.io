---
title: "fce_listen(1)"
name: "fce_listen"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fce_listen/"
description: "fce_listen – Netatalk Filesystem Change Events listener application"
---

<p>fce_listen – Netatalk Filesystem Change Events listener application</p> <h2>Synopsis</h2>
<pre><code>fce_listen [-h host] [-p port]</code></pre><h2>Description</h2>
<p><b>fce_listen</b> is a simple listener for Netatalk’s Filesystem Change Event (FCE) protocol. It will print out any UDP datagrams received from the AFP server to stdout.</p> <p><b>Note:</b> This utility requires netatalk to be built with FCE support enabled (the -Dwith-fce=true meson build option, which is enabled by default).</p> <h2>Options</h2>
<p><b>-h</b> <i>host</i> : Server hostname or IP address</p>
<p><b>-p</b> <i>port</i> : Server port number</p> <h2>Examples</h2>
<p>Configure netatalk to emit FCE packets to a listener on localhost port 58585, in afp.conf:</p>
<dl> 
 
<dd> <pre>[Global]
fce listener = localhost:58585
fce version = 2
fce events = fmod,fdel,ddel,fcre,dcre,fmov,dmov,login,logout
</pre> </dd>
</dl>
<p>Listen to FCE events on localhost port 58585</p>
<dl> 
 
<dd> <pre>$ fce_listen -h localhost -p 58585
Listening for Netatalk FCE datagrams on localhost:58585...
FCE Start
ID: 1, Event: FCE_LOGIN, pid: 429918, user: nobody, Path: 
ID: 2, Event: FCE_LOGOUT, pid: 429918, user: nobody, Path: 
FCE Start
ID: 1, Event: FCE_LOGIN, pid: 429924, user: myuser, Path: 
ID: 2, Event: FCE_FILE_DELETE, pid: 429924, user: myuser, Path: /srv/afpme/Read Me First copy
ID: 3, Event: FCE_DIR_CREATE, pid: 429924, user: myuser, Path: /srv/afpme/untitled folder
ID: 4, Event: FCE_DIR_MOVE, pid: 429924, user: myuser, source: /srv/afpme/untitled folder, Path: /srv/afpme/My Folder
ID: 5, Event: FCE_FILE_MOVE, pid: 429924, user: myuser, source: /srv/afpme/LICENSE, Path: /srv/afpme/My Folder/LICENSE
</pre> </dd>
</dl> <h2>See Also</h2>
<p><b><a href="/docs/linux/man/8-afpd/">afpd</a></b>(8)</p>
