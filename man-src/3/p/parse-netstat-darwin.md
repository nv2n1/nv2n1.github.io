---
title: "Parse::Netstat::darwin(3)"
name: "parse-netstat-darwin"
section: "3"
letter: "p"
url: "/docs/linux/man/3-parse-netstat-darwin/"
description: "Parse::Netstat::darwin – Parse the output of Mac OS X \"netstat\" command"
---

<p>Parse::Netstat::darwin – Parse the output of Mac OS X &quot;netstat&quot; command</p> <h2>VERSION</h2>
<p>This document describes version 0.150 of Parse::Netstat::darwin (from Perl distribution Parse-Netstat), released on 2022-12-04.</p> <h2>SYNOPSIS</h2>
<pre><code> use Parse::Netstat qw(parse_netstat);
 my $res = parse_netstat(output=&gt;join("", `netstat -an`), flavor=&gt;"darwin");</code></pre><p>Sample `netstat -an` output:</p><pre><code> Active Internet connections (including servers)
 Proto Recv-Q Send-Q  Local Address          Foreign Address        (state)
 tcp4       0      0  10.8.0.6.54433         1.2.3.4.443            ESTABLISHED
 tcp46      0      0  *.80                   *.*                    LISTEN
 tcp6       0      0  *.88                   *.*                    LISTEN
 udp4       0      0  *.*                    *.*
 udp6       0      0  *.52919                *.*
 udp46      0      0  *.*                    *.*
 Active Multipath Internet connections
 Proto/ID  Flags      Local Address          Foreign Address        (state)
 Active LOCAL (UNIX) domain sockets
 Address          Type   Recv-Q Send-Q            Inode             Conn             Refs          Nextref Addr
 4f1eb4c58685585f stream      0      0                0 4f1eb4c5868572ef                0                0 /var/run/mDNSResponder
 4f1eb4c5868572ef stream      0      0                0 4f1eb4c58685585f                0                0
 4f1eb4c578f0c92f stream      0      0                0 4f1eb4c578f0c2ef                0                0
 4f1eb4c58bd4e227 stream      0      0 4f1eb4c5891011b7                0                0                0 /var/run/vmnat.40388
 Registered kernel control modules
 id       flags    pcbcount rcvbuf   sndbuf   name
        1        9        0   131072   131072 com.apple.flow-divert
        2        1        1    16384     2048 com.apple.nke.sockwall
        3        9        0   524288   524288 com.apple.content-filter
        4        9        0     8192     2048 com.apple.packet-mangler
        5        1        3    65536    65536 com.apple.net.necp_control
        6        1       10    65536    65536 com.apple.net.netagent
        7        9        5   524288   524288 com.apple.net.utun_control
        8        1        0    65536    65536 com.apple.net.ipsec_control
        9        0       39     8192     2048 com.apple.netsrc
        a       18        4     8192     2048 com.apple.network.statistics
        b        5        0     8192     2048 com.apple.network.tcp_ccdebug
        c        1        1     8192     2048 com.apple.network.advisory
        d        1        1     8192     2048 com.vmware.kext.vmci
        e        1        9   229376   229376 com.vmware.kext.vmnet
        f        1      168     8192     2048 com.vmware.kext.vmx86
 Active kernel event sockets
 Proto Recv-Q Send-Q vendor  class subcla
 kevt       0      0      1      1     11
 kevt       0      0      1      1      7
 kevt       0      0      1      1      1
 kevt       0      0      1      4      0
 kevt       0      0      1      6      1
 kevt       0      0      1      6      1
 kevt       0      0      1      1      2
 kevt       0      0      1      6      1
 kevt       0      0      1      6      1
 kevt       0      0      1      1     10
 kevt       0      0   1001      5     11
 kevt       0      0      1      6      1
 kevt       0      0      1      6      1
 kevt       0      0      1      6      1
 kevt       0      0      1      6      1
 kevt       0      0      1      6      1
 kevt       0      0      1      6      1
 kevt       0      0      1      1      2
 kevt       0      0      1      1      2
 kevt       0      0      1      6      1
 kevt       0      0      1      1      0
 Active kernel control sockets
 Proto Recv-Q Send-Q   unit     id name
 kctl       0      0      1      2 com.apple.nke.sockwall
 kctl       0      0      1      5 com.apple.net.necp_control
 kctl       0      0      2      5 com.apple.net.necp_control
 kctl       0      0      3      5 com.apple.net.necp_control
 kctl       0      0      1      6 com.apple.net.netagent
 kctl       0      0      2      6 com.apple.net.netagent
 kctl       0      0      3      6 com.apple.net.netagent
 kctl       0      0      4      6 com.apple.net.netagent
 kctl       0      0      5      6 com.apple.net.netagent
 kctl       0      0      6      6 com.apple.net.netagent
 kctl       0      0      7      6 com.apple.net.netagent
 kctl       0      0      8      6 com.apple.net.netagent
 kctl       0      0     10      6 com.apple.net.netagent
 kctl       0      0     11      6 com.apple.net.netagent
 kctl       0      0      1      7 com.apple.net.utun_control
 kctl       0      0      2      7 com.apple.net.utun_control
 kctl       0      0      3      7 com.apple.net.utun_control
 kctl       0      0      4      7 com.apple.net.utun_control
 kctl       0      0      5      7 com.apple.net.utun_control
 kctl       0      0      1      9 com.apple.netsrc
 kctl       0      0      2      9 com.apple.netsrc
 kctl       0      0      3      9 com.apple.netsrc
 kctl       0      0      4      9 com.apple.netsrc
 kctl       0      0      5      9 com.apple.netsrc
 kctl       0      0      6      9 com.apple.netsrc
 kctl       0      0      7      9 com.apple.netsrc
 kctl       0      0      9      9 com.apple.netsrc
 kctl       0      0     10      9 com.apple.netsrc
 kctl       0      0     11      9 com.apple.netsrc
 kctl       0      0     12      9 com.apple.netsrc
 kctl       0      0     13      9 com.apple.netsrc
 kctl       0      0     14      9 com.apple.netsrc
 kctl       0      0     15      9 com.apple.netsrc
 kctl       0      0     16      9 com.apple.netsrc
 kctl       0      0     17      9 com.apple.netsrc
 kctl       0      0     18      9 com.apple.netsrc
 kctl       0      0     19      9 com.apple.netsrc
 kctl       0      0     20      9 com.apple.netsrc
 kctl       0      0     21      9 com.apple.netsrc
 kctl       0      0     22      9 com.apple.netsrc
 kctl       0      0     23      9 com.apple.netsrc
 kctl       0      0     24      9 com.apple.netsrc
 kctl       0      0     25      9 com.apple.netsrc
 kctl       0      0     26      9 com.apple.netsrc
 kctl       0      0     27      9 com.apple.netsrc
 kctl       0      0     28      9 com.apple.netsrc
 kctl       0      0     29      9 com.apple.netsrc
 kctl       0      0     30      9 com.apple.netsrc
 kctl       0      0     31      9 com.apple.netsrc
 kctl       0      0     32      9 com.apple.netsrc
 kctl       0      0     33      9 com.apple.netsrc
 kctl       0      0     34      9 com.apple.netsrc
 kctl       0      0     35      9 com.apple.netsrc
 kctl       0      0     36      9 com.apple.netsrc
 kctl       0      0     38      9 com.apple.netsrc
 kctl       0      0     41      9 com.apple.netsrc
 kctl       0      0     43      9 com.apple.netsrc
 kctl       0      0     44      9 com.apple.netsrc
 kctl       0      0      1     10 com.apple.network.statistics
 kctl       0      0      2     10 com.apple.network.statistics
 kctl       0      0      3     10 com.apple.network.statistics
 kctl       0      0      4     10 com.apple.network.statistics
 kctl       0      0      1     12 com.apple.network.advisory
 kctl       0      0      1     13 com.vmware.kext.vmci
 kctl       0      0      1     14 com.vmware.kext.vmnet
 kctl       0      0      2     14 com.vmware.kext.vmnet
 kctl       0      0      3     14 com.vmware.kext.vmnet
 kctl       0      0      4     14 com.vmware.kext.vmnet
 kctl       0      0      5     14 com.vmware.kext.vmnet
 kctl       0      0      6     14 com.vmware.kext.vmnet
 kctl       0      0      7     14 com.vmware.kext.vmnet
 kctl       0      0      8     14 com.vmware.kext.vmnet
 kctl       0      0      9     14 com.vmware.kext.vmnet
 kctl       0      0      1     15 com.vmware.kext.vmx86</code></pre><p>Sample result:</p><pre><code> [
   200,
   "OK",
   {
     active_conns =&gt; [
       {
         foreign_host =&gt; "1.2.3.4",
         foreign_port =&gt; 443,
         local_host =&gt; "10.8.0.6",
         local_port =&gt; 54433,
         proto =&gt; "tcp4",
         recvq =&gt; 0,
         sendq =&gt; 0,
         state =&gt; "ESTABLISHED",
       },
       {
         foreign_host =&gt; "*",
         foreign_port =&gt; "*",
         local_host =&gt; "*",
         local_port =&gt; 80,
         proto =&gt; "tcp46",
         recvq =&gt; 0,
         sendq =&gt; 0,
         state =&gt; "LISTEN",
       },
       {
         foreign_host =&gt; "*",
         foreign_port =&gt; "*",
         local_host =&gt; "*",
         local_port =&gt; 88,
         proto =&gt; "tcp6",
         recvq =&gt; 0,
         sendq =&gt; 0,
         state =&gt; "LISTEN",
       },
       {
         foreign_host =&gt; "*",
         foreign_port =&gt; "*",
         local_host =&gt; "*",
         local_port =&gt; "*",
         proto =&gt; "udp4",
         recvq =&gt; 0,
         sendq =&gt; 0,
       },
       {
         foreign_host =&gt; "*",
         foreign_port =&gt; "*",
         local_host =&gt; "*",
         local_port =&gt; 52919,
         proto =&gt; "udp6",
         recvq =&gt; 0,
         sendq =&gt; 0,
       },
       {
         foreign_host =&gt; "*",
         foreign_port =&gt; "*",
         local_host =&gt; "*",
         local_port =&gt; "*",
         proto =&gt; "udp46",
         recvq =&gt; 0,
         sendq =&gt; 0,
       },
       {},
       {},
       {
         addr    =&gt; "/var/run/mDNSResponder",
         address =&gt; "4f1eb4c58685585f",
         conn    =&gt; "4f1eb4c5868572ef",
         inode   =&gt; 0,
         nextref =&gt; 0,
         proto   =&gt; "unix",
         recvq   =&gt; 0,
         refs    =&gt; 0,
         sendq   =&gt; 0,
         type    =&gt; "stream",
       },
       {
         address =&gt; "4f1eb4c5868572ef",
         conn    =&gt; "4f1eb4c58685585f",
         inode   =&gt; 0,
         nextref =&gt; 0,
         proto   =&gt; "unix",
         recvq   =&gt; 0,
         refs    =&gt; 0,
         sendq   =&gt; 0,
         type    =&gt; "stream",
       },
       {
         address =&gt; "4f1eb4c578f0c92f",
         conn    =&gt; "4f1eb4c578f0c2ef",
         inode   =&gt; 0,
         nextref =&gt; 0,
         proto   =&gt; "unix",
         recvq   =&gt; 0,
         refs    =&gt; 0,
         sendq   =&gt; 0,
         type    =&gt; "stream",
       },
       {
         addr    =&gt; "/var/run/vmnat.40388",
         address =&gt; "4f1eb4c58bd4e227",
         conn    =&gt; 0,
         inode   =&gt; "4f1eb4c5891011b7",
         nextref =&gt; 0,
         proto   =&gt; "unix",
         recvq   =&gt; 0,
         refs    =&gt; 0,
         sendq   =&gt; 0,
         type    =&gt; "stream",
       },
       {},
     ],
   },
 ]</code></pre><h2>FUNCTIONS</h2> <h3>parse_netstat</h3>
<p>Usage:</p>

<pre> parse_netstat(%args) -&gt; [$status_code, $reason, $payload, \%result_meta]
</pre>
<p>Parse the output of Mac OS X &quot;netstat&quot; command.</p>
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
