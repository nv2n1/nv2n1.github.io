---
title: "Sisimai::RFC1123(3)"
name: "sisimai-rfc1123"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sisimai-rfc1123/"
description: "Sisimai::RFC1123 – Internet hostname related class"
---

<p>Sisimai::RFC1123 – Internet hostname related class</p> <h2>SYNOPSIS</h2>
<pre><code>    use Sisimai::RFC1123;
    print Sisimai::RFC1123-&gt;is_internethost("mx2.example.jp"); # 1
    print Sisimai::RFC1123-&gt;is_internethost("localhost");      # 0</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Sisimai::RFC1123&quot; is a class related to the Internet hosts</p> <h2>CLASS METHODS</h2> <h3>&quot;<b>is_internethost(String)</b>&quot;</h3>
<p>is_internethost() method returns true when the argument is a valid hostname</p>

<pre>    print Sisimai::RFC1123-&gt;is_internethost(&quot;mx2.example.jp&quot;); # 1
    print Sisimai::RFC1123-&gt;is_internethost(&quot;localhost&quot;);      # 0
</pre> <h3>&quot;<b>is_domainliteral(String)</b>&quot;</h3>
<p>is_domainliteral() method returns true when the domain part of the argument begins with &quot;[IPv4:&quot; or &quot;[IPv6:&quot; and is a valid domain literal.</p>

<pre>    print Sisimai::RFC1123-&gt;is_domainliteral(&quot;neko@[IPv4:192.0.2.1]);   # 1
    print Sisimai::RFC1123-&gt;is_domainliteral(&quot;neko@[192.0.2.1]);        # 0
</pre> <h2>AUTHOR</h2>
<p>azumakuniyuki</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2024-2026 azumakuniyuki, All rights reserved.</p> <h2>LICENSE</h2>
<p>This software is distributed under The BSD 2-Clause License.</p>
