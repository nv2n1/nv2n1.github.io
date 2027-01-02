---
title: "Sisimai::RFC791(3)"
name: "sisimai-rfc791"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sisimai-rfc791/"
description: "Sisimai::RFC791 – IP related class"
---

<p>Sisimai::RFC791 – IP related class</p> <h2>SYNOPSIS</h2>
<pre><code>    use Sisimai::RFC791;
    my $p = Sisimai::RFC791-&gt;find("mx7.example.jp:[192.0.2.27]"); # ["192.0.2.27"]</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Sisimai::RFC791&quot; is a class related to IP</p> <h2>CLASS METHODS</h2> <h3>&quot;<b>is_ipv4address(String)</b>&quot;</h3>
<p>&quot;is_ipv4address&quot; method returns 1 if the argument is an valid IPv4 address.</p>

<pre>    print Sisimai::RFC791-&gt;is_ipv4address(&quot;192.0.2.25&quot;);   # 1
    print Sisimai::RFC791-&gt;is_ipv4address(&quot;123.456.78.9&quot;); # 0
</pre> <h3>&quot;<b>find(String)</b>&quot;</h3>
<p>&quot;find&quot; method return all the IPv4 address found in the given string.</p>

<pre>    my $v = &quot;connection refused from 192.0.2.1, DNSBL returned 127.0.0.2&quot;;
    my $p = Sisimai::RFC791-&gt;find($v); # [&quot;192.0.2.1&quot;, &quot;127.0.0.2&quot;]
</pre> <h2>AUTHOR</h2>
<p>azumakuniyuki</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2024,2026 azumakuniyuki, All rights reserved.</p> <h2>LICENSE</h2>
<p>This software is distributed under The BSD 2-Clause License.</p>
