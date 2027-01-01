---

title: "slowhttptest(1)"
name: "slowhttptest"
section: "1"
letter: "s"
url: "/docs/linux/man/1-slowhttptest/"
description: "slowhttptest – Denial Of Service attacks simulator"
---

<p><code>slowhttptest</code> – Denial Of Service attacks simulator</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>slowhttptest</code></td> <td>[<code>-H|B|R|X</code>] [<code>-g</code>] [<code>-a</code> <var>range start</var>] [<code>-b</code> <var>range limit</var>] [<code>-c</code> <var>number of connections</var>] [<code>-d</code> <var>all traffic directed through HTTP proxy at host:port</var>] [<code>-e</code> <var>probe traffic directed through HTTP proxy at host:port</var>] [<code>-f</code> <var>value of Content-type header</var>] [<code>-i</code> <var>interval in seconds</var>] [<code>-k</code> <var>request multiply factor</var>] [<code>-l</code> <var>test duration in seconds</var>] [<code>-m</code> <var>value of Accept header</var>] [<code>-n</code> <var>slow read interval in seconds</var>] [<code>-o</code> <var>output file path and/or name</var>] [<code>-p</code> <var>timeout for probe connection in seconds</var>] [<code>-r</code> <var>connection per second</var>] [<code>-s</code> <var>value of Content-Length header</var>] [<code>-t</code> <var>HTTP verb</var>] [<code>-u</code> <var>absolute URL</var>] [<code>-v</code> <var>output verbosity level</var>] [<code>-w</code> <var>advertised window size range start</var>] [<code>-x</code> <var>max length of follow up data</var>] [<code>-y</code> <var>advertised window size range end</var>] [<code>-z</code> <var>slow read from receive buffer in bytes</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>slowhttptest</code> implements most common low-bandwidth Application Layer DoS attacks and produces CSV and HTML files with test statistics.</p>
<p>Currently supported attacks are:</p>

<ul> <li>Slowloris</li> <li>Slow HTTP POST</li> <li>Apache Range Header</li> <li>Slow Read</li>
</ul>
<p>The options are as follows:</p>
<dl> 
<dt><code>-g</code></dt> 
<dd>Forces <code>slowhttptest</code> to generate CSV and HTML files when test finishes with timestamp in filename.</dd> 
<dt><code>-H</code></dt> 
<dd>Starts <code>slowhttptest</code> in SlowLoris mode, sending unfinished HTTP requests.</dd> 
<dt><code>-B</code></dt> 
<dd>Starts <code>slowhttptest</code> in Slow POST mode, sending unfinished HTTP message bodies.</dd> 
<dt><code>-R</code></dt> 
<dd>Starts <code>slowhttptest</code> in Range Header mode, sending malicious Range Request header data.</dd> 
<dt><code>-X</code></dt> 
<dd>Starts <code>slowhttptest</code> in Slow Read mode, reading HTTP responses slowly.</dd> 
<dt><code>-a</code> <var>start</var></dt> 
<dd>Sets the start value of range-specifier for Range Header attack.</dd> 
<dt><code>-b</code> <var>bytes</var></dt> 
<dd>Sets the limit value of range-specifier for Range Header attack.</dd> 
<dt><code>-c</code> <var>number of connections</var></dt> 
<dd>Specifies the target number of connections to establish during the test.</dd> 
<dt><code>-d</code> <var>HTTP proxy host:port</var></dt> 
<dd>Specifies HTTP proxy server to connect to for all connections.</dd> 
<dt><code>-e</code> <var>HTTP proxy host:port</var></dt> 
<dd>Specifies HTTP proxy server to connect to for probe connections.</dd> 
<dt><code>-f</code> <var>content-type</var></dt> 
<dd>Specifies the value of Content-Type header.</dd> 
<dt><code>-i</code> <var>seconds</var></dt> 
<dd>Specifies the interval between follow up data for slowrois and Slow POST tests.</dd> 
<dt><code>-k</code> <var>pipeline factor</var></dt> 
<dd>Specifies number of times the resource would be requested per socket in Slow Read test.</dd> 
<dt><code>-l</code> <var>seconds</var></dt> 
<dd>Specifies test duration in seconds.</dd> 
<dt><code>-m</code> <var>accept</var></dt> 
<dd>Specifies the value of Accept header.</dd> 
<dt><code>-n</code> <var>seconds</var></dt> 
<dd>Specifies the interval between read operations for Slow Read test.</dd> 
<dt><code>-o</code> <var>file name</var></dt> 
<dd>Specifies custom file name, effective with -g.</dd> 
<dt><code>-p</code> <var>seconds</var></dt> 
<dd>Specifies the interval to wait for HTTP response on probe connection, before marking the server as DoSed.</dd> 
<dt><code>-r</code> <var>connections per second</var></dt> 
<dd>Specifies the connection rate.</dd> 
<dt><code>-s</code> <var>bytes</var></dt> 
<dd>Specifies the value of Content-Length header for Slow POST test.</dd> 
<dt><code>-t</code> <var>HTTP verb</var></dt> 
<dd>Specifies the verb to use in HTTP request.</dd> 
<dt><code>-u</code> <var>URL</var></dt> 
<dd>Specifies the URL.</dd> 
<dt><code>-v</code> <var>level</var></dt> 
<dd>Specifies the verbosity level of logging.</dd> 
<dt><code>-w</code> <var>bytes</var></dt> 
<dd>Specifies the start of the range the TCP advertised window size would be picked from in Slow Read test.</dd> 
<dt><code>-x</code> <var>bytes</var></dt> 
<dd>Specifies the maximum length of follow up data for slowloris and Slow POST tests.</dd> 
<dt><code>-y</code> <var>bytes</var></dt> 
<dd>Specifies the end of the range the TCP advertised window size would be picked from in Slow Read test.</dd> 
<dt><code>-z</code> <var>bytes</var></dt> 
<dd>Specifies the number of bytes to read from receive buffer with each read() operation.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Start a slowloris test of host.example.com with 1000 connections, statistics goes into my_header_stats, interval between follow up headers is 10 seconds and connection rate is 200 connections per second:</p>

<p><code>$ slowhttptest -c 1000 -H -g -o my_header_stats -i 10 -r 200 -t GET -u https://host.example.com/index.html -x 24 -p 3</code></p>
<p>Start slow POST test of host.example.com with 3000 connections, statistics goes into my_body_stats, interval between follow up headers is 110 seconds, connection rate is 200 connections per second, Content-Length header value is 8192, maximum length of follow up data is random value limited by 10 bytes and probe connections waits 3 seconds for HTTP response before marking server as DoSed:</p>

<p><code>$ slowhttptest -c 3000 -B -g -o my_body_stats -i 110 -r 200 -s 8192 -t FAKEVERB -u http://host.example.com/loginform.html -x 10 -p 3</code></p>
<p>Start Range Header test of host.example.com with 1000 connections, use HEAD verb, and generate HTTP header Range:0-, x-1, x-2, x-3, ... x-y, where x is 10 and y is 3000, connection rate is 500: interval between follow up headers is 10 seconds and connection rate is 200 connections per second:</p>

<p><code>$ slowhttptest -R -u http://host.example.com/ -t HEAD -c 1000 -a 10 -b 3000 -r 500</code></p>
<p>Start Slow Read test of host.example.com with 8000 connections, no statistics is generated, connection rate is 200 connections per second, TCP advertised window size is a random value between 512 and 1024, <code>slowhttptest</code> reads 32 bytes from each connections every 5 seconds, 3 requests are pipelined per each connections, probe connection waits 3 seconds for HTTP response before marking server as DoSed:</p>

<p><code>$ slowhttptest -c 8000 -X -r 200 -w 512 -y 1024 -n 5 -z 32 -k 3 -u https://host.example.com/resources/index.html -p 3</code></p>
<p>Start Slow Read test of host.example.com through HTTP proxy server at 10.10.0.1:8080 with 8000 connections, no statistics is generated, the rest test values are default. <code>slowhttptest</code> most likely would test HTTP proxy server itself, rather than target server, but it all depends on the HTTP proxy server implementation:</p>

<p><code>$ slowhttptest -d 10.10.0.1:8080 -c 8000 -X -u https://host.example.com/resources/index.html</code></p>
<p>Start Slow Read test of host.example.com and direct probe traffic through HTTP proxy server at 10.10.0.1:8080 with 8000 connections, no statistics is generated, the rest test values are default. Specifying another connection channel for probe connections helps to make sure that <code>slowhttptest</code> shows valid statistics for availability of server under test:</p>

<p><code>$ slowhttptest -e 10.10.0.1:8080 -c 8000 -X -u https://host.example.com/resources/index.html</code></p> <h2>AUTHOR</h2>
<p>Sergey Shekyan ⟨shekyan@gmail.com⟩.</p>
<p>Project page ⟨https://github.com/shekyan/slowhttptest/⟩.</p>
