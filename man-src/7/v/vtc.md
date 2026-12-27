---
title: "vtc(7)"
name: "vtc"
section: "7"
letter: "v"
url: "/docs/linux/man/7-vtc/"
description: "VTC – Varnish Test Case Syntax"
---

<p>VTC - Varnish Test Case Syntax</p> <h2>OVERVIEW</h2>
<p>This document describes the syntax used by Varnish Test Cases files (.vtc). A vtc file describe a scenario with different scripted HTTP-talking entities, and generally one or more Varnish instances to test.</p> <h2>PARSING</h2>
<p>A vtc file will be read word after word, with very little tokenization, meaning a syntax error won't be detected until the test actually reach the relevant action in the test.</p>
<p>A parsing error will most of the time result in an assert being triggered. If this happens, please refer yourself to the related source file and line number. However, this guide should help you avoid the most common mistakes.</p> <h3>Words and strings</h3>
<p>The parser splits words by detecting whitespace characters and a string is a word, or a series of words on the same line enclosed by double-quotes (&quot;...&quot;), or, for multi-line strings, enclosed in curly brackets ({...}).</p> <h3>Comments</h3>
<p>The leading whitespaces of lines are ignored. Empty lines (or ones consisting only of whitespaces) are ignored too, as are the lines starting with &quot;#&quot; that are comments.</p> <h3>Lines and commands</h3>
<p>Test files take at most one command per line, with the first word of the line being the command and the following ones being its arguments. To continue over to a new line without breaking the argument string, you can escape the newline character (\n) with a backslash (\).</p> <h2>MACROS</h2>
<p>When a string is processed, macro expansion is performed. Macros are in the form <b>${&lt;name&gt;[,&lt;args&gt;...]}</b>, they have a name followed by an optional comma- or space-separated list of arguments. Leading and trailing spaces are ignored.</p>
<p>The macros <b>${foo,bar,baz}</b> and <b>${ foo bar baz }</b> are equivalent. If an argument contains a space or a comma, arguments can be quoted. For example the macro <b>${foo,&quot;bar,baz&quot;}</b> gives one argument <b>bar,baz</b> to the macro called <b>foo</b>.</p>
<p>Unless documented otherwise, all macros are simple macros that don't take arguments.</p> <h3>Built-in macros</h3> <dl> 
<dt><b><b>${bad_backend}</b></b></dt> 
<dd>A socket address that will reliably never accept connections.</dd> 
<dt><b><b>${bad_ip}</b></b></dt> 
<dd>An unlikely IPv4 address.</dd> 
<dt><b><b>${date}</b></b></dt> 
<dd>The current date and time formatted for HTTP.</dd> 
<dt><b><b>${listen_addr}</b></b></dt> 
<dd>The default listen address various components use, by default a random port on localhost.</dd> 
<dt><b><b>${localhost}</b></b></dt> 
<dd>The first IP address that resolves to &quot;localhost&quot;.</dd> 
<dt><b><b>${pwd}</b></b></dt> 
<dd>The working directory from which <b>varnishtest</b> was executed.</dd> 
<dt><b><b>${string,&lt;action&gt;[,&lt;args&gt;...]}</b></b></dt> 
<dd>The <b>string</b> macro is the entry point for text generation, it takes a specialized action with each its own set of arguments.</dd> 
<dt><b><b>${string,repeat,&lt;uint&gt;,&lt;str&gt;}</b></b></dt> 
<dd>Repeat <b>uint</b> times the string <b>str</b>.</dd> 
<dt><b><b>${testdir}</b></b></dt> 
<dd>The directory containing the VTC script of the ongoing test case execution.</dd> 
<dt><b><b>${tmpdir}</b></b></dt> 
<dd>The dedicated working directory for the ongoing test case execution, which happens to also be the current working directory. Useful when an absolute path to the working directory is needed.</dd> 
<dt><b><b>${topbuild}</b></b></dt> 
<dd>Only present when the <b>-i</b> option is used, to work on Varnish itself instead of a regular installation.</dd>
</dl><h2>SYNTAX</h2> <h3>barrier</h3>
<p>NOTE: This command is available everywhere commands are given.</p>
<p>Barriers allows you to synchronize different threads to make sure events occur in the right order. It's even possible to use them in VCL.</p>
<p>First, it's necessary to declare the barrier:</p> 
<pre>barrier bNAME TYPE NUMBER [-cyclic]
</pre>
<p>With the arguments being:</p> <dl> 
<dt><b>bNAME</b></dt> 
<dd>this is the name of the barrier, used to identify it when you'll create sync points. It must start with 'b'.</dd> 
<dt><b>TYPE</b></dt> 
<dd>it can be &quot;cond&quot; (mutex) or &quot;sock&quot; (socket) and sets internal behavior. If you don't need VCL synchronization, use cond.</dd> 
<dt><b>NUMBER</b></dt> 
<dd>number of sync point needed to go through the barrier.</dd> 
<dt><b>-cyclic</b></dt> 
<dd>if present, the barrier will reset itself and be ready for another round once gotten through.</dd>
</dl><p>Then, to add a sync point:</p> 
<pre>barrier bNAME sync
</pre>
<p>This will block the parent thread until the number of sync points for bNAME reaches the NUMBER given in the barrier declaration.</p>
<p>If you wish to synchronize the VCL, you need to declare a &quot;sock&quot; barrier. This will emit a macro definition named &quot;bNAME_sock&quot; that you can use in VCL (after importing the vtc vmod):</p> 
<pre>vtc.barrier_sync(&quot;${bNAME_sock}&quot;);
</pre>
<p>This function returns 0 if everything went well and is the equivalent of <b>barrier bNAME sync</b> at the VTC top-level.</p> <h3>client/server</h3>
<p>Client and server threads are fake HTTP entities used to test your Varnish and VCL. They take any number of arguments, and the one that are not recognized, assuming they don't start with '-', are treated as specifications, laying out the actions to undertake:</p> 
<pre>client cNAME [...]
server sNAME [...]
</pre>
<p>Clients and server are identified by a string that's the first argument, clients' names start with 'c' and servers' names start with 's'.</p>
<p>As the client and server commands share a good deal of arguments and specification actions, they are grouped in this single section, specific items will be explicitly marked as such.</p> <h3>Arguments</h3> <dl> 
<dt><b>-start</b></dt> 
<dd>Start the thread in background, processing the last given specification.</dd> 
<dt><b>-wait</b></dt> 
<dd>Block until the thread finishes.</dd> 
<dt><b>-run (client only)</b></dt> 
<dd>Equivalent to &quot;-start -wait&quot;.</dd> 
<dt><b>-repeat NUMBER</b></dt> 
<dd>Instead of processing the specification only once, do it NUMBER times.</dd> 
<dt><b>-keepalive</b></dt> 
<dd>For repeat, do not open new connections but rather run all iterations in the same connection</dd> 
<dt><b>-break (server only)</b></dt> 
<dd>Stop the server.</dd> 
<dt><b>-listen STRING (server only)</b></dt> 
<dd>Dictate the listening socket for the server. STRING is of the form &quot;IP PORT&quot;, or &quot;/PATH/TO/SOCKET&quot; for a Unix domain socket. In the latter case, the path must begin with '/', and the server must be able to create it.</dd> 
<dt><b>-connect STRING (client only)</b></dt> 
<dd>Indicate the server to connect to. STRING is also of the form &quot;IP PORT&quot;, or &quot;/PATH/TO/SOCKET&quot;. As with &quot;server -listen&quot;, a Unix domain socket is recognized when STRING begins with a '/'.</dd> 
<dt><b>-dispatch (server only, s0 only)</b></dt> 
<dd>Normally, to keep things simple, server threads only handle one connection at a time, but the -dispatch switch allows to accept any number of connection and handle them following the given spec. <p>However, -dispatch is only allowed for the server name &quot;s0&quot;.</p> </dd> 
<dt><b>-proxy1 STRING (client only)</b></dt> 
<dd>Use the PROXY protocol version 1 for this connection. STRING is of the form &quot;CLIENTIP:PORT SERVERIP:PORT&quot;.</dd> 
<dt><b>-proxy2 STRING (client only)</b></dt> 
<dd>Use the PROXY protocol version 2 for this connection. STRING is of the form &quot;CLIENTIP:PORT SERVERIP:PORT [TLV [TLV ... ]]&quot;. <p>TLV is in the form name=val</p> <p>name: 0xID or alpn, authority, crc32c, noop, unique_id, netns val: 0x... or string</p> <p>ssl is currently not implemented (can be sent as hex)</p> </dd>
</dl><h3>Macros and automatic behaviour</h3>
<p>To make things easier in the general case, clients will connect by default to a Varnish server called v1. To connect to a different Varnish server, use '-connect ${vNAME_sock}'.</p>
<p>The -vcl+backend switch of the <b>varnish</b> command will add all the declared servers as backends. Be careful though, servers will by default listen to the 127.0.0.1 IP and will pick a random port, and publish 3 macros: sNAME_addr, sNAME_port and sNAME_sock, but only once they are started. For 'varnish -vcl+backend' to create the vcl with the correct values, the server must be started first.</p> <h3>Specification</h3>
<p>It's a string, either double-quoted &quot;like this&quot;, but most of the time enclosed in curly brackets, allowing multilining. Write a command per line in it, empty line are ignored, and long line can be wrapped by using a backslash. For example:</p> 
<pre>client c1 {
    txreq -url /foo \
          -hdr &quot;bar: baz&quot;
    rxresp
} -run
</pre>
<dl> 
<dt><b>accept (server only)</b></dt> 
<dd>Close the current connection, if any, and accept a new one. Note that this new connection is HTTP/1.x.</dd>
</dl><dl> 
<dt><b>chunked STRING</b></dt> 
<dd>Send STRING as chunked encoding.</dd>
</dl><dl> 
<dt><b>chunkedlen NUMBER</b></dt> 
<dd>Do as <b>chunked</b> except that the string will be generated for you, with a length of NUMBER characters.</dd>
</dl><dl> 
<dt><b>close (server only)</b></dt> 
<dd>Close the connection. Note that if operating in HTTP/2 mode no extra (GOAWAY) frame is sent, it's simply a TCP close.</dd>
</dl><dl> 
<dt><b>expect STRING1 OP STRING2</b></dt> 
<dd>Test if &quot;STRING1 OP STRING2&quot; is true, and if not, fails the test. OP can be ==, &lt;, &lt;=, &gt;, &gt;= when STRING1 and STRING2 represent numbers in which case it's an order operator. If STRING1 and STRING2 are meant as strings OP is a matching operator, either == (exact match) or ~ (regex match). <p>varnishtest will first try to resolve STRING1 and STRING2 by looking if they have special meanings, in which case, the resolved value is use for the test. Note that this value can be a string representing a number, allowing for tests such as:</p> </dd>
</dl> 
<pre>expect req.http.x-num &gt; 2
</pre>
<p>Here's the list of recognized strings, most should be obvious as they either match VCL logic, or the txreq/txresp options:</p> <ul> <li>remote.ip</li> <li>remote.port</li> <li>remote.path</li> <li>req.method</li> <li>req.url</li> <li>req.proto</li> <li>resp.proto</li> <li>resp.status</li> <li>resp.reason</li> <li>resp.chunklen</li> <li>req.bodylen</li> <li>req.body</li> <li>resp.bodylen</li> <li>resp.body</li> <li>req.http.NAME</li> <li>resp.http.NAME</li>
</ul>
<dl> 
<dt><b>expect_close</b></dt> 
<dd>Reads from the connection, expecting nothing to read but an EOF.</dd>
</dl><p>expect_pattern</p>
<p>Expect as the http body the test pattern generated by chunkedlen ('0'..'7' repeating).</p> <dl> 
<dt><b>fatal|non_fatal</b></dt> 
<dd>Control whether a failure of this entity should stop the test.</dd>
</dl><dl> 
<dt><b>gunzip</b></dt> 
<dd>Gunzip the body in place.</dd>
</dl><dl> 
<dt><b>recv NUMBER</b></dt> 
<dd>Read NUMBER bytes from the connection.</dd>
</dl><dl> 
<dt><b>rxchunk</b></dt> 
<dd>Receive an HTTP chunk.</dd>
</dl><dl> 
<dt><b>rxpri (server only)</b></dt> 
<dd>Receive a preface. If valid set the server to HTTP/2, abort otherwise.</dd>
</dl><dl> 
<dt><b>rxreq (server only)</b></dt> 
<dd>Receive and parse a request's headers and body.</dd>
</dl><dl> 
<dt><b>rxreqbody (server only)</b></dt> 
<dd>Receive a request's body.</dd>
</dl><dl> 
<dt><b>rxreqhdrs (server only)</b></dt> 
<dd>Receive and parse a request's headers (but not the body).</dd>
</dl><dl> 
<dt><b>rxresp [-no_obj] (client only)</b></dt> 
<dd>Receive and parse a response's headers and body. If -no_obj is present, only get the headers.</dd>
</dl><dl> 
<dt><b>rxrespbody (client only)</b></dt> 
<dd>Receive (part of) a response's body.</dd>
</dl><p>-max : max length of this receive, 0 for all</p> <dl> 
<dt><b>rxresphdrs (client only)</b></dt> 
<dd>Receive and parse a response's headers.</dd>
</dl><dl> 
<dt><b>send STRING</b></dt> 
<dd>Push STRING on the connection.</dd>
</dl><dl> 
<dt><b>send_n NUMBER STRING</b></dt> 
<dd>Write STRING on the socket NUMBER times.</dd>
</dl><dl> 
<dt><b>send_urgent STRING</b></dt> 
<dd>Send string as TCP OOB urgent data. You will never need this.</dd>
</dl><dl> 
<dt><b>sendhex STRING</b></dt> 
<dd>Send bytes as described by STRING. STRING should consist of hex pairs possibly separated by whitespace or newlines. For example: &quot;0F EE a5 3df2&quot;.</dd>
</dl><dl> 
<dt><b>settings -dectbl INT</b></dt> 
<dd>Force internal HTTP/2 settings to certain values. Currently only support setting the decoding table size.</dd>
</dl><dl> 
<dt><b>shell</b></dt> 
<dd>Same as for the top-level shell.</dd>
</dl><dl> 
<dt><b>shutdown</b></dt> 
<dd>Initiate shutdown.</dd>
</dl> <dl> 
<dt><b>-read</b></dt> 
<dd>Shutdown the read direction.</dd> 
<dt><b>-write</b></dt> 
<dd>Shutdown the write direction.</dd>
</dl>
<p>The default is both direction.</p><dl> 
<dt><b>stream</b></dt> 
<dd>HTTP/2 introduces the concept of streams, and these come with their own specification, and as it's quite big, have been moved to their own chapter.</dd>
</dl><dl> 
<dt><b>timeout NUMBER</b></dt> 
<dd>Set the TCP timeout for this entity.</dd>
</dl><dl> 
<dt><b>txpri (client only)</b></dt> 
<dd>Send an HTTP/2 preface (&quot;PRI * HTTP/2.0\r\n\r\nSM\r\n\r\n&quot;) and set client to HTTP/2.</dd>
</dl><dl> 
<dt><b>txreq|txresp [...]</b></dt> 
<dd>Send a minimal request or response, but overload it if necessary. <p>txreq is client-specific and txresp is server-specific.</p> <p>The only thing different between a request and a response, apart from who can send them is that the first line (request line vs status line), so all the options are pretty much the same.</p> </dd>
</dl> <dl> 
<dt><b>-method STRING (txreq only)</b></dt> 
<dd>What method to use (default: &quot;GET&quot;).</dd> 
<dt><b>-req STRING (txreq only)</b></dt> 
<dd>Alias for -method.</dd> 
<dt><b>-url STRING (txreq only)</b></dt> 
<dd>What location to use (default &quot;/&quot;).</dd> 
<dt><b>-proto STRING</b></dt> 
<dd>What protocol use in the status line. (default: &quot;HTTP/1.1&quot;).</dd> 
<dt><b>-status NUMBER (txresp only)</b></dt> 
<dd>What status code to return (default 200).</dd> 
<dt><b>-reason STRING (txresp only)</b></dt> 
<dd>What message to put in the status line (default: &quot;OK&quot;).</dd> 
<dt><b>-noserver (txresp only)</b></dt> 
<dd>Don't include a Server header with the id of the server.</dd> 
<dt><b>-nouseragent (txreq only)</b></dt> 
<dd>Don't include a User-Agent header with the id of the client.</dd>
</dl>
<p>These three switches can appear in any order but must come before the following ones.</p> <dl> 
<dt><b>-nohost</b></dt> 
<dd>Don't include a Host header in the request. Also Implied by the addition of a Host header with <b>-hdr</b>.</dd> 
<dt><b>-nolen</b></dt> 
<dd>Don't include a Content-Length header. Also implied by the addition of a Content-Length or Transfer-Encoding header with <b>-hdr</b>.</dd> 
<dt><b>-nodate</b></dt> 
<dd>Don't include a Date header in the response. Also implied by the addition of a Date header with <b>-hdr</b>.</dd> 
<dt><b>-hdr STRING</b></dt> 
<dd>Add STRING as a header, it must follow this format: &quot;name: value&quot;. It can be called multiple times.</dd> 
<dt><b>-hdrlen STRING NUMBER</b></dt> 
<dd>Add STRING as a header with NUMBER bytes of content.</dd>
</dl>
<p>You can then use the arguments related to the body:</p> <dl> 
<dt><b>-body STRING</b></dt> 
<dd>Input STRING as body.</dd> 
<dt><b>-bodyfrom FILE</b></dt> 
<dd>Same as -body but content is read from FILE.</dd> 
<dt><b>-bodylen NUMBER</b></dt> 
<dd>Generate and input a body that is NUMBER bytes-long.</dd> 
<dt><b>-gziplevel NUMBER</b></dt> 
<dd>Set the gzip level (call it before any of the other gzip switches).</dd> 
<dt><b>-gzipresidual NUMBER</b></dt> 
<dd>Add extra gzip bits. You should never need it.</dd> 
<dt><b>-gzipbody STRING</b></dt> 
<dd>Gzip STRING and send it as body.</dd> 
<dt><b>-gziplen NUMBER</b></dt> 
<dd>Combine -bodylen and -gzipbody: generate a string of length NUMBER, gzip it and send as body.</dd>
</dl>
<dl> 
<dt><b>write_body STRING</b></dt> 
<dd>Write the body of a request or a response to a file. By using the shell command, higher-level checks on the body can be performed (eg. XML, JSON, ...) provided that such checks can be delegated to an external program.</dd>
</dl><h3>delay</h3>
<p>NOTE: This command is available everywhere commands are given.</p>
<p>Sleep for the number of seconds specified in the argument. The number can include a fractional part, e.g. 1.5.</p> <h3>feature</h3>
<p>Test that the required feature(s) for a test are available, and skip the test otherwise; or change the interpretation of the test, as documented below. feature takes any number of arguments from this list:</p> <dl> 
<dt><b>64bit</b></dt> 
<dd>The environment is 64 bits</dd> 
<dt><b>ipv4</b></dt> 
<dd>127.0.0.1 works</dd> 
<dt><b>ipv6</b></dt> 
<dd>[::1] works</dd> 
<dt><b>dns</b></dt> 
<dd>DNS lookups are working</dd> 
<dt><b>topbuild</b></dt> 
<dd>The test has been started with '-i'</dd> 
<dt><b>root</b></dt> 
<dd>The test has been invoked by the root user</dd> 
<dt><b>user_varnish</b></dt> 
<dd>The varnish user is present</dd> 
<dt><b>user_vcache</b></dt> 
<dd>The vcache user is present</dd> 
<dt><b>group_varnish</b></dt> 
<dd>The varnish group is present</dd> 
<dt><b>cmd &lt;command-line&gt;</b></dt> 
<dd>A command line that should execute with a zero exit status</dd> 
<dt><b>ignore_unknown_macro</b></dt> 
<dd>Do not fail the test if a string of the form ${...} is not recognized as a macro.</dd> 
<dt><b>persistent_storage</b></dt> 
<dd>Varnish was built with the deprecated persistent storage.</dd> 
<dt><b>coverage</b></dt> 
<dd>Varnish was built with code coverage enabled.</dd> 
<dt><b>asan</b></dt> 
<dd>Varnish was built with the address sanitizer.</dd> 
<dt><b>msan</b></dt> 
<dd>Varnish was built with the memory sanitizer.</dd> 
<dt><b>tsan</b></dt> 
<dd>Varnish was built with the thread sanitizer.</dd> 
<dt><b>ubsan</b></dt> 
<dd>Varnish was built with the undefined behavior sanitizer.</dd> 
<dt><b>sanitizer</b></dt> 
<dd>Varnish was built with a sanitizer.</dd> 
<dt><b>workspace_emulator</b></dt> 
<dd>Varnish was built with its workspace emulator.</dd> 
<dt><b>abstract_uds</b></dt> 
<dd>Creation of an abstract unix domain socket succeeded.</dd> 
<dt><b>disable_aslr</b></dt> 
<dd>ASLR can be disabled.</dd>
</dl><p>A feature name can be prefixed with an exclamation mark (!) to skip a test if the feature is present.</p>
<p>Be careful with ignore_unknown_macro, because it may cause a test with a misspelled macro to fail silently. You should only need it if you must run a test with strings of the form &quot;${...}&quot;.</p> <h3>filewrite</h3>
<p>Write strings to file</p> <p>filewrite [-a] /somefile &quot;Hello&quot; &quot; &quot; &quot;Worldn&quot;</p><p>The -a flag opens the file in append mode.</p> <h3>haproxy</h3>
<p>Define and interact with haproxy instances.</p>
<p>To define a haproxy server, you'll use this syntax:</p> 
<pre>haproxy hNAME -conf-OK CONFIG
haproxy hNAME -conf-BAD ERROR CONFIG
haproxy hNAME [-D] [-W] [-arg STRING] [-conf[+vcl] STRING]
</pre>
<p>The first <b>haproxy hNAME</b> invocation will start the haproxy master process in the background, waiting for the <b>-start</b> switch to actually start the child.</p>
<p>Arguments:</p> <dl> 
<dt><b>hNAME</b></dt> 
<dd>Identify the HAProxy server with a string, it must starts with 'h'.</dd> 
<dt><b>-conf-OK CONFIG</b></dt> 

</dl> <dl> 
<dt><b>Run haproxy in '-c' mode to check config is OK</b></dt> 
<dd>stdout/stderr should contain 'Configuration file is valid' The exit code should be 0.</dd>
</dl>
<dl> 
<dt><b>-conf-BAD ERROR CONFIG</b></dt> 

</dl> <dl> 
<dt><b>Run haproxy in '-c' mode to check config is BAD.</b></dt> 
<dd>&quot;ERROR&quot; should be part of the diagnostics on stdout/stderr. The exit code should be 1.</dd>
</dl>
<dl> 
<dt><b>-D</b></dt> 
<dd>Run HAproxy in daemon mode. If not given '-d' mode used.</dd> 
<dt><b>-W</b></dt> 
<dd>Enable HAproxy in Worker mode.</dd> 
<dt><b>-S</b></dt> 
<dd>Enable HAproxy Master CLI in Worker mode</dd> 
<dt><b>-arg STRING</b></dt> 
<dd>Pass an argument to haproxy, for example &quot;-h simple_list&quot;.</dd> 
<dt><b>-cli STRING</b></dt> 
<dd>Specify the spec to be run by the command line interface (CLI).</dd> 
<dt><b>-mcli STRING</b></dt> 
<dd>Specify the spec to be run by the command line interface (CLI) of the Master process.</dd> 
<dt><b>-conf STRING</b></dt> 
<dd>Specify the configuration to be loaded by this HAProxy instance.</dd> 
<dt><b>-conf+backend STRING</b></dt> 

</dl> <dl> 
<dt><b>Specify the configuration to be loaded by this HAProxy instance,</b></dt> 
<dd>all server instances will be automatically appended</dd>
</dl>
<dl> 
<dt><b>-start</b></dt> 
<dd>Start this HAProxy instance.</dd> 
<dt><b>-wait</b></dt> 
<dd>Stop this HAProxy instance.</dd> 
<dt><b>-expectexit NUMBER</b></dt> 
<dd>Expect haproxy to <a href="/docs/linux/man/3-exit/">exit</a>(3) with this value</dd>
</dl><h3>haproxy CLI Specification</h3> <dl> 
<dt><b>expect OP STRING</b></dt> 
<dd>Regex match the CLI reception buffer with STRING if OP is ~ or, on the contrary, if OP is !~ check that there is no regex match.</dd>
</dl><dl> 
<dt><b>send STRING</b></dt> 
<dd>Push STRING on the CLI connection. STRING will be terminated by an end of line character (n).</dd>
</dl><h3>include</h3>
<p>Executes a vtc fragment:</p> 
<pre>include FILE [...]
</pre>
<p>Open a file and execute it as a VTC fragment. This command is available everywhere commands are given.</p> <h3>logexpect</h3>
<p>Reads the VSL and looks for records matching a given specification. It will process records trying to match the first pattern, and when done, will continue processing, trying to match the following pattern. If a pattern isn't matched, the test will fail.</p>
<p>logexpect threads are declared this way:</p> 
<pre>logexpect lNAME -v &lt;id&gt; [-g &lt;grouping&gt;] [-d 0|1] [-q query] \
        [vsl arguments] {
                expect &lt;skip&gt; &lt;vxid&gt; &lt;tag&gt; &lt;regex&gt;
                expect &lt;skip&gt; &lt;vxid&gt; &lt;tag&gt; &lt;regex&gt;
                fail add &lt;vxid&gt; &lt;tag&gt; &lt;regex&gt;
                fail clear
                abort
                ...
        } [-start|-wait|-run]
</pre>
<p>And once declared, you can start them, or wait on them:</p> 
<pre>logexpect lNAME &lt;-start|-wait&gt;
</pre>
<p>With:</p> <dl> 
<dt><b>lNAME</b></dt> 
<dd>Name the logexpect thread, it must start with 'l'.</dd> 
<dt><b>-v id</b></dt> 
<dd>Specify the varnish instance to use (most of the time, id=v1).</dd> 
<dt><b>-g &lt;session|request|vxid|raw</b></dt> 
<dd>Decide how records are grouped, see -g in <b>man varnishlog</b> for more information.</dd> 
<dt><b>-d &lt;0|1&gt;</b></dt> 
<dd>Start processing log records at the head of the log instead of the tail.</dd> 
<dt><b>-q query</b></dt> 
<dd>Filter records using a query expression, see <b>man vsl-query</b> for more information. Multiple -q options are not supported.</dd> 
<dt><b>-m</b></dt> 
<dd>Also emit log records for misses (only for debugging)</dd> 
<dt><b>-err</b></dt> 
<dd>Invert the meaning of success. Usually called once to expect the logexpect to fail</dd> 
<dt><b>-start</b></dt> 
<dd>Start the logexpect thread in the background.</dd> 
<dt><b>-wait</b></dt> 
<dd>Wait for the logexpect thread to finish</dd> 
<dt><b>-run</b></dt> 
<dd>Equivalent to &quot;-start -wait&quot;.</dd>
</dl><p>VSL arguments (similar to the varnishlog options):</p> <dl> 
<dt><b>-C</b></dt> 
<dd>Use caseless regex</dd> 
<dt><b>-i &lt;taglist&gt;</b></dt> 
<dd>Include tags</dd> 
<dt><b>-I &lt;[taglist:]regex&gt;</b></dt> 
<dd>Include by regex</dd> 
<dt><b>-T &lt;seconds&gt;</b></dt> 
<dd>Transaction end timeout</dd>
</dl><p>expect specification:</p> <dl> 
<dt><b>skip: [uint|*|?]</b></dt> 
<dd>Max number of record to skip</dd> 
<dt><b>vxid: [uint|*|=]</b></dt> 
<dd>vxid to match</dd> 
<dt><b>tag: [tagname|*|=]</b></dt> 
<dd>Tag to match against</dd> 
<dt><b>regex:</b></dt> 
<dd>regular expression to match against (optional)</dd>
</dl><p>For skip, vxid and tag, '*' matches anything, '=' expects the value of the previous matched record. The '?' marker is equivalent to zero, expecting a match on the next record. The difference is that '?' can be used when the order of individual consecutive logs is not deterministic. In other words, lines from a block of alternatives marked by '?' can be matched in any order, but all need to match eventually.</p>
<p>fail specification:</p>
<p>add: Add to the fail list</p> <p>Arguments are equivalent to expect, except for skip missing</p><p>clear: Clear the fail list</p>
<p>Any number of fail specifications can be active during execution of a logexpect. All active fail specifications are matched against every log line and, if any match, the logexpect fails immediately.</p>
<p>For a logexpect to end successfully, there must be no specs on the fail list, so logexpects should always end with</p> <p>expect &lt;skip&gt; &lt;vxid&gt; &lt;tag&gt; &lt;termination-condition&gt; fail clear</p><p>abort specification:</p>
<p><a href="/docs/linux/man/3-abort/">abort</a>(3) varnishtest, intended to help debugging of the VSL client library itself.</p> <h3>loop</h3> <dl> 
<dt><b>loop NUMBER STRING</b></dt> 
<dd>Process STRING as a specification, NUMBER times.</dd>
</dl><p>This works inside all specification strings</p> <h3>process</h3>
<p>Run a process with stdin+stdout on a pseudo-terminal and stderr on a pipe.</p>
<p>Output from the pseudo-terminal is copied verbatim to ${pNAME_out}, and the -log/-dump/-hexdump flags will also put it in the vtc-log.</p>
<p>The pseudo-terminal is not in ECHO mode, but if the programs run set it to ECHO mode (&quot;stty sane&quot;) any input sent to the process will also appear in this stream because of the ECHO.</p>
<p>Output from the stderr-pipe is copied verbatim to ${pNAME_err}, and is always included in the vtc_log.</p> <dl> 
<dt><b>process pNAME SPEC [-allow-core] [-expect-exit N] [-expect-signal N]</b></dt> 
<dd>[-dump] [-hexdump] [-log] [-run] [-close] [-kill SIGNAL] [-start] [-stop] [-wait] [-write STRING] [-writeln STRING] [-writehex HEXSTRING] [-need-bytes [+]NUMBER] [-screen-dump] [-winsz LINES COLUMNS] [-ansi-response] [-expect-cursor LINE COLUMN] [-expect-text LINE COLUMN TEXT] [-match-text LINE COLUMN REGEXP]</dd>
</dl>
<dl> 
<dt><b>pNAME</b></dt> 
<dd>Name of the process. It must start with 'p'.</dd> 
<dt><b>SPEC</b></dt> 
<dd>The command(s) to run in this process.</dd> 
<dt><b>-hexdump</b></dt> 
<dd>Log output with vtc_hexdump(). Must be before -start/-run.</dd> 
<dt><b>-dump</b></dt> 
<dd>Log output with vtc_dump(). Must be before -start/-run.</dd> 
<dt><b>-log</b></dt> 
<dd>Log output with VLU/vtc_log(). Must be before -start/-run.</dd> 
<dt><b>-start</b></dt> 
<dd>Start the process.</dd> 
<dt><b>-expect-exit N</b></dt> 
<dd>Expect exit status N</dd> 
<dt><b>-expect-signal N</b></dt> 
<dd>Expect signal in exit status N</dd> 
<dt><b>-allow-core</b></dt> 
<dd>Core dump in exit status is OK</dd> 
<dt><b>-wait</b></dt> 
<dd>Wait for the process to finish.</dd> 
<dt><b>-run</b></dt> 
<dd>Shorthand for -start -wait. <p>In most cases, if you just want to start a process and wait for it to finish, you can use the <b>shell</b> command instead. The following commands are equivalent:</p> </dd>
</dl> 
<pre>shell &quot;do --something&quot;
process p1 &quot;do --something&quot; -run
</pre>
<p>However, you may use the <b>process</b> variant to conveniently collect the standard input and output without dealing with shell redirections yourself. The <b>shell</b> command can also expect an expression from either output, consider using it if you only need to match one.</p>
<dl> 
<dt><b>-key KEYSYM</b></dt> 
<dd>Send emulated key-press. KEYSYM can be one of (NPAGE, PPAGE, HOME, END)</dd> 
<dt><b>-kill SIGNAL</b></dt> 
<dd>Send a signal to the process. The argument can be either the string &quot;TERM&quot;, &quot;INT&quot;, or &quot;KILL&quot; for SIGTERM, SIGINT or SIGKILL signals, respectively, or a hyphen (-) followed by the signal number. <p>If you need to use other signal names, you can use the <b><a href="/docs/linux/man/1-kill/">kill</a></b>(1) command directly:</p> </dd>
</dl> 
<pre>shell &quot;kill -USR1 ${pNAME_pid}&quot;
</pre>
<p>Note that SIGHUP usage is discouraged in test cases.</p>
<dl> 
<dt><b>-stop</b></dt> 
<dd>Shorthand for -kill TERM.</dd> 
<dt><b>-close</b></dt> 
<dd>Alias for &quot;-kill HUP&quot;</dd> 
<dt><b>-winsz LINES COLUMNS</b></dt> 
<dd>Change the terminal window size to LIN lines and COL columns.</dd> 
<dt><b>-write STRING</b></dt> 
<dd>Write a string to the process' stdin.</dd> 
<dt><b>-writeln STRING</b></dt> 
<dd>Same as -write followed by a newline (\n).</dd> 
<dt><b>-writehex HEXSTRING</b></dt> 
<dd>Same as -write but interpreted as hexadecimal bytes.</dd> 
<dt><b>-need-bytes [+]NUMBER</b></dt> 
<dd>Wait until at least NUMBER bytes have been received in total. If '+' is prefixed, NUMBER new bytes must be received.</dd> 
<dt><b>-ansi-response</b></dt> 
<dd>Respond to terminal respond-back sequences</dd> 
<dt><b>-expect-cursor LINE COLUMN</b></dt> 
<dd>Expect cursors location</dd> 
<dt><b>-expect-text LINE COLUMNS TEXT</b></dt> 
<dd>Wait for TEXT to appear at LIN,COL on the virtual screen. Lines and columns are numbered 1...N LIN==0 means &quot;on any line&quot; COL==0 means &quot;anywhere on the line&quot;</dd> 
<dt><b>-match-text LINE COLUMN REGEXP</b></dt> 
<dd>Wait for the PAT regular expression to match the text at LIN,COL on the virtual screen. Lines and columns are numbered 1...N LIN==0 means &quot;on any line&quot; COL==0 means &quot;anywhere on the line&quot;</dd> 
<dt><b>-screen-dump</b></dt> 
<dd>Dump the virtual screen into vtc_log</dd>
</dl><h3>setenv</h3>
<p>Set or change an environment variable:</p> 
<pre>setenv FOO &quot;bar baz&quot;
</pre>
<p>The above will set the environment variable $FOO to the value provided. There is also an <b>-ifunset</b> argument which will only set the value if the environment variable does not already exist:</p> 
<pre>setenv -ifunset FOO quux
</pre>
<h3>shell</h3>
<p>NOTE: This command is available everywhere commands are given.</p>
<p>Pass the string given as argument to a shell. If you have multiple commands to run, you can use curly brackets to describe a multi-lines script, eg:</p> 
<pre>shell {
        echo begin
        cat /etc/fstab
        echo end
}
</pre>
<p>By default a zero exit code is expected, otherwise the vtc will fail.</p>
<p>Notice that the commandstring is prefixed with &quot;exec 2&gt;&amp;1;&quot; to combine stderr and stdout back to the test process.</p>
<p>Optional arguments:</p> <dl> 
<dt><b>-err</b></dt> 
<dd>Expect non-zero exit code.</dd> 
<dt><b>-exit N</b></dt> 
<dd>Expect exit code N instead of zero.</dd> 
<dt><b>-expect STRING</b></dt> 
<dd>Expect string to be found in stdout+err.</dd> 
<dt><b>-match REGEXP</b></dt> 
<dd>Expect regexp to match the stdout+err output.</dd>
</dl><h3>stream</h3>
<p>(note: this section is at the top-level for easier navigation, but it's part of the client/server specification)</p>
<p>Streams map roughly to a request in HTTP/2, a request is sent on stream N, the response too, then the stream is discarded. The main exception is the first stream, 0, that serves as coordinator.</p>
<p>Stream syntax follow the client/server one:</p> 
<pre>stream ID [SPEC] [ACTION]
</pre>
<p>ID is the HTTP/2 stream number, while SPEC describes what will be done in that stream. If ID has the value <b>next</b>, the actual stream number is computed based on the last one.</p>
<p>Note that, when parsing a stream action, if the entity isn't operating in HTTP/2 mode, these spec is ran before:</p> 
<pre>txpri/rxpri # client/server
stream 0 {
    txsettings
    rxsettings
    txsettings -ack
    rxsettings
    expect settings.ack == true
} -run
</pre>
<p>And HTTP/2 mode is then activated before parsing the specification.</p> <h3>Actions</h3> <dl> 
<dt><b>-start</b></dt> 
<dd>Run the specification in a thread, giving back control immediately.</dd> 
<dt><b>-wait</b></dt> 
<dd>Wait for the started thread to finish running the spec.</dd> 
<dt><b>-run</b></dt> 
<dd>equivalent to calling <b>-start</b> then <b>-wait</b>.</dd>
</dl><h3>Specification</h3>
<p>The specification of a stream follows the exact same rules as one for a client or a server.</p> <h3>txreq, txresp, txcont, txpush</h3>
<p>These four commands are about sending headers. txreq and txresp will send HEADER frames; txcont will send CONTINUATION frames; txpush PUSH frames. The only difference between txreq and txresp are the default headers set by each of them.</p> <dl> 
<dt><b>-noadd</b></dt> 
<dd>Do not add default headers. Useful to avoid duplicates when sending default headers using <b>-hdr</b>, <b>-idxHdr</b> and <b>-litIdxHdr</b>.</dd> 
<dt><b>-status INT (txresp)</b></dt> 
<dd>Set the :status pseudo-header.</dd> 
<dt><b>-url STRING (txreq, txpush)</b></dt> 
<dd>Set the :path pseudo-header.</dd> 
<dt><b>-method STRING (txreq, txpush)</b></dt> 
<dd>Set the :method pseudo-header.</dd> 
<dt><b>-req STRING (txreq, txpush)</b></dt> 
<dd>Alias for -method.</dd> 
<dt><b>-scheme STRING (txreq, txpush)</b></dt> 
<dd>Set the :scheme pseudo-header.</dd> 
<dt><b>-hdr STRING1 STRING2</b></dt> 
<dd>Insert a header, STRING1 being the name, and STRING2 the value.</dd> 
<dt><b>-idxHdr INT</b></dt> 
<dd>Insert an indexed header, using INT as index.</dd> 
<dt><b>-litIdxHdr inc|not|never INT huf|plain STRING</b></dt> 
<dd>Insert an literal, indexed header. The first argument specify if the header should be added to the table, shouldn't, or mustn't be compressed if/when retransmitted. <p>INT is the index of the header name to use.</p> <p>The third argument informs about the Huffman encoding: yes (huf) or no (plain).</p> <p>The last term is the literal value of the header.</p> </dd> 
<dt><b>-litHdr inc|not|never huf|plain STRING1 huf|plain STRING2</b></dt> 
<dd>Insert a literal header, with the same first argument as <b>-litIdxHdr</b>. <p>The second and third terms tell what the name of the header is and if it should be Huffman-encoded, while the last two do the same regarding the value.</p> </dd> 
<dt><b>-body STRING (txreq, txresp)</b></dt> 
<dd>Specify a body, effectively putting STRING into a DATA frame after the HEADER frame is sent.</dd> 
<dt><b>-bodyfrom FILE (txreq, txresp)</b></dt> 
<dd>Same as <b>-body</b> but content is read from FILE.</dd> 
<dt><b>-bodylen INT (txreq, txresp)</b></dt> 
<dd>Do the same thing as <b>-body</b> but generate a string of INT length for you.</dd> 
<dt><b>-gzipbody STRING (txreq, txresp)</b></dt> 
<dd>Gzip STRING and send it as body.</dd> 
<dt><b>-gziplen NUMBER (txreq, txresp)</b></dt> 
<dd>Combine -bodylen and -gzipbody: generate a string of length NUMBER, gzip it and send as body.</dd> 
<dt><b>-nostrend (txreq, txresp)</b></dt> 
<dd>Don't set the END_STREAM flag automatically, making the peer expect a body after the headers.</dd> 
<dt><b>-nohdrend</b></dt> 
<dd>Don't set the END_HEADERS flag automatically, making the peer expect more HEADER frames.</dd> 
<dt><b>-dep INT (txreq, txresp)</b></dt> 
<dd>Tell the peer that this content depends on the stream with the INT id.</dd> 
<dt><b>-ex (txreq, txresp)</b></dt> 
<dd>Make the dependency exclusive (<b>-dep</b> is still needed).</dd> 
<dt><b>-weight (txreq, txresp)</b></dt> 
<dd>Set the weight for the dependency.</dd> 
<dt><b>-promised INT (txpush)</b></dt> 
<dd>The id of the promised stream.</dd> 
<dt><b>-pad STRING / -padlen INT (txreq, txresp, txpush)</b></dt> 
<dd>Add string as padding to the frame, either the one you provided with -pad, or one that is generated for you, of length INT is -padlen case.</dd>
</dl><h3>txdata</h3>
<p>By default, data frames are empty. The receiving end will know the whole body has been delivered thanks to the END_STREAM flag set in the last DATA frame, and txdata automatically set it.</p> <dl> 
<dt><b>-data STRING</b></dt> 
<dd>Data to be embedded into the frame.</dd> 
<dt><b>-datalen INT</b></dt> 
<dd>Generate and INT-bytes long string to be sent in the frame.</dd> 
<dt><b>-pad STRING / -padlen INT</b></dt> 
<dd>Add string as padding to the frame, either the one you provided with -pad, or one that is generated for you, of length INT is -padlen case.</dd> 
<dt><b>-nostrend</b></dt> 
<dd>Don't set the END_STREAM flag, allowing to send more data on this stream.</dd>
</dl><h3>rxreq, rxresp</h3>
<p>These are two convenience functions to receive headers and body of an incoming request or response. The only difference is that rxreq can only be by a server, and rxresp by a client.</p> <h3>rxhdrs</h3>
<p><b>rxhdrs</b> will expect one HEADER frame, then, depending on the arguments, zero or more CONTINUATION frame.</p> <dl> 
<dt><b>-all</b></dt> 
<dd>Keep waiting for CONTINUATION frames until END_HEADERS flag is seen.</dd> 
<dt><b>-some INT</b></dt> 
<dd>Retrieve INT - 1 CONTINUATION frames after the HEADER frame.</dd>
</dl><h3>rxpush</h3>
<p>This works like <b>rxhdrs</b>, expecting a PUSH frame and then zero or more CONTINUATION frames.</p> <dl> 
<dt><b>-all</b></dt> 
<dd>Keep waiting for CONTINUATION frames until END_HEADERS flag is seen.</dd> 
<dt><b>-some INT</b></dt> 
<dd>Retrieve INT - 1 CONTINUATION frames after the PUSH frame.</dd>
</dl><h3>rxdata</h3>
<p>Receiving data is done using the <b>rxdata</b> keywords and will retrieve one DATA frame, if you wish to receive more, you can use these two convenience arguments:</p> <dl> 
<dt><b>-all</b></dt> 
<dd>keep waiting for DATA frame until one sets the END_STREAM flag</dd> 
<dt><b>-some INT</b></dt> 
<dd>retrieve INT DATA frames.</dd>
</dl><p>Receive a frame, any frame.</p> <h3>sendhex</h3>
<p>Push bytes directly on the wire. sendhex takes exactly one argument: a string describing the bytes, in hex notation, with possible whitespaces between them. Here's an example:</p> 
<pre>sendhex &quot;00 00 08 00 0900       8d&quot;
</pre>
<h3>rxgoaway</h3>
<p>Receive a GOAWAY frame.</p> <h3>txgoaway</h3>
<p>Possible options include:</p> <dl> 
<dt><b>-err STRING|INT</b></dt> 
<dd>set the error code to explain the termination. The second argument can be a integer or the string version of the error code as found in rfc7540#7.</dd> 
<dt><b>-laststream INT</b></dt> 
<dd>the id of the &quot;highest-numbered stream identifier for which the sender of the GOAWAY frame might have taken some action on or might yet take action on&quot;.</dd> 
<dt><b>-debug</b></dt> 
<dd>specify the debug data, if any to append to the frame.</dd>
</dl><h3>gunzip</h3>
<p>Same as the <b>gunzip</b> command for HTTP/1.</p> <h3>rxping</h3>
<p>Receive a PING frame.</p> <h3>txping</h3>
<p>Send PING frame.</p> <dl> 
<dt><b>-data STRING</b></dt> 
<dd>specify the payload of the frame, with STRING being an 8-char string.</dd> 
<dt><b>-ack</b></dt> 
<dd>set the ACK flag.</dd>
</dl><h3>rxprio</h3>
<p>Receive a PRIORITY frame.</p> <h3>txprio</h3>
<p>Send a PRIORITY frame</p> <dl> 
<dt><b>-stream INT</b></dt> 
<dd>indicate the id of the stream the sender stream depends on.</dd> 
<dt><b>-ex</b></dt> 
<dd>the dependency should be made exclusive (only this streams depends on the parent stream).</dd> 
<dt><b>-weight INT</b></dt> 
<dd>an 8-bits integer is used to balance priority between streams depending on the same streams.</dd>
</dl><h3>rxrst</h3>
<p>Receive a RST_STREAM frame.</p> <h3>txrst</h3>
<p>Send a RST_STREAM frame. By default, txrst will send a 0 error code (NO_ERROR).</p> <dl> 
<dt><b>-err STRING|INT</b></dt> 
<dd>Sets the error code to be sent. The argument can be an integer or a string describing the error, such as NO_ERROR, or CANCEL (see rfc7540#11.4 for more strings).</dd>
</dl><h3>rxsettings</h3>
<p>Receive a SETTINGS frame.</p> <h3>txsettings</h3>
<p>SETTINGS frames must be acknowledge, arguments are as follow (most of them are from rfc7540#6.5.2):</p> <dl> 
<dt><b>-hdrtbl INT</b></dt> 
<dd>headers table size</dd> 
<dt><b>-push BOOL</b></dt> 
<dd>whether push frames are accepted or not</dd> 
<dt><b>-maxstreams INT</b></dt> 
<dd>maximum concurrent streams allowed</dd> 
<dt><b>-winsize INT</b></dt> 
<dd>sender's initial window size</dd> 
<dt><b>-framesize INT</b></dt> 
<dd>largest frame size authorized</dd> 
<dt><b>-hdrsize INT</b></dt> 
<dd>maximum size of the header list authorized</dd> 
<dt><b>-0xHH[HH] INT</b></dt> 
<dd>tx arbitraty settings with tag xx</dd> 
<dt><b>-ack</b></dt> 
<dd>set the ack bit</dd>
</dl><h3>rxwinup</h3>
<p>Receive a WINDOW_UPDATE frame.</p> <h3>txwinup</h3>
<p>Transmit a WINDOW_UPDATE frame, increasing the amount of credit of the connection (from stream 0) or of the stream (any other stream).</p> <dl> 
<dt><b>-size INT</b></dt> 
<dd>give INT credits to the peer.</dd>
</dl><dl> 
<dt><b>write_body STRING</b></dt> 
<dd>Same as the <b>write_body</b> command for HTTP/1.</dd>
</dl><h3>expect</h3>
<p>expect in stream works as it does in client or server, except that the elements compared will be different.</p>
<p>Most of these elements will be frame specific, meaning that the last frame received on that stream must of the correct type.</p>
<p>Here the list of keywords you can look at.</p> <h3>GOAWAY specific</h3> <dl> 
<dt><b>goaway.err</b></dt> 
<dd>The error code (as integer) of the GOAWAY frame.</dd> 
<dt><b>goaway.laststream</b></dt> 
<dd>Last-Stream-ID</dd> 
<dt><b>goaway.debug</b></dt> 
<dd>Debug data, if any.</dd>
</dl><h3>PING specific</h3> <dl> 
<dt><b>ping.data</b></dt> 
<dd>The 8-bytes string of the PING frame payload.</dd> 
<dt><b>ping.ack (PING)</b></dt> 
<dd>&quot;true&quot; if the ACK flag was set, &quot;false&quot; otherwise.</dd>
</dl><h3>PRIORITY specific</h3> <dl> 
<dt><b>prio.stream</b></dt> 
<dd>The stream ID announced.</dd> 
<dt><b>prio.exclusive</b></dt> 
<dd>&quot;true&quot; if the priority is exclusive, else &quot;false&quot;.</dd> 
<dt><b>prio.weight</b></dt> 
<dd>The dependency weight.</dd>
</dl><h3>PUSH_PROMISE specific</h3> <dl> 
<dt><b>push.id</b></dt> 
<dd>The id of the promised stream.</dd>
</dl><h3>RESET_STREAM specific</h3> <dl> 
<dt><b>rst.err</b></dt> 
<dd>The error code (as integer) of the RESET_STREAM frame.</dd>
</dl><h3>SETTINGS specific</h3> <dl> 
<dt><b>settings.ack</b></dt> 
<dd>&quot;true&quot; if the ACK flag was set, else &quot;false&quot;.</dd> 
<dt><b>settings.push</b></dt> 
<dd>&quot;true&quot; if the push settings was set to yes, &quot;false&quot; if set to no, and &lt;undef&gt; if not present.</dd> 
<dt><b>settings.hdrtbl</b></dt> 
<dd>Value of HEADER_TABLE_SIZE if set, &lt;undef&gt; otherwise.</dd> 
<dt><b>settings.maxstreams</b></dt> 
<dd>Value of MAX_CONCURRENT_STREAMS if set, &lt;undef&gt; otherwise.</dd> 
<dt><b>settings.winsize</b></dt> 
<dd>Value of INITIAL_WINDOW_SIZE if set, &lt;undef&gt; otherwise.</dd> 
<dt><b>setting.framesize</b></dt> 
<dd>Value of MAX_FRAME_SIZE if set, &lt;undef&gt; otherwise.</dd> 
<dt><b>settings.hdrsize</b></dt> 
<dd>Value of MAX_HEADER_LIST_SIZE if set, &lt;undef&gt; otherwise.</dd>
</dl><h3>WINDOW_UPDATE specific</h3> <dl> 
<dt><b>winup.size</b></dt> 
<dd>The size of the upgrade given by the WINDOW_UPDATE frame.</dd>
</dl><h3>Generic frame</h3> <dl> 
<dt><b>frame.data</b></dt> 
<dd>Payload of the last frame</dd> 
<dt><b>frame.type</b></dt> 
<dd>Type of the frame, as integer.</dd> 
<dt><b>frame.size</b></dt> 
<dd>Size of the frame.</dd> 
<dt><b>frame.stream</b></dt> 
<dd>Stream of the frame (correspond to the one you are executing this from, obviously).</dd> 
<dt><b>frame.padding (for DATA, HEADERS, PUSH_PROMISE frames)</b></dt> 
<dd>Number of padded bytes.</dd>
</dl><h3>Request and response</h3>
<p>Note: it's possible to inspect a request or response while it is still being construct (in-between two frames for example).</p> <dl> 
<dt><b>req.bodylen / resp.bodylen</b></dt> 
<dd>Length in bytes of the request/response so far.</dd> 
<dt><b>req.body / resp.body</b></dt> 
<dd>Body of the request/response so far.</dd> 
<dt><b>req.http.STRING / resp.http.STRING</b></dt> 
<dd>Value of the header STRING in the request/response.</dd> 
<dt><b>req.status / resp.status</b></dt> 
<dd>:status pseudo-header's value.</dd> 
<dt><b>req.url / resp.url</b></dt> 
<dd>:path pseudo-header's value.</dd> 
<dt><b>req.method / resp.method</b></dt> 
<dd>:method pseudo-header's value.</dd> 
<dt><b>req.authority / resp.authority</b></dt> 
<dd>:method pseudo-header's value.</dd> 
<dt><b>req.scheme / resp.scheme</b></dt> 
<dd>:method pseudo-header's value.</dd>
</dl><h3>Stream</h3> <dl> 
<dt><b>stream.window</b></dt> 
<dd>The current local window size of the stream, or, if on stream 0, of the connection.</dd> 
<dt><b>stream.peer_window</b></dt> 
<dd>The current peer window size of the stream, or, if on stream 0, of the connection.</dd> 
<dt><b>stream.weight</b></dt> 
<dd>Weight of the stream</dd> 
<dt><b>stream.dependency</b></dt> 
<dd>Id of the stream this one depends on.</dd>
</dl><h3>Index tables</h3> <dl> 
<dt><b>tbl.dec.size / tbl.enc.size</b></dt> 
<dd>Size (bytes) of the decoding/encoding table.</dd> 
<dt><b>tbl.dec.size / tbl.enc.maxsize</b></dt> 
<dd>Maximum size (bytes) of the decoding/encoding table.</dd> 
<dt><b>tbl.dec.length / tbl.enc.length</b></dt> 
<dd>Number of headers in decoding/encoding table.</dd> 
<dt><b>tbl.dec[INT].key / tbl.enc[INT].key</b></dt> 
<dd>Name of the header at index INT of the decoding/encoding table.</dd> 
<dt><b>tbl.dec[INT].value / tbl.enc[INT].value</b></dt> 
<dd>Value of the header at index INT of the decoding/encoding table.</dd>
</dl><h3>syslog</h3>
<p>Define and interact with syslog instances (for use with haproxy)</p>
<p>To define a syslog server, you'll use this syntax:</p> 
<pre>syslog SNAME
</pre>
<p>Arguments:</p> <dl> 
<dt><b>SNAME</b></dt> 
<dd>Identify the syslog server with a string which must start with 'S'.</dd> 
<dt><b>-level STRING</b></dt> 
<dd>Set the default syslog priority level used by any subsequent &quot;recv&quot; command. Any syslog dgram with a different level will be skipped by &quot;recv&quot; command. This default level value may be superseded by &quot;recv&quot; command if supplied as first argument: &quot;recv &lt;level&gt;&quot;.</dd> 
<dt><b>-start</b></dt> 
<dd>Start the syslog server thread in the background.</dd> 
<dt><b>-repeat</b></dt> 

</dl> <dl> 
<dt><b>Instead of processing the specification only once, do it</b></dt> 
<dd>NUMBER times.</dd>
</dl>
<dl> 
<dt><b>-bind</b></dt> 
<dd>Bind the syslog socket to a local address.</dd> 
<dt><b>-wait</b></dt> 
<dd>Wait for that thread to terminate.</dd> 
<dt><b>-stop</b></dt> 
<dd>Stop the syslog server thread.</dd>
</dl><h3>tunnel</h3>
<p>The goal of a tunnel is to help control the data transfer between two parties, for example to trigger socket timeouts in the middle of protocol frames, without the need to change how both parties are implemented.</p>
<p>A tunnel accepts a connection and then connects on behalf of the source to the desired destination. Once both connections are established the tunnel will transfer bytes unchanged between the source and destination. Transfer can be interrupted, usually with the help of synchronization methods like barriers. Once the transfer is paused, it is possible to let a specific amount of bytes move in either direction.</p> <h3>Arguments</h3> <dl> 
<dt><b>-start</b></dt> 
<dd>Start the tunnel in background, processing the last given specification.</dd> 
<dt><b>-start+pause</b></dt> 
<dd>Start the tunnel, but already paused.</dd> 
<dt><b>-wait</b></dt> 
<dd>Block until the thread finishes.</dd> 
<dt><b>-listen STRING</b></dt> 
<dd>Dictate the listening socket for the server. STRING is of the form &quot;IP PORT&quot;, or &quot;HOST PORT&quot;. <p>Listens by defaults to a local random port.</p> </dd> 
<dt><b>-connect STRING</b></dt> 
<dd>Indicate the server to connect to. STRING is also of the form &quot;IP PORT&quot;, or &quot;HOST PORT&quot;. <p>Connects by default to a varnish instance called <b>v1</b>.</p> </dd>
</dl><h3>Specification</h3>
<p>The specification contains a list of tunnel commands that can be combined with barriers and delays. For example:</p> 
<pre>tunnel t1 {
    barrier b1 sync
    pause
    delay 1
    send 42
    barrier b2 sync
    resume
} -start
</pre>
<p>If one end of the tunnel is closed before the end of the specification the test case will fail. A specification that ends in a paused state will implicitly resume the tunnel.</p> <dl> 
<dt><b>pause</b></dt> 
<dd>Wait for in-flight bytes to be transferred and pause the tunnel. <p>The tunnel must be running.</p> </dd>
</dl><dl> 
<dt><b>recv NUMBER</b></dt> 
<dd>Wait until NUMBER bytes are transferred from destination to source. <p>The tunnel must be paused, it remains paused afterwards.</p> </dd>
</dl><dl> 
<dt><b>resume</b></dt> 
<dd>Resume the transfer of bytes in both directions. <p>The tunnel must be paused.</p> </dd>
</dl><dl> 
<dt><b>send NUMBER</b></dt> 
<dd>Wait until NUMBER bytes are transferred from source to destination. <p>The tunnel must be paused, it remains paused afterwards.</p> </dd>
</dl><h3>varnish</h3>
<p>Define and interact with varnish instances.</p>
<p>To define a Varnish server, you'll use this syntax:</p> 
<pre>varnish vNAME [-arg STRING] [-vcl STRING] [-vcl+backend STRING]
        [-errvcl STRING STRING] [-jail STRING] [-proto PROXY]
</pre>
<p>The first <b>varnish vNAME</b> invocation will start the varnishd master process in the background, waiting for the <b>-start</b> switch to actually start the child.</p>
<p>Types used in the description below:</p> <dl> 
<dt><b>PATTERN</b></dt> 
<dd>is a 'glob' style pattern (ie: <a href="/docs/linux/man/3-fnmatch/">fnmatch</a>(3)) as used in shell filename expansion.</dd>
</dl><p>Arguments:</p> <dl> 
<dt><b>vNAME</b></dt> 
<dd>Identify the Varnish server with a string, it must starts with 'v'.</dd> 
<dt><b>-arg STRING</b></dt> 
<dd>Pass an argument to varnishd, for example &quot;-h simple_list&quot;. <p>If the ${varnishd_args_prepend} or ${varnishd_args_append} macros are defined, they are expanded and inserted before / appended to the varnishd command line as constructed by varnishtest, before the command line itself is expanded. This enables tweaks to the varnishd command line without editing test cases. This macros can be defined using the <b>-D</b> option for varnishtest.</p> </dd> 
<dt><b>-vcl STRING</b></dt> 
<dd>Specify the VCL to load on this Varnish instance. You'll probably want to use multi-lines strings for this ({...}).</dd> 
<dt><b>-vcl+backend STRING</b></dt> 
<dd>Do the exact same thing as -vcl, but adds the definition block of known backends (ie. already defined).</dd> 
<dt><b>-errvcl STRING1 STRING2</b></dt> 
<dd>Load STRING2 as VCL, expecting it to fail, and Varnish to send an error string matching STRING1</dd> 
<dt><b>-jail STRING</b></dt> 
<dd>Look at <b>man varnishd</b> (-j) for more information.</dd> 
<dt><b>-proto PROXY</b></dt> 
<dd>Have Varnish use the proxy protocol. Note that PROXY here is the actual string.</dd>
</dl><p>You can decide to start the Varnish instance and/or wait for several events:</p> 
<pre>varnish vNAME [-start] [-wait] [-wait-running] [-wait-stopped]
</pre>
<dl> 
<dt><b>-start</b></dt> 
<dd>Start the child process. <p>Once successfully started, the following macros are available for the default listen address: <b>${vNAME_addr}</b>, <b>${vNAME_port}</b> and <b>${vNAME_sock}</b>. Additional macros are available, including the listen address name for each address vNAME listens to, like for example: <b>${vNAME_a0_addr}</b>.</p> </dd> 
<dt><b>-stop</b></dt> 
<dd>Stop the child process.</dd> 
<dt><b>-syntax</b></dt> 
<dd>Set the VCL syntax level for this command (default: 4.1)</dd> 
<dt><b>-wait</b></dt> 
<dd>Wait for that instance to terminate.</dd> 
<dt><b>-wait-running</b></dt> 
<dd>Wait for the Varnish child process to be started.</dd> 
<dt><b>-wait-stopped</b></dt> 
<dd>Wait for the Varnish child process to stop.</dd> 
<dt><b>-cleanup</b></dt> 
<dd>Once Varnish is stopped, clean everything after it. This is only used in very few tests and you should never need it.</dd> 
<dt><b>-expectexit NUMBER</b></dt> 
<dd>Expect varnishd to <a href="/docs/linux/man/3-exit/">exit</a>(3) with this value</dd>
</dl><p>Once Varnish is started, you can talk to it (as you would through <b>varnishadm</b>) with these additional switches:</p> 
<pre>varnish vNAME [-cli STRING] [-cliok STRING] [-clierr STRING]
              [-clijson STRING]
</pre>
<dl> 
<dt><b>-cli STRING|-cliok STRING|-clierr STATUS STRING|-cliexpect REGEXP STRING</b></dt> 
<dd>All four of these will send STRING to the CLI, the only difference is what they expect the result to be. -cli doesn't expect anything, -cliok expects 200, -clierr expects STATUS, and -cliexpect expects the REGEXP to match the returned response.</dd> 
<dt><b>-clijson STRING</b></dt> 
<dd>Send STRING to the CLI, expect success (CLIS_OK/200) and check that the response is parsable JSON.</dd>
</dl><p>It is also possible to interact with its shared memory (as you would through tools like <b>varnishstat</b>) with additional switches:</p> <dl> 
<dt><b>-expect !PATTERN|PATTERN OP NUMBER|PATTERN OP PATTERN</b></dt> 
<dd>Look into the VSM and make sure the first VSC counter identified by PATTERN has a correct value. OP can be ==, &gt;, &gt;=, &lt;, &lt;=. For example:</dd>
</dl> 
<pre>varnish v1 -expect SM?.s1.g_space &gt; 1000000
varnish v1 -expect cache_hit &gt;= cache_hit_grace
</pre>
<p>In the ! form the test fails if a counter matches PATTERN.</p>
<p>The <b>MAIN.</b> namespace can be omitted from PATTERN.</p>
<p>The test takes up to 5 seconds before timing out.</p>
<dl> 
<dt><b>-vsc PATTERN</b></dt> 
<dd>Dump VSC counters matching PATTERN.</dd> 
<dt><b>-vsl_catchup</b></dt> 
<dd>Wait until the logging thread has idled to make sure that all the generated log is flushed</dd>
</dl><h3>varnishtest</h3>
<p>Alternate name for 'vtest', see above.</p> <h3>vsm</h3>
<p>Interact with the shared memory of a varnish instance.</p>
<p>To define a VSM consumer, use this syntax:</p> 
<pre>vsm mNAME [-n STRING]
</pre>
<p>Arguments:</p> <dl> 
<dt><b>mNAME</b></dt> 
<dd>Identify the VSM consumer, it must starts with 'm'.</dd> 
<dt><b>-n STRING</b></dt> 
<dd>Choose the working directory of the varnish instance. By default a VSM consumer connects to <b>${v1_name}</b>.</dd> 
<dt><b>-attach</b></dt> 
<dd>Attach to a new varnish instance. Implicitly detach from the current varnish instance if applicable.</dd> 
<dt><b>-detach</b></dt> 
<dd>Detach from the current varnish instance.</dd> 
<dt><b>-expect-status STRING</b></dt> 
<dd>Check that the status of VSM matches the list of status flags from STRING. The expected status is represented as a comma-separated list of flags. The list of flags in STRING is not sensitive to the order of flags. <p>The available flags are:</p> </dd>
</dl> <ul> <li><b>mgt-running</b></li> <li><b>mgt-changed</b></li> <li><b>mgt-restarted</b></li> <li><b>wrk-running</b></li> <li><b>wrk-changed</b></li> <li><b>wrk-restarted</b></li>
</ul>
<p>Expecting a status automatically attaches to the varnish instance if that was not already the case.</p><h3>vtest</h3>
<p>This should be the first command in your vtc as it will identify the test case with a short yet descriptive sentence. It takes exactly one argument, a string, eg:</p> 
<pre>vtest &quot;Check that vtest is actually a valid command&quot;
</pre>
<p>It will also print that string in the log.</p> <h2>HISTORY</h2>
<p>This document has been written by Guillaume Quintard.</p> <h2>SEE ALSO</h2> <ul> <li><i><a href="/docs/linux/man/1-varnishtest/">varnishtest</a>(1)</i></li> <li><i>vmod_vtc(3)</i></li>
</ul><h2>COPYRIGHT</h2>
<p>This document is licensed under the same licence as Varnish itself. See LICENCE for details.</p> <dl> 
<dt>•</dt> 
<dd>Copyright (c) 2006-2016 Varnish Software AS</dd>
</dl>
