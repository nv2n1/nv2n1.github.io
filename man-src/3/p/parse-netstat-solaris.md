---
title: "Parse::Netstat::solaris(3)"
name: "parse-netstat-solaris"
section: "3"
letter: "p"
url: "/docs/linux/man/3-parse-netstat-solaris/"
description: "Parse::Netstat::solaris – Parse the output of Solaris \"netstat\" command"
---

<p>Parse::Netstat::solaris – Parse the output of Solaris &quot;netstat&quot; command</p> <h2>VERSION</h2>
<p>This document describes version 0.150 of Parse::Netstat::solaris (from Perl distribution Parse-Netstat), released on 2022-12-04.</p> <h2>SYNOPSIS</h2>
<pre><code> use Parse::Netstat qw(parse_netstat);
 my $res = parse_netstat(output=&gt;join("", `netstat -n`), flavor=&gt;"solaris");</code></pre><p>Sample `netstat -n` output:</p><pre><code> UDP: IPv4
    Local Address        Remote Address      State
 -------------------- -------------------- ----------
 8.8.17.4.15934   8.8.7.7.53       Connected
 127.0.0.1.32859      127.0.0.1.514        Connected
 127.0.0.1.32860      127.0.0.1.514        Connected
 
 TCP: IPv4
    Local Address        Remote Address    Swind Send-Q Rwind Recv-Q    State
 -------------------- -------------------- ----- ------ ----- ------ -----------
 8.8.17.4.1337    8.8.213.120.65472 262140      0 1049920      0 ESTABLISHED
 8.8.17.4.44306   8.8.17.4.111     57304      0 1055220      0 TIME_WAIT
 8.8.17.4.44064   8.8.17.4.32774   57260      0 1055220      0 TIME_WAIT
 8.8.17.4.44308   8.8.17.4.32774   57260      0 1055220      0 TIME_WAIT
 8.8.17.4.44066   8.8.17.4.111     57304      0 1055220      0 TIME_WAIT
 8.8.17.4.44310   8.8.17.4.111     57304      0 1055220      0 TIME_WAIT
 
 Active UNIX domain sockets
 Address  Type          Vnode     Conn  Local Addr      Remote Addr
 30258256428 stream-ord 00000000 00000000                               
 30575aa2b38 stream-ord 00000000 00000000                               
 305744acaf8 stream-ord 00000000 00000000                               
 30575aa3b88 stream-ord 00000000 00000000                               
 3013c427d68 stream-ord 00000000 00000000                               
 303b66230f8 stream-ord 00000000 00000000                               
 3042fbbb228 stream-ord 30b59894f40 00000000 /tmp/ssh-MyY25402/agent.25402                
 30186d43d70 stream-ord 00000000 00000000                               
 303e8e332f8 stream-ord 00000000 00000000                               
 3049e75ece0 stream-ord 302d8344500 00000000 /var/tmp/amavisd-new/abgeber/amavisd.sock                
 3049e75f250 stream-ord 00000000 00000000</code></pre><p>Sample result:</p><pre><code> [
   200,
   "OK",
   {
     active_conns =&gt; [
       {},
       {
         foreign_host =&gt; "8.8.7.7",
         foreign_port =&gt; 53,
         local_host =&gt; "8.8.17.4",
         local_port =&gt; 15934,
         proto =&gt; "udp4",
         state =&gt; "Connected",
       },
       {
         foreign_host =&gt; "127.0.0.1",
         foreign_port =&gt; 514,
         local_host =&gt; "127.0.0.1",
         local_port =&gt; 32859,
         proto =&gt; "udp4",
         state =&gt; "Connected",
       },
       {
         foreign_host =&gt; "127.0.0.1",
         foreign_port =&gt; 514,
         local_host =&gt; "127.0.0.1",
         local_port =&gt; 32860,
         proto =&gt; "udp4",
         state =&gt; "Connected",
       },
       {},
       {
         foreign_host =&gt; "8.8.213.120",
         foreign_port =&gt; 65472,
         local_host =&gt; "8.8.17.4",
         local_port =&gt; 1337,
         proto =&gt; "tcp4",
         recvq =&gt; 0,
         rwind =&gt; 1049920,
         sendq =&gt; 0,
         state =&gt; "ESTABLISHED",
         swind =&gt; 262140,
       },
       {
         foreign_host =&gt; "8.8.17.4",
         foreign_port =&gt; 111,
         local_host =&gt; "8.8.17.4",
         local_port =&gt; 44306,
         proto =&gt; "tcp4",
         recvq =&gt; 0,
         rwind =&gt; 1055220,
         sendq =&gt; 0,
         state =&gt; "TIME_WAIT",
         swind =&gt; 57304,
       },
       {
         foreign_host =&gt; "8.8.17.4",
         foreign_port =&gt; 32774,
         local_host =&gt; "8.8.17.4",
         local_port =&gt; 44064,
         proto =&gt; "tcp4",
         recvq =&gt; 0,
         rwind =&gt; 1055220,
         sendq =&gt; 0,
         state =&gt; "TIME_WAIT",
         swind =&gt; 57260,
       },
       {
         foreign_host =&gt; "8.8.17.4",
         foreign_port =&gt; 32774,
         local_host =&gt; "8.8.17.4",
         local_port =&gt; 44308,
         proto =&gt; "tcp4",
         recvq =&gt; 0,
         rwind =&gt; 1055220,
         sendq =&gt; 0,
         state =&gt; "TIME_WAIT",
         swind =&gt; 57260,
       },
       {
         foreign_host =&gt; "8.8.17.4",
         foreign_port =&gt; 111,
         local_host =&gt; "8.8.17.4",
         local_port =&gt; 44066,
         proto =&gt; "tcp4",
         recvq =&gt; 0,
         rwind =&gt; 1055220,
         sendq =&gt; 0,
         state =&gt; "TIME_WAIT",
         swind =&gt; 57304,
       },
       {
         foreign_host =&gt; "8.8.17.4",
         foreign_port =&gt; 111,
         local_host =&gt; "8.8.17.4",
         local_port =&gt; 44310,
         proto =&gt; "tcp4",
         recvq =&gt; 0,
         rwind =&gt; 1055220,
         sendq =&gt; 0,
         state =&gt; "TIME_WAIT",
         swind =&gt; 57304,
       },
       {},
       {
         address =&gt; 30258256428,
         conn    =&gt; "00000000",
         proto   =&gt; "unix",
         type    =&gt; "stream-ord",
         vnode   =&gt; "00000000",
       },
       {
         address =&gt; "30575aa2b38",
         conn    =&gt; "00000000",
         proto   =&gt; "unix",
         type    =&gt; "stream-ord",
         vnode   =&gt; "00000000",
       },
       {
         address =&gt; "305744acaf8",
         conn    =&gt; "00000000",
         proto   =&gt; "unix",
         type    =&gt; "stream-ord",
         vnode   =&gt; "00000000",
       },
       {
         address =&gt; "30575aa3b88",
         conn    =&gt; "00000000",
         proto   =&gt; "unix",
         type    =&gt; "stream-ord",
         vnode   =&gt; "00000000",
       },
       {
         address =&gt; "3013c427d68",
         conn    =&gt; "00000000",
         proto   =&gt; "unix",
         type    =&gt; "stream-ord",
         vnode   =&gt; "00000000",
       },
       {
         address =&gt; "303b66230f8",
         conn    =&gt; "00000000",
         proto   =&gt; "unix",
         type    =&gt; "stream-ord",
         vnode   =&gt; "00000000",
       },
       {
         address    =&gt; "3042fbbb228",
         conn       =&gt; "00000000",
         local_addr =&gt; "/tmp/ssh-MyY25402/agent.25402",
         proto      =&gt; "unix",
         type       =&gt; "stream-ord",
         vnode      =&gt; "30b59894f40",
       },
       {
         address =&gt; "30186d43d70",
         conn    =&gt; "00000000",
         proto   =&gt; "unix",
         type    =&gt; "stream-ord",
         vnode   =&gt; "00000000",
       },
       {
         address =&gt; "303e8e332f8",
         conn    =&gt; "00000000",
         proto   =&gt; "unix",
         type    =&gt; "stream-ord",
         vnode   =&gt; "00000000",
       },
       {
         address    =&gt; "3049e75ece0",
         conn       =&gt; "00000000",
         local_addr =&gt; "/var/tmp/amavisd-new/abgeber/amavisd.sock",
         proto      =&gt; "unix",
         type       =&gt; "stream-ord",
         vnode      =&gt; "302d8344500",
       },
       {
         address =&gt; "3049e75f250",
         conn    =&gt; "00000000",
         proto   =&gt; "unix",
         type    =&gt; "stream-ord",
         vnode   =&gt; "00000000",
       },
     ],
   },
 ]</code></pre><h2>FUNCTIONS</h2> <h3>parse_netstat</h3>
<p>Usage:</p>

<pre> parse_netstat(%args) -&gt; [$status_code, $reason, $payload, \%result_meta]
</pre>
<p>Parse the output of Solaris &quot;netstat&quot; command.</p>
<p>Netstat can be called with &quot;-n&quot; (show raw IP addresses and port numbers instead of hostnames or port names) or without. It can be called with &quot;-a&quot; (show all listening and non-listening socket) option or without.</p>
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
