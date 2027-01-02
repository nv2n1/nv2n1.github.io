---
title: "Parse::Netstat::win32(3)"
name: "parse-netstat-win32"
section: "3"
letter: "p"
url: "/docs/linux/man/3-parse-netstat-win32/"
description: "Parse::Netstat::win32 – Parse the output of Windows \"netstat\" command"
---

<p>Parse::Netstat::win32 – Parse the output of Windows &quot;netstat&quot; command</p> <h2>VERSION</h2>
<p>This document describes version 0.150 of Parse::Netstat::win32 (from Perl distribution Parse-Netstat), released on 2022-12-04.</p> <h2>SYNOPSIS</h2>
<pre><code> use Parse::Netstat qw(parse_netstat);
 my $res = parse_netstat(output=&gt;join("", `netstat -anp`), flavor=&gt;"win32");</code></pre><p>Sample `netstat -anp` output:</p><pre><code> Active Connections
 
   Proto  Local Address          Foreign Address        State           PID
   TCP    0.0.0.0:135            0.0.0.0:0              LISTENING       988
   c:\windows\system32\WS2_32.dll
   C:\WINDOWS\system32\RPCRT4.dll
   c:\windows\system32\rpcss.dll
   C:\WINDOWS\system32\svchost.exe
   -- unknown component(s) --
   [svchost.exe]
 
   TCP    0.0.0.0:445            0.0.0.0:0              LISTENING       4
   [System]
 
   TCP    127.0.0.1:1027         0.0.0.0:0              LISTENING       1244
   [alg.exe]
 
   TCP    192.168.0.104:139      0.0.0.0:0              LISTENING       4
   [System]
 
   UDP    0.0.0.0:1025           *:*                                    1120
   C:\WINDOWS\system32\mswsock.dll
   c:\windows\system32\WS2_32.dll
   c:\windows\system32\DNSAPI.dll
   c:\windows\system32\dnsrslvr.dll
   C:\WINDOWS\system32\RPCRT4.dll
   [svchost.exe]
 
   UDP    0.0.0.0:500            *:*                                    696
   [lsass.exe]</code></pre><p>Sample result:</p><pre><code> [
   200,
   "OK",
   {
     active_conns =&gt; [
       {
         execs =&gt; [
           "c:\\windows\\system32\\WS2_32.dll",
           "C:\\WINDOWS\\system32\\RPCRT4.dll",
           "c:\\windows\\system32\\rpcss.dll",
           "C:\\WINDOWS\\system32\\svchost.exe",
           "[svchost.exe]",
         ],
         foreign_host =&gt; "0.0.0.0",
         foreign_port =&gt; 0,
         local_host =&gt; "0.0.0.0",
         local_port =&gt; 135,
         pid =&gt; 988,
         proto =&gt; "tcp",
         state =&gt; "LISTENING",
       },
       {
         execs =&gt; ["[System]"],
         foreign_host =&gt; "0.0.0.0",
         foreign_port =&gt; 0,
         local_host =&gt; "0.0.0.0",
         local_port =&gt; 445,
         pid =&gt; 4,
         proto =&gt; "tcp",
         state =&gt; "LISTENING",
       },
       {
         execs =&gt; ["[alg.exe]"],
         foreign_host =&gt; "0.0.0.0",
         foreign_port =&gt; 0,
         local_host =&gt; "127.0.0.1",
         local_port =&gt; 1027,
         pid =&gt; 1244,
         proto =&gt; "tcp",
         state =&gt; "LISTENING",
       },
       {
         execs =&gt; ["[System]"],
         foreign_host =&gt; "0.0.0.0",
         foreign_port =&gt; 0,
         local_host =&gt; "192.168.0.104",
         local_port =&gt; 139,
         pid =&gt; 4,
         proto =&gt; "tcp",
         state =&gt; "LISTENING",
       },
       {
         execs =&gt; [
           "C:\\WINDOWS\\system32\\mswsock.dll",
           "c:\\windows\\system32\\WS2_32.dll",
           "c:\\windows\\system32\\DNSAPI.dll",
           "c:\\windows\\system32\\dnsrslvr.dll",
           "C:\\WINDOWS\\system32\\RPCRT4.dll",
           "[svchost.exe]",
         ],
         foreign_host =&gt; "*",
         foreign_port =&gt; "*",
         local_host =&gt; "0.0.0.0",
         local_port =&gt; 1025,
         pid =&gt; 1120,
         proto =&gt; "udp",
       },
       {
         execs =&gt; ["[lsass.exe]"],
         foreign_host =&gt; "*",
         foreign_port =&gt; "*",
         local_host =&gt; "0.0.0.0",
         local_port =&gt; 500,
         pid =&gt; 696,
         proto =&gt; "udp",
       },
     ],
   },
 ]</code></pre><h2>FUNCTIONS</h2> <h3>parse_netstat</h3>
<p>Usage:</p>

<pre> parse_netstat(%args) -&gt; [$status_code, $reason, $payload, \%result_meta]
</pre>
<p>Parse the output of Windows &quot;netstat&quot; command.</p>
<p>Netstat can be called with &quot;-n&quot; (show raw IP addresses and port numbers instead of hostnames or port names) or without. It can be called with &quot;-a&quot; (show all listening and non-listening socket) option or without. And can be called with &quot;-p&quot; (show PID/program names) or without.</p>
<p>This function is not exported by default, but exportable.</p>
<p>Arguments ('*' denotes required arguments):</p>
<ul> <li><b>output</b>* =&gt; <i>str</i> <p>Output of netstat command.</p> </li> <li><b>tcp</b> =&gt; <i>bool</i> (default: 1) <p>Whether to parse TCP (and TCP6) connections.</p> </li> <li><b>udp</b> =&gt; <i>bool</i> (default: 1) <p>Whether to parse UDP (and UDP6) connections.</p> </li>
</ul>
<p>Returns an enveloped result (an array).</p>
<p>First element ($status_code) is an integer containing HTTP-like status code (200 means OK, 4xx caller error, 5xx function error). Second element ($reason) is a string containing error message, or something like &quot;OK&quot; if status is 200. Third element ($payload) is the actual result, but usually not present when enveloped result is an error response ($status_code is not 2xx). Fourth element (%result_meta) is called result metadata and is optional, a hash that contains extra information, much like how HTTP response headers provide additional metadata.</p>
<p>Return value: (any)</p> <h2>HOMEPAGE</h2>
<p>Please visit the project's homepage at &lt;https://metacpan.org/release/Parse-Netstat&gt;.</p> <h2>SOURCE</h2>
<p>Source repository is at &lt;https://github.com/perlancar/perl-Parse-Netstat&gt;.</p> <h2>AUTHOR</h2>
<p>perlancar &lt;perlancar@cpan.org&gt;</p> <h2>CONTRIBUTING</h2>
<p>To contribute, you can send patches by email/via RT, or send pull requests on GitHub.</p>
<p>Most of the time, you don't need to build the distribution yourself. You can simply modify the code, then test via:</p>

<pre> % prove -l
</pre>
<p>If you want to build the distribution (e.g. to try to install it locally on your system), you can install Dist::Zilla, Dist::Zilla::PluginBundle::Author::PERLANCAR, Pod::Weaver::PluginBundle::Author::PERLANCAR, and sometimes one or two other Dist::Zilla- and/or Pod::Weaver plugins. Any additional steps required beyond that are considered a bug and can be reported to me.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022, 2017, 2015, 2014, 2012, 2011 by perlancar &lt;perlancar@cpan.org&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Parse-Netstat&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p>
