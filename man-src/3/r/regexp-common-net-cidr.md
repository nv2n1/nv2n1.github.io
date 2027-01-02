---
title: "Regexp::Common::net::CIDR(3)"
name: "regexp-common-net-cidr"
section: "3"
letter: "r"
url: "/docs/linux/man/3-regexp-common-net-cidr/"
description: "Regexp::Common::net::CIDR – provide patterns for CIDR blocks."
---

<p>Regexp::Common::net::CIDR -- provide patterns for CIDR blocks.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Regexp::Common ();
    use Regexp::Common::net::CIDR ();
    while (&lt;&gt;) {
        /$RE{net}{CIDR}{IPv4}/ and print "Contains a CIDR.\n";
    }</code></pre><h2>DESCRIPTION</h2>
<p>Patterns for CIDR blocks. Now only next IPv4 formats are supported:</p>

<pre>  xxx.xxx/xx
  xxx.xxx.xxx/xx
  xxx.xxx.xxx.xxx/xx
</pre>
<p>With {-keep} stores address in $1 and number of bits in $2.</p> <h2>INSTALLATION</h2>
<pre>  perl Makefile.PL
  make
  make install
</pre> <h2>CAVEATS</h2>
<p>As Regexp::Common doesn't work well with extensions named &quot;Regexp::Common::xxx::yyy&quot; you have to load this extension yourself with &quot;use&quot; or &quot;require&quot;.</p> <h2>AUTHOR</h2>
<p>Ruslan U. Zakirov &lt;ruz@bestpractical.com&gt;</p>
