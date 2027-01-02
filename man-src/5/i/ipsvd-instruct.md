---
title: "ipsvd-instruct(5)"
name: "ipsvd-instruct"
section: "5"
letter: "i"
url: "/docs/linux/man/5-ipsvd-instruct/"
description: "ipsvd-instruct – format of the ipsvd(8) instructions directory"
---

<p>ipsvd-instruct – format of the ipsvd(8) instructions directory</p> <h2>DESCRIPTION</h2>
<p>The internet protocol service daemons, <b>ipsvd</b>(7), can be told to read and follow instructions from a directory on incoming connections to the socket they listen on.</p>
<p>For mostly static instructions or for performance reasons, it is possible to compile the instructions from a directory into a constant database (cdb) with <b>ipsvd-cdb</b>(8) for faster lookup, and to tell <b>ipsvd</b>(7) to read the instructions from there.</p> <h2>MATCHING</h2>
<p>On each incoming connection, the <b>ipsvd</b>(7) matches the client's IP address against files in the instructions directory. For example, the IP address <i>a.b.c.d</i> which reverse resolves to <i>moa.bit.smarden.org</i> is matched against the following files in the instructions directory, in this order, first match wins:</p>
<dl> 
<dt>1.</dt> 
<dd><i>a.b.c.d</i></dd> 
<dt>2.</dt> 
<dd><i>a.b.c</i></dd> 
<dt>3.</dt> 
<dd><i>a.b</i></dd> 
<dt>4.</dt> 
<dd><i>a</i></dd>
</dl>
<p>If the client's hostname has been successfully looked up in DNS:</p>
<dl> 
<dt>5.</dt> 
<dd><i>moa.bit.smarden.org</i></dd> 
<dt>6.</dt> 
<dd><i>bit.smarden.org</i></dd> 
<dt>7.</dt> 
<dd><i>smarden.org</i></dd> 
<dt>8.</dt> 
<dd><i>org</i></dd>
</dl>
<p>And finally the catchall file ``0'' (zero):</p>
<dl> 
<dt>9.</dt> 
<dd><i>0</i></dd>
</dl>
<p>After successfully matching a client's IP address or hostname against the instructions directory, <b>ipsvd</b>(7) examines the file that matched the IP address or hostname, and acts accordingly:</p>
<dl> 
<dt>1.</dt> 
<dd>If neither the user's read permission, nor the user's execute permission is set for the file, the connection is closed immediately.</dd> 
<dt>2.</dt> 
<dd>If the file has the user's execute permission set, <b>ipsvd</b>(7) reads the contents of the file and runs <i>/bin/sh -c '&lt;contents&gt;'</i> instead of the default program <i>prog</i> given at the command line for this connection.</dd> 
<dt>3.</dt> 
<dd>If the file has the user's read permission set, <b>ipsvd</b>(7) reads the contents of the file and interprets each line as an instruction for this connection (see below).</dd>
</dl>
<p>If the client's IP address or hostname doesn't match any file in the instructions directory, the default action is taken (the program <i>prog</i> is run to handle the connection).</p> <h2>INSTRUCTIONS</h2>
<p>If <b>ipsvd</b>(7) is given instructions for an incoming connection, it reads the corresponding file and interprets each line as follows. The file may be empty, meaning that there is no special instruction.</p>
<p>Empty lines and lines starting with ``#'' are ignored.</p>
<dl> 
<dt><b>+</b><i>VAR=VALUE</i></dt> 
<dd>environment. If the line starts with a plus (``+''), and the string following the plus contains a ``='', <b>ipsvd</b>(7) puts the string following the plus into the environment before starting <i>prog</i> to handle the connection. If the string following the plus doesn't contain a ``='', <b>ipsvd</b>(7) makes sure that the environment variable with the name string is not set.</dd> 
<dt><b>C</b><i>num[:<i>msg</i>]</i></dt> 
<dd>concurrency. If the line starts with a ``C'', and is followed by a number, the per host concurrency limit for the IP address that initiated the connection is set to this number. If <i>num</i> is zero, per host concurrency limit is disabled. If <i>num</i> is followed by ``:<i>msg'',</i> the message <i>msg</i> is written to this client if possible, if the per host concurrency limit is reached. <p><i>msg</i> may contain backslash-escaped characters as follows: ``\\'' is converted to a single backslash, ``\n'' is converted to a new line character, and ``\r'' is converted to a carriage return.</p> <p>On multiple concurrency instructions the last processed concurrency instruction is considered. Not all <b>ipsvd</b>(7)'s support per host concurrency.</p> </dd> 
<dt><b>=</b><i>hostname[:<i>forward</i>]</i></dt> 
<dd>check hostname. If the line starts with a ``='', and is followed by a hostname, <b>ipsvd</b>(7) looks up the IP addresses for <i>hostname</i> in DNS and checks if the client's IP address matches one of these IP addresses. If so, <i>ipsvd</i>(7) stops processing the instructions here and runs <i>prog</i>. If <i>hostname</i> is followed a colon and <i>forward</i>, <b>ipsvd</b>(7) now examines the file <i>forward</i> and acts accordingly, instead of running <i>prog</i>. All check hostname instructions in <i>forward</i> are ignored. If <i>forward</i> does not exist, the connection is closed. <p><i>hostname</i> may be ``0'' (zero), matching any IP address.</p> <p>Note: Using check hostname instructions can cause significant delay while responding to connection attempts, caused by DNS lookups.</p> </dd>
</dl>
<p>If <b>ipsvd</b>(7) cannot interpret a line, it prints a warning, discards the line, and continues with the next instruction if any.</p>
<p>After processing all instructions, <b>ipsvd</b>(7) runs <i>prog</i>. If the file contains at least one check hostname instruction, and none was successful, it closes the connection instead of running <i>prog</i>.</p> <h2>EXAMPLE INSTRUCTIONS</h2>
<dl> 
<dt>+MEMORY=20000</dt> 
<dd>This instruction causes the environment variable ``MEMORY'' with the value ``20000'' to be available to the program <i>prog</i> that handles the connection.</dd> 
<dt>+DEBUG=</dt> 
<dd>This instruction adds the variable ``DEBUG'' with an empty value to the environment.</dd> 
<dt>+LOGNAME</dt> 
<dd>This instructions makes sure that the environment variable ``LOGNAME'' is unset when running <i>prog</i>.</dd> 
<dt>C16</dt> 
<dd>Set the per host concurrency to 16. A connection will be closed silently if there are already 16 active connections from this client's IP address.</dd> 
<dt>=floyd.dyn.smarden.org:127.0.0.1</dt> 
<dd>Check IP address of the dynamic hostname <i>floyd.dyn.smarden.org</i>. If one of the IP addresses <i>floyd.dyn.smarden.org</i> currently resolves to matches the client's IP address, handle the connection through the file <i>127.0.0.1</i> in the instructions directory.</dd>
</dl> <h2>SEE ALSO</h2>
<p>ipsvd(7), ipsvd-cdb(8), tcpsvd(8), sslsvd(8), udpsvd(8), sslio(8)</p>
<p>http://smarden.org/ipsvd/</p> <h2>AUTHOR</h2>
<p>Gerrit Pape &lt;pape@smarden.org&gt;</p>
