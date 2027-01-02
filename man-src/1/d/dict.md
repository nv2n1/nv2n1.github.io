---
title: "dict(1)"
name: "dict"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dict/"
description: "dict – DICT Protocol Client"
---

<p>dict – DICT Protocol Client</p> <h2>SYNOPSIS</h2>
<pre><code>dict word
dict [options] [word]
dict [options] dict://host:port/d:word:database
dict [options] dict://host:port/m:word:database:strategy</code></pre><h2>DESCRIPTION</h2>
<p><b>dict</b> is a client for the Dictionary Server Protocol (DICT), a TCP transaction based query/response protocol that provides access to dictionary definitions from a set of natural language dictionary databases. Exit status is 0 if operation succeeded, or non-zero otherwise. <br/> See <b>EXIT STATUS</b> section.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b><i> server or </i><b>--host</b><i> server</i></dt> 
<dd>Specifies the hostname for the DICT server. Server/port combinations can be specified in the configuration file. If no servers are specified in the configuration file or on the command line, <b>dict</b> will fail. If IP lookup for a server expands to a list of IP addresses (as dict.org does currently), then each IP will be tried in the order listed.</dd> 
<dt><b>-p</b><i> service or </i><b>--port</b><i> service</i></dt> 
<dd>Specifies the port (e.g., 2628) or service (e.g., dict) for connections. The default is 2628, as specified in the DICT Protocol RFC. Server/port combinations can be specified in the configuration file.</dd> 
<dt><b>-d</b><i> dbname or </i><b>--database</b><i> dbname</i></dt> 
<dd>Specifies a specific database to search. The default is to search all databases (a &quot;*&quot; from the DICT protocol). Note that a &quot;!&quot; in the DICT protocol means to search all of the databases until a match is found, and then stop searching.</dd> 
<dt><b>-m</b> or <b>--match</b></dt> 
<dd>Instead of printing a definition, perform a match using the specified strategy.</dd> 
<dt><b>-s</b><i> strategy or </i><b>--strategy</b><i> strategy</i></dt> 
<dd>Specify a matching strategy. By default, the server default match strategy is used. This is usually &quot;exact&quot; for definitions, and some form of spelling-correction strategy for matches (&quot;.&quot; from the DICT protocol). The available strategies are dependent on the server implementation. For a list of available strategies, see the -S or --strats option.</dd> 
<dt><b>-C</b> or <b>--nocorrect</b></dt> 
<dd>Usually, if a definition is requested and the word cannot be found, spelling correction is requested from the server, and a list of possible words are provided. This option disables the generation of this list.</dd> 
<dt><b>-c</b><i> file or </i><b>--config</b><i> file</i></dt> 
<dd>Specify the configuration file. The default is to try <i>~/.dictrc</i> and <i>/etc/dictd/dict.conf</i>, using the first file that exists. If a specific configuration file is specified, then the defaults will not be tried.</dd> 
<dt><b>-D</b> or <b>--dbs</b></dt> 
<dd>Query the server and display a list of available databases.</dd> 
<dt><b>-S</b> or <b>--strats</b></dt> 
<dd>Query the server and display a list of available search strategies.</dd> 
<dt><b>-H</b> or <b>--serverhelp</b></dt> 
<dd>Query the server and display the help information that it provides.</dd> 
<dt><b>-i</b><i> dbname or </i><b>--info</b><i> dbname</i></dt> 
<dd>Request information on the specified database (usually the server will provide origination, descriptive, or other information about the database or its contents).</dd> 
<dt><b>-I</b> or <b>--serverinfo</b></dt> 
<dd>Query the server and display information about the server.</dd> 
<dt><b>-M</b> or <b>--mime</b></dt> 
<dd>Send <i>OPTION MIME</i> command to the server.</dd>
</dl>
<p><b>NOTE:</b> Server's capabilities are not checked.</p>

<dl> 
<dt><b>-f</b> or <b>--formatted</b></dt> 
<dd>Enables formatted output, i.e. output convenient for postprocessing by standard UNIX utilities. No, it is not XML ;-) Also error and warning messages like <br/> &quot; No matches...&quot;, &quot; Invalid strategy...&quot; etc. are sent to stderr, not to stdout.</dd>
</dl>
<p><b>Format:</b>
<br/> -I, -i, -H and similar:
<br/> host&lt;TAB&gt;port
<br/> &lt;SPC&gt;&lt;SPC&gt;line1
<br/> &lt;SPC&gt;&lt;SPC&gt;line2
<br/> ...
<br/> -S:
<br/> host&lt;TAB&gt;port&lt;TAB&gt;strategy1&lt;TAB&gt;short description1
<br/> host&lt;TAB&gt;port&lt;TAB&gt;strategy2&lt;TAB&gt;short description2
<br/> ...
<br/> -D:
<br/> host&lt;TAB&gt;port&lt;TAB&gt;database1&lt;TAB&gt;database description1
<br/> host&lt;TAB&gt;port&lt;TAB&gt;database2&lt;TAB&gt;database description2
<br/> ...
<br/> -m:
<br/> host&lt;TAB&gt;port&lt;TAB&gt;database1&lt;TAB&gt;match1
<br/> host&lt;TAB&gt;port&lt;TAB&gt;database2&lt;TAB&gt;match2
<br/> ...</p> <dl> 
<dt><b>-a</b> or <b>--noauth</b></dt> 
<dd>Disable authentication (i.e., don't send an AUTH command).</dd> 
<dt><b>-u</b><i> user or </i><b>--user</b><i> user</i></dt> 
<dd>Specifies the username for authentication.</dd> 
<dt><b>-k</b><i> key or </i><b>--key</b><i> key</i></dt> 
<dd>Specifies the shared secret for authentication.</dd> 
<dt><b>-V</b> or <b>--version</b></dt> 
<dd>Display version information.</dd> 
<dt><b>-L</b> or <b>--license</b></dt> 
<dd>Display copyright and license information.</dd> 
<dt><b>-4</b></dt> 
<dd>Forces dict to use IPv4 addresses only.</dd> 
<dt><b>-6</b></dt> 
<dd>Forces dict to use IPv6 addresses only.</dd> 
<dt><b>--help</b></dt> 
<dd>Display help information.</dd> 
<dt><b>-v</b> or <b>--verbose</b></dt> 
<dd>Be verbose.</dd> 
<dt><b>-r</b> or <b>--raw</b></dt> 
<dd>Be very verbose: show the raw client/server interaction.</dd> 
<dt><b>--pipesize</b></dt> 
<dd>Specify the buffer size for pipelineing commands. The default is 256, which should be sufficient for general tasks and be below the MTU for most transport media. Larger values may provide faster or slower throughput, depending on MTU. If the buffer is too small, requests will be serialized. Values less than 0 and greater than one million are silently changed to something more reasonable.</dd> 
<dt><b>--client</b><i> text</i></dt> 
<dd>Specifies additional text to be sent using the CLIENT command.</dd> 
<dt><b>--debug</b><i> flag</i></dt> 
<dd>Set a debugging flag. Valid flags are:</dd>
</dl> <dl> 
<dt><b>verbose</b></dt> 
<dd>The same as <b>-v</b> or <b>--verbose</b>.</dd> 
<dt><b>raw</b></dt> 
<dd>The same as <b>-r</b> or <b>--raw</b>.</dd> 
<dt><b>scan</b></dt> 
<dd>Debug the scanner for the configuration file.</dd> 
<dt><b>parse</b></dt> 
<dd>Debug the parser for the configuration file.</dd> 
<dt><b>pipe</b></dt> 
<dd>Debug TCP pipelining support (see the DICT RFC and RFC1854).</dd> 
<dt><b>serial</b></dt> 
<dd>Disable pipelining support.</dd> 
<dt><b>time</b></dt> 
<dd>Perform transaction timing.</dd>
</dl> <h2>CONFIGURATION</h2>
<p>The configuration file currently has a very simple format. Lines are used to specify servers, for example:</p>
<p>server dict.org</p><p>or, with options:</p><p>server dict.org { port 8080 }
<br/>
server dict.org { user username secret }
<br/>
server dict.org { port dict user username secret }</p><p>the <b>port</b> and <b>user</b> options may be specified in any order. The <b>port</b> option is used to specify an optional port (e.g., 2628) or service (e.g., dict) for the TCP/IP connection. The <b>user</b> option is used to specify a username and shared secret to be used for authentication to this particular server.</p><p>Servers are tried in the order listed until a connection is made.</p> <h2>EXIT STATUS</h2><p> 0 Successful completion</p>
<p> <br/> 20 No matches found <br/> 21 Approximate matches found <br/> 22 No databases available <br/> 23 No strategies available</p>
<p> <br/> 30 Unexpected response code from server <br/> 31 Server is temporarily unavailable <br/> 32 Server is shutting down <br/> 33 Syntax error, command not recognized <br/> 34 Syntax error, illegal parameters <br/> 35 Command not implemented <br/> 36 Command parameter not implemented <br/> 37 Access denied <br/> 38 Authentication failed <br/> 39 Invalid database <br/> 40 Invalid strategy <br/> 41 Connection to server failed</p>
 <h2>CREDITS</h2>
<p><b>dict</b> was written by Rik Faith (faith@cs.unc.edu) and is distributed under the terms of the GNU General Public License. If you need to distribute under other terms, write to the author.</p>
<p>The main libraries used by this programs (zlib, regex, libmaa) are distributed under different terms, so you may be able to use the libraries for applications which are incompatible with the GPL -- please see the copyright notices and license information that come with the libraries for more information, and consult with your attorney to resolve these issues.</p> <h2>BUGS</h2>
<p>If a <b>dict:</b> URL is given on the command line, only the first one is used. The rest are ignored.</p>
<p>If a <b>dict:</b> URL contains a specifier for the nth definition or match of a word, it will be ignored and all the definitions or matches will be provided. This violates the RFC, and will be corrected in a future release.</p>
<p>If a <b>dict:</b> URL contains a shared secret, it will not be parsed correctly.</p>
<p>When <i>OPTION MIME</i> command is sent to the server <i>(-M option)</i> , server's capabilities are not checked.</p> <h2>FILES</h2>
<dl> 
<dt><i>~/.dictrc</i></dt> 
<dd>User's <b>dict</b> configuration file</dd> 
<dt><i>/etc/dictd/dict.conf</i></dt> 
<dd>System <b>dict</b> configuration file</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>dictd</b>(8), <b>dictzip</b>(1), <b>http://www.dict.org,</b> <b>RFC 2229</b></p>
