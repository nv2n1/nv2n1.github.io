---

title: "conman(1)"
name: "conman"
section: "1"
letter: "c"
url: "/docs/linux/man/1-conman/"
description: "conman – ConMan client"
---

<p>conman – ConMan client</p>
 <h2>SYNOPSIS</h2>
<pre><code>conman [OPTION]... [CONSOLE]...</code></pre><h2>DESCRIPTION</h2>
<p><b>conman</b> is a program for connecting to remote consoles being managed by <b>conmand</b>. Console names can be separated by spaces and/or commas. Globbing is used by default to match console names against the configuration, but regular expression matching can be enabled with the '<b>-r</b>' option.</p>
<p><b>conman</b> supports three modes of console access: monitor (read-only), interactive (read-write), and broadcast (write-only). If neither the '<b>-m</b>' (monitor) nor '<b>-b</b>' (broadcast) options are specified, the console session is opened in interactive mode.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b></dt> 
<dd>Broadcast to multiple consoles (write-only). Data sent by the client will be copied to all specified consoles in parallel, but console output will not be sent back to the client. This option can be used in conjunction with '<b>-f</b>' or '<b>-j</b>'.</dd> 
<dt><b>-d <i>destination</i></b></dt> 
<dd>Specify the location of the <b>conmand</b> daemon, overriding the default [127.0.0.1:7890]. This location may contain a hostname or IP address, and be optionally followed by a colon and port number.</dd> 
<dt><b>-e <i>character</i></b></dt> 
<dd>Specify the client escape character, overriding the default [<b>&amp;</b>].</dd> 
<dt><b>-f</b></dt> 
<dd>Specify that write-access to the console should be &quot;forced&quot;, thereby stealing the console away from existing clients having write privileges. The original clients are informed by <b>conmand</b> of who perpetrated the theft as their connections are terminated.</dd> 
<dt><b>-F <i>file</i></b></dt> 
<dd>Read console names/patterns from file. Only one console name may be specified per line. Leading and trailing whitespace, blank lines, and comments (i.e., lines beginning with a '#') are ignored.</dd> 
<dt><b>-h</b></dt> 
<dd>Display a summary of the command-line options.</dd> 
<dt><b>-j</b></dt> 
<dd>Specify that write-access to the console should be &quot;joined&quot;, thereby sharing the console with existing clients having write privileges. The original clients are informed by <b>conmand</b> that a new client has been granted write privileges.</dd> 
<dt><b>-l <i>file</i></b></dt> 
<dd>Log console session output to file.</dd> 
<dt><b>-L</b></dt> 
<dd>Display license information.</dd> 
<dt><b>-m</b></dt> 
<dd>Monitor a console (read-only).</dd> 
<dt><b>-q</b></dt> 
<dd>Query <b>conmand</b> for consoles matching the specified names/patterns. Output from this query can be saved to file for use with the '<b>-F</b>' option.</dd> 
<dt><b>-Q</b></dt> 
<dd>Enable quiet-mode, suppressing informational messages. This mode can be toggled within a console session via the '<b>&amp;Q</b>' escape.</dd> 
<dt><b>-r</b></dt> 
<dd>Match console names via regular expressions instead of globbing.</dd> 
<dt><b>-v</b></dt> 
<dd>Enable verbose mode.</dd> 
<dt><b>-V</b></dt> 
<dd>Display version information.  </dd>
</dl> <h2>ESCAPE CHARACTERS</h2>
<p>The following escapes are supported and assume the default escape character [<b>&amp;</b>]:</p>
<dl> 
<dt><b>&amp;?</b></dt> 
<dd>Display a list of currently available escapes.</dd> 
<dt><b>&amp;.</b></dt> 
<dd>Terminate the connection.</dd> 
<dt><b>&amp;&amp;</b></dt> 
<dd>Send a single escape character.</dd> 
<dt><b>&amp;B</b></dt> 
<dd>Send a &quot;serial-break&quot; to the remote console.</dd> 
<dt><b>&amp;E</b></dt> 
<dd>Toggle echoing of client input.</dd> 
<dt><b>&amp;F</b></dt> 
<dd>Switch from read-only to read-write via a &quot;force&quot;.</dd> 
<dt><b>&amp;I</b></dt> 
<dd>Display information about the connection.</dd> 
<dt><b>&amp;J</b></dt> 
<dd>Switch from read-only to read-write via a &quot;join&quot;.</dd> 
<dt><b>&amp;L</b></dt> 
<dd>Replay up the the last 4KB of console output. This escape requires the console device to have logging enabled in the <b>conmand</b> configuration.</dd> 
<dt><b>&amp;M</b></dt> 
<dd>Switch from read-write to read-only.</dd> 
<dt><b>&amp;Q</b></dt> 
<dd>Toggle quiet-mode to display/suppress informational messages.</dd> 
<dt><b>&amp;R</b></dt> 
<dd>Reset the node associated with this console. This escape requires a &quot;resetcmd&quot; to be specified in the <b>conmand</b> configuration.</dd> 
<dt><b>&amp;Z</b></dt> 
<dd>Suspend the client.  </dd>
</dl> <h2>ENVIRONMENT</h2>
<p>The following environment variables override the default settings.</p>
<dl> 
<dt><small>CONMAN_HOST</small></dt> 
<dd>Specifies the hostname or IP address at which to contact <b>conmand</b>, but may be overridden by the '<b>-d</b>' command-line option. A port number separated by a colon may follow the hostname (i.e., <i>host:port</i>), although the CONMAN_PORT environment variable takes precedence. If not set, the default host [127.0.0.1] will be used.</dd> 
<dt><small>CONMAN_PORT</small></dt> 
<dd>Specifies the port on which to contact <b>conmand</b>, but may be overridden by the '<b>-d</b>' command-line option. If not set, the default port [7890] will be used.</dd> 
<dt><small>CONMAN_ESCAPE</small></dt> 
<dd>The first character of this variable specifies the escape character, but may be overridden by the '<b>-e</b>' command-line option. If not set, the default escape character [<b>&amp;</b>] will be used.  </dd>
</dl> <h2>SECURITY</h2>
<p>The client/server communications are not yet encrypted.</p>
 <h2>AUTHOR</h2>
<p>Chris Dunlap &lt;cdunlap@llnl.gov&gt;</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2007-2022 Lawrence Livermore National Security, LLC. <br/> Copyright (C) 2001-2007 The Regents of the University of California.</p>
 <h2>LICENSE</h2>
<p>ConMan is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-conman-conf/">conman.conf</a></b>(5), <b><a href="/docs/linux/man/8-conmand/">conmand</a></b>(8).</p>
<p><b>https://dun.github.io/conman/</b></p>
