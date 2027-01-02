---
title: "afparg(1)"
name: "afparg"
section: "1"
letter: "a"
url: "/docs/linux/man/1-afparg/"
description: "afparg – Send commands to an AFP server"
---

<p>afparg – Send commands to an AFP server</p> <h2>Synopsis</h2>
<p>afparg [-1234567Vv] [-h host] [-p port] [-s volume] [-u user] [-w password] [-f command]</p><p>afparg -l</p><h2>Description</h2>
<p><b>afparg</b> is a simple tool for sending commands to an AFP server with an authenticated user. Use it to inspect files on the server, or perform trivial file operations.</p>
<p>Run <i>afparg -l</i> to list available commands and their arguments.</p> <h2>Options</h2>
<p><b>-1</b> : Use AFP 2.1 protocol version</p>
<p><b>-2</b> : Use AFP 2.2 protocol version</p>
<p><b>-3</b> : Use AFP 3.0 protocol version</p>
<p><b>-4</b> : Use AFP 3.1 protocol version</p>
<p><b>-5</b> : Use AFP 3.2 protocol version</p>
<p><b>-6</b> : Use AFP 3.3 protocol version</p>
<p><b>-7</b> : Use AFP 3.4 protocol version (default)</p>
<p><b>-f</b> <i>command</i> <i>arguments</i> : Command to execute</p>
<p><b>-h</b> <i>host</i> : Server hostname or IP address (default: localhost)</p>
<p><b>-l</b> : List available commands then exit</p>
<p><b>-p</b> <i>port</i> : Server port number (default: 548)</p>
<p><b>-u</b> <i>user</i> : Username for authentication with AFP server (default: current uid)</p>
<p><b>-v</b> : Verbose output</p>
<p><b>-V</b> : Very verbose output</p>
<p><b>-w</b> <i>password</i> : Password for authentication with AFP server</p> <h2>Configuration</h2>
<p>The test runner AFP client only supports the ClearTxt UAM currently. Configure the UAM in netatalk’s afp.conf:</p>
<dl> 
 
<dd> <pre>[Global]
uam list = uams_clrtxt.so
</pre> </dd>
</dl> <h2>Examples</h2>
<p>List available commands and their arguments</p>
<dl> 
 
<dd> <pre>$ afparg -l
FPResolveID CNID
FPEnumerate dir
FPCopyFile source dest
FPLockrw d | r file
FPLockw d | r file
</pre> </dd>
</dl>
<p>Resolve a CNID to file name</p>
<dl> 
 
<dd> <pre>$ afparg -h 10.0.0.8 -u myuser -w mypass -s &quot;test volume&quot; -f FPResolveID 18
======================
FPResolveID with args:
Trying to resolve id 18
Resolved ID 18 to: 'AFP_Reference.pdf'
</pre> </dd>
</dl>
<p>List files inside of a directory on the shared volume</p>
<dl> 
 
<dd> <pre>$ afparg -h 10.0.0.8 -u myuser -w mypass -s &quot;test volume&quot; -f FPEnumerate &quot;my dir&quot;
file1
file2
</pre> </dd>
</dl>
<p>Make a copy of a file on the shared volume</p>
<dl> 
 
<dd> <pre>$ afparg -h 10.0.0.8 -u myuser -w mypass -s &quot;test volume&quot; -f FPCopyFile AFP_Reference.pdf AFP_Reference2.pdf
======================
FPCopyFile with args:
source: &quot;AFP_Reference.pdf&quot; -&gt; dest: &quot;AFP_Reference2.pdf&quot;
</pre> </dd>
</dl>
<p>Open a file’s data fork with read/write lock</p>
<dl> 
 
<dd> <pre>$ afparg -h 10.0.0.8 -u myuser -w mypass -s &quot;test volume&quot; -f FPLockrw d AFP_Reference2.pdf
======================
FPOpen with read/write lock
source: &quot;AFP_Reference2.pdf&quot;
</pre> </dd>
</dl> <h2>See Also</h2>
<p><b>afp_logintest</b>(1), <b>afp_spectest</b>(1), <b><a href="/docs/linux/man/8-afpd/">afpd</a></b>(8)</p>
