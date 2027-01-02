---
title: "LaTeXML::Util::WWW(3)"
name: "latexml-util-www"
section: "3"
letter: "l"
url: "/docs/linux/man/3-latexml-util-www/"
description: "\"LaTeXML::Util::WWW\" – auxiliaries for web-scalability of LaTeXML's IO"
---

<p>&quot;LaTeXML::Util::WWW&quot; – auxiliaries for web-scalability of LaTeXML's IO</p> <h2>SYNOPSIS</h2>
<pre><code>    my $response = auth_get($url,$authlist);</code></pre><h2>DESCRIPTION</h2>
<p>Utilities for enabling general interaction with the World Wide Web in LaTeXML's Input/Output.</p>
<p>Still in development, more functionality is expected at a later stage.</p> <h3>METHODS</h3>
<dl> 
<dt>&quot;my $response = auth_get($url,$authlist);&quot;</dt> 
<dd>Given an authentication list, attempts a get request on a given URL ($url) and returns the $response. <p>If no authentication is possible automatically, the routine prompts the user for credentials.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Deyan Ginev &lt;d.ginev@jacobs-university.de&gt;</p> <h2>COPYRIGHT</h2>
<p>Public domain software, produced as part of work done by the United States Government &amp; not subject to copyright in the US.</p>
