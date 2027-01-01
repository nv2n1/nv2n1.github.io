---
title: "URI::Find::Schemeless(3)"
name: "uri-find-schemeless"
section: "3"
letter: "u"
url: "/docs/linux/man/3-uri-find-schemeless/"
description: "URI::Find::Schemeless – Find schemeless URIs in arbitrary text."
---

<p>URI::Find::Schemeless – Find schemeless URIs in arbitrary text.</p> <h2>SYNOPSIS</h2>
<pre><code>  require URI::Find::Schemeless;
  my $finder = URI::Find::Schemeless-&gt;new(\&amp;callback);
  The rest is the same as URI::Find.</code></pre><h2>DESCRIPTION</h2>
<p>URI::Find finds absolute URIs in plain text with some weak heuristics for finding schemeless URIs. This subclass is for finding things which might be URIs in free text. Things like &quot;www.foo.com&quot; and &quot;lifes.a.bitch.if.you.aint.got.net&quot;.</p>
<p>The heuristics are such that it hopefully finds a minimum of false positives, but there's no easy way for it know if &quot;COMMAND.COM&quot; refers to a web site or a file.</p>
<p><i>top_level_domain_re</i></p>

<pre>  my $tld_re = $self-&gt;top_level_domain_re;
</pre>
<p>Returns the regex for matching top level DNS domains. The regex shouldn't be anchored, it shouldn't do any capturing matches, and it should make itself ignore case.</p> <h2>AUTHOR</h2>
<p>Original code by Roderick Schertler &lt;roderick@argon.org&gt;, adapted by Michael G Schwern &lt;schwern@pobox.com&gt;.</p>
<p>Currently maintained by Roderick Schertler &lt;roderick@argon.org&gt;.</p> <h2>SEE ALSO</h2>
<pre>  L&lt;URI::Find&gt;
</pre>
