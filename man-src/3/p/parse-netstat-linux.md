---
title: "Parse::Netstat::linux(3)"
name: "parse-netstat-linux"
section: "3"
letter: "p"
url: "/docs/linux/man/3-parse-netstat-linux/"
description: "Parse::Netstat::linux – Parse the output of Linux \"netstat\" command"
---

<p>Parse::Netstat::linux – Parse the output of Linux &quot;netstat&quot; command</p> <h2>VERSION</h2>
<p>This document describes version 0.150 of Parse::Netstat::linux (from Perl distribution Parse-Netstat), released on 2022-12-04.</p> <h2>SYNOPSIS</h2>
<pre><code> use Parse::Netstat qw(parse_netstat);
 my $res = parse_netstat(output=&gt;join("", `netstat -anp`), flavor=&gt;"linux");</code></pre><p>Sample `netstat -anp` output:</p><pre><code> Active Internet connections (servers and established)
 Proto Recv-Q Send-Q Local Address               Foreign Address             State       PID/Program name
 tcp        0      0 127.0.0.1:1027              0.0.0.0:*                   LISTEN      -
 tcp        0      0 builder.localdomain:1028    *:*                         LISTEN
 tcp        0      0 127.0.0.1:58159             0.0.0.0:*                   LISTEN      -
 tcp        0      0 127.0.0.1:58160             0.0.0.0:*                   LISTEN      -
 tcp        0      0 127.0.0.1:7634              0.0.0.0:*                   LISTEN      -
 tcp        0      0 0.0.0.0:22                  0.0.0.0:*                   LISTEN      -
 tcp        0      0 0.0.0.0:631                 0.0.0.0:*                   LISTEN      -
 tcp        0      0 127.0.0.1:25                0.0.0.0:*                   LISTEN      1234/program with space
 tcp        0      0 192.168.0.103:44922         1.2.3.4:143                 ESTABLISHED 25820/thunderbird-b
 tcp6       0      0 ::1:1028                    :::*                        LISTEN      -
 udp        0      0 0.0.0.0:631                 0.0.0.0:*                               -
 udp        0      0 192.168.0.103:56668         0.0.0.0:*                               -
 udp        0      0 192.168.0.103:52753         0.0.0.0:*                               8888/opera
 udp6       0      0 :::42069                    :::*                                    -
 Active UNIX domain sockets (servers and established)
 Proto RefCnt Flags       Type       State         I-Node PID/Program name    Path
 unix  2      [ ]         DGRAM                    6906   -                   /var/spool/postfix/dev/log
 unix  2      [ ACC ]     STREAM     LISTENING     650654 -                   /tmp/orbit-t1/linc-76ff-0-3fc1dd3f2f2
 unix  2      [ ACC ]     STREAM     LISTENING     1121541 16933/kate 123     /tmp/orbit-s1/linc-4225-0-267d23358095e</code></pre><p>Sample result:</p><pre><code> [
   200,
   "OK",
   {
     active_conns =&gt; [
       {
         foreign_host =&gt; "0.0.0.0",
         foreign_port =&gt; "*",
         local_host =&gt; "127.0.0.1",
         local_port =&gt; 1027,
         proto =&gt; "tcp",
         recvq =&gt; 0,
         sendq =&gt; 0,
         state =&gt; "LISTEN",
       },
       {
         foreign_host =&gt; "*",
         foreign_port =&gt; "*",
         local_host =&gt; "builder.localdomain",
         local_port =&gt; 1028,
         proto =&gt; "tcp",
         recvq =&gt; 0,
         sendq =&gt; 0,
         state =&gt; "LISTEN",
       },
       {
         foreign_host =&gt; "0.0.0.0",
         foreign_port =&gt; "*",
         local_host =&gt; "127.0.0.1",
         local_port =&gt; 58159,
         proto =&gt; "tcp",
         recvq =&gt; 0,
         sendq =&gt; 0,
         state =&gt; "LISTEN",
       },
       {
         foreign_host =&gt; "0.0.0.0",
         foreign_port =&gt; "*",
         local_host =&gt; "127.0.0.1",
         local_port =&gt; 58160,
         proto =&gt; "tcp",
         recvq =&gt; 0,
         sendq =&gt; 0,
         state =&gt; "LISTEN",
       },
       {
         foreign_host =&gt; "0.0.0.0",
         foreign_port =&gt; "*",
         local_host =&gt; "127.0.0.1",
         local_port =&gt; 7634,
         proto =&gt; "tcp",
         recvq =&gt; 0,
         sendq =&gt; 0,
         state =&gt; "LISTEN",
       },
       {
         foreign_host =&gt; "0.0.0.0",
         foreign_port =&gt; "*",
         local_host =&gt; "0.0.0.0",
         local_port =&gt; 22,
         proto =&gt; "tcp",
         recvq =&gt; 0,
         sendq =&gt; 0,
         state =&gt; "LISTEN",
       },
       {
         foreign_host =&gt; "0.0.0.0",
         foreign_port =&gt; "*",
         local_host =&gt; "0.0.0.0",
         local_port =&gt; 631,
         proto =&gt; "tcp",
         recvq =&gt; 0,
         sendq =&gt; 0,
         state =&gt; "LISTEN",
       },
       {
         foreign_host =&gt; "0.0.0.0",
         foreign_port =&gt; "*",
         local_host =&gt; "127.0.0.1",
         local_port =&gt; 25,
         pid =&gt; 1234,
         program =&gt; "program with space",
         proto =&gt; "tcp",
         recvq =&gt; 0,
         sendq =&gt; 0,
         state =&gt; "LISTEN",
       },
       {
         foreign_host =&gt; "1.2.3.4",
         foreign_port =&gt; 143,
         local_host =&gt; "192.168.0.103",
         local_port =&gt; 44922,
         pid =&gt; 25820,
         program =&gt; "thunderbird-b",
         proto =&gt; "tcp",
         recvq =&gt; 0,
         sendq =&gt; 0,
         state =&gt; "ESTABLISHED",
       },
       {
         foreign_host =&gt; "::",
         foreign_port =&gt; "*",
         local_host =&gt; "::1",
         local_port =&gt; 1028,
         proto =&gt; "tcp6",
         recvq =&gt; 0,
         sendq =&gt; 0,
         state =&gt; "LISTEN",
       },
       {
         foreign_host =&gt; "0.0.0.0",
         foreign_port =&gt; "*",
         local_host =&gt; "0.0.0.0",
         local_port =&gt; 631,
         proto =&gt; "udp",
         recvq =&gt; 0,
         sendq =&gt; 0,
         state =&gt; "-",
       },
       {
         foreign_host =&gt; "0.0.0.0",
         foreign_port =&gt; "*",
         local_host =&gt; "192.168.0.103",
         local_port =&gt; 56668,
         proto =&gt; "udp",
         recvq =&gt; 0,
         sendq =&gt; 0,
         state =&gt; "-",
       },
       {
         foreign_host =&gt; "0.0.0.0",
         foreign_port =&gt; "*",
         local_host =&gt; "192.168.0.103",
         local_port =&gt; 52753,
         proto =&gt; "udp",
         recvq =&gt; 0,
         sendq =&gt; 0,
         state =&gt; "8888/opera",
       },
       {
         foreign_host =&gt; "::",
         foreign_port =&gt; "*",
         local_host =&gt; "::",
         local_port =&gt; 42069,
         proto =&gt; "udp6",
         recvq =&gt; 0,
         sendq =&gt; 0,
         state =&gt; "-",
       },
       {
         flags  =&gt; "",
         inode  =&gt; 6906,
         path   =&gt; "/var/spool/postfix/dev/log",
         proto  =&gt; "unix",
         refcnt =&gt; 2,
         state  =&gt; " ",
         type   =&gt; "DGRAM",
       },
       {
         flags  =&gt; "ACC",
         inode  =&gt; 650654,
         path   =&gt; "/tmp/orbit-t1/linc-76ff-0-3fc1dd3f2f2",
         proto  =&gt; "unix",
         refcnt =&gt; 2,
         state  =&gt; "LISTENING",
         type   =&gt; "STREAM",
       },
       {
         flags   =&gt; "ACC",
         inode   =&gt; 1121541,
         path    =&gt; "123     /tmp/orbit-s1/linc-4225-0-267d23358095e",
         pid     =&gt; 16933,
         program =&gt; "kate",
         proto   =&gt; "unix",
         refcnt  =&gt; 2,
         state   =&gt; "LISTENING",
         type    =&gt; "STREAM",
       },
     ],
   },
 ]</code></pre><h2>FUNCTIONS</h2> <h3>parse_netstat</h3>
<p>Usage:</p>

<pre> parse_netstat(%args) -&gt; [$status_code, $reason, $payload, \%result_meta]
</pre>
<p>Parse the output of Linux &quot;netstat&quot; command.</p>
<p>Netstat can be called with &quot;-n&quot; (show raw IP addresses and port numbers instead of hostnames or port names) or without. It can be called with &quot;-a&quot; (show all listening and non-listening socket) option or without. And can be called with &quot;-p&quot; (show PID/program names) or without.</p>
<p>This function is not exported by default, but exportable.</p>
<p>Arguments ('*' denotes required arguments):</p>
<ul> <li><b>output</b>* =&gt; <i>str</i> <p>Output of netstat command.</p> </li> <li><b>tcp</b> =&gt; <i>bool</i> (default: 1) <p>Whether to parse TCP (and TCP6) connections.</p> </li> <li><b>udp</b> =&gt; <i>bool</i> (default: 1) <p>Whether to parse UDP (and UDP6) connections.</p> </li> <li><b>unix</b> =&gt; <i>bool</i> (default: 1) <p>Whether to parse Unix socket connections.</p> </li>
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
