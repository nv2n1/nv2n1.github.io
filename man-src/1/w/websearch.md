---
title: "WebSearch(1)"
name: "websearch"
section: "1"
letter: "w"
url: "/docs/linux/man/1-websearch/"
description: "WebSearch – a web-searching application demonstrating WWW::Search"
---

<p>WebSearch – a web-searching application demonstrating WWW::Search</p> <h2>SYNOPSIS</h2>
<pre><code>WebSearch [-m MaxCount] [-e SearchEngine] [-o option] [-o option...] [-ardvV] query</code></pre><h2>DESCRIPTION</h2>
<p>This program is provides a command-line interface to web search engines, listing all URLs found for a given query. This program also provides a simple demonstration of the WWW::Search Perl library for web searches.</p>
<p>The program supports a number of search engines; use WebSearch --list to see which backends are installed.</p>
<p>A more sophisticated client is AutoSearch which maintains a change list of found objects.</p>
<p>For examples and hints about searches, see AutoSearch.</p> <h2>OPTIONS</h2>
<p>WebSearch uses Getopt::Long, so you can use double-minus with long option names, or single-minus with one-letter abbreviations.</p>
<dl> 
<dt>--engine e_name, -e e_name</dt> 
<dd>The string e_name is the name of (the module for) the desired search engine. Capitalization matters. See `perldoc WWW::Search` to find out what the default is (probably Null). <p>Use --list to get a list of installed backends.</p> </dd> 
<dt>--gui, -g</dt> 
<dd>Perform the search to mimic the default browser-based search. Not implemented for all backends, see the documentation for each backend.</dd> 
<dt>--list</dt> 
<dd>Prints to STDERR a \n-separated list of installed backends.</dd> 
<dt>--max max_count, -m max_count</dt> 
<dd>Specify the maximum number of hits to retrieve.</dd> 
<dt>--option o_string, -o o_string</dt> 
<dd>Specify a search-engine option in the form 'key=value' (or just 'key'). Can be repeated for as many options are needed. Keys can be repeated.</dd> 
<dt>--count, -c</dt> 
<dd>As the first line of output, print the approximate hit count. As the last line of output, print the actual hit count.</dd> 
<dt>--terse, -t</dt> 
<dd>Do not print any URLs. Only useful if you also specify --count. If you specify --terse but not --count, there will be no output no matter how many hits are found!</dd> 
<dt>--all, -a</dt> 
<dd>For each hit result, print all the URLs that the search engine indicated were equivalent to it. (Some URLs may refer to the same object.) Can be combined with --verbose; can not be combined with --raw.</dd> 
<dt>--raw, -r</dt> 
<dd>For each hit result, print the raw HTML. Not implemented for all backends.</dd> 
<dt>--verbose, -v</dt> 
<dd>Verbose mode. Enumerate the returned URLs and show the description, score, date, etc. for each.</dd> 
<dt>--VERSION, -V</dt> 
<dd>Print version information and exit immediately.</dd> 
<dt>--debug &lt;i&gt;, -d &lt;i&gt;</dt> 
<dd>Display back-end debugging information (with debug level &lt;i&gt;)</dd> 
<dt>--host &lt;hostname.sub.domain&gt;</dt> 
<dd>Set the _host option for the WWW::Search object (backend-dependent).</dd> 
<dt>--port &lt;i&gt;</dt> 
<dd>Set the _port option for the WWW::Search object (backend-dependent).</dd> 
<dt>--username &lt;bbunny&gt;</dt> 
<dd>Set the username with which to login to the backend.</dd> 
<dt>--password &lt;c4rr0t5&gt;</dt> 
<dd>Set the password with which to login to the backend.</dd> 
<dt>--lwpdebug, -l</dt> 
<dd>Display low-level libwww-perl debugging information</dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<p>The environment variable <i>http_proxy</i> (or <i>HTTP_PROXY</i>) specifies a proxy, if any.</p> <h2>SEE ALSO</h2>
<p>For the library, see WWW::Search.</p>
<p>For a more sophisticated client, see AutoSearch.</p> <h2>AUTHOR</h2>
<p>&quot;WebSearch&quot; was written by John Heidemann, &lt;johnh@isi.edu&gt;. &quot;WebSearch&quot; is maintained by Martin Thurn, &lt;mthurn@cpan.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1996-1997 University of Southern California. All rights reserved.</p>
<p>Redistribution and use in source and binary forms are permitted provided that the above copyright notice and this paragraph are duplicated in all such forms and that any documentation, advertising materials, and other materials related to such distribution and use acknowledge that the software was developed by the University of Southern California, Information Sciences Institute. The name of the University may not be used to endorse or promote products derived from this software without specific prior written permission.</p>
<p>THIS SOFTWARE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
