---
title: "clfsplit(1)"
name: "clfsplit"
section: "1"
letter: "c"
url: "/docs/linux/man/1-clfsplit/"
description: "clfsplit – split Common-Log Format web logs based on IP address"
---

<p>clfsplit – split Common-Log Format web logs based on IP address</p>
 <h2>SYNOPSIS</h2>
<pre><code>clfsplit [--help] [-i input] -d defaultfile -f file -s spec [-f file -s spec]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>clfsplit</b> will split up large CLF format web logs based on IP address. This is for creating separate log analysis passes for internal and external users of web pages.</p>
 <h2>OVERVIEW</h2>
<p>The <b>defaultfile</b> parameter specifies where data goes if it doesn't match any of the IP ranges. This could be /dev/null depending on your aims.</p>
<p>The <b>-i input</b> parameter gives the file to take input from (default standard input).</p>
<p>The <b>-f file</b> parameter must be given before the list of IP addresses.</p>
<p>The <b>spec</b> parameter is the IP addresses that go to the file in question. It is of the form <b>start[-end][:start[-end]]</b> where start and end specify the start and ends of ranges of IPs. Also the <b>CIDR</b> notation can be used or a single IP address. If there is a large number of IP ranges then a file name can be given which contains a set of IP ranges, one range per line.</p>
 <h2>EXIT STATUS</h2>
<p><b>0</b> No errors</p>
<p><b>1</b> Bad parameters</p>
<p><b>2</b> Can't open input</p>
<p><b>3</b> Can't open/write to output file</p>
<p><b>4</b> Can't open and read from spec file</p> <h2>AUTHOR</h2>
<p>This program, its manual page, and the Debian package were written by Russell Coker &lt;russell@coker.com.au&gt;.</p>
 <h2>SEE ALSO</h2>
<p><b>clfmerge</b>(1),<b>clfdomainsplit</b>(1)</p>
