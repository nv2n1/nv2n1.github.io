---
title: "IRI(3)"
name: "iri"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iri/"
description: "IRI – Internationalized Resource Identifiers"
---

<p>IRI – Internationalized Resource Identifiers</p> <h2>VERSION</h2>
<p>This document describes IRI version 0.014</p> <h2>SYNOPSIS</h2>
<pre><code>  use IRI;
  
  my $i = IRI-&gt;new(value =&gt; 'https://example.org:80/index#frag');
  say $i-&gt;scheme; # 'https'
  say $i-&gt;path; # '/index'
  my $base = IRI-&gt;new(value =&gt; "http://www.hestebedg\x{e5}rd.dk/");
  my $i = IRI-&gt;new(value =&gt; '#frag', base =&gt; $base);
  say $i-&gt;abs; # 'http://www.hestebedgård.dk/#frag'
  # Defer parsing of the IRI until necessary
  my $i = IRI-&gt;new(value =&gt; "http://www.hestebedg\x{e5}rd.dk/", lazy =&gt; 1);
  say $i-&gt;path; # path is parsed here</code></pre><h2>DESCRIPTION</h2>
<p>The IRI module provides an object representation for Internationalized Resource Identifiers (IRIs) as defined by RFC 3987 &lt;http://www.ietf.org/rfc/rfc3987.txt&gt; and supports their parsing, serializing, and base resolution.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt>&quot;lazy&quot;</dt> 
<dd>A boolean value indicating whether the IRI should be parsed (and validated) during object construction (false), or parsed only when an IRI component is accessed (true). If no components are ever needed (e.g. an IRI is constructed with a &quot;value&quot; and &quot;value&quot; is the only accessor ever called), no parsing will take place.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>&quot;as_string&quot;</dt> 
<dd>Returns the absolute IRI string resolved against the base IRI, if present; the relative IRI string otherwise.</dd> 
<dt>&quot;abs&quot;</dt> 
<dd>Returns the absolute IRI string (resolved against the base IRI if present).</dd> 
<dt>&quot;scheme&quot;</dt> 
 
<dt>&quot;host&quot;</dt> 
 
<dt>&quot;port&quot;</dt> 
 
<dt>&quot;user&quot;</dt> 
 
<dt>&quot;path&quot;</dt> 
 
<dt>&quot;fragment&quot;</dt> 
 
<dt>&quot;query&quot;</dt> 
<dd>Returns the respective component of the parsed IRI.</dd> 
<dt>&quot;rel ( $base )&quot;</dt> 
<dd>Returns a new relative IRI object which, when resolved against the $base IRI, is equal to this IRI.</dd> 
<dt>&quot;query_form&quot;</dt> 
<dd>Returns a HASH of key-value mappings for the unencoded, parsed query form data.</dd> 
<dt>&quot;set_query_param ( $key =&gt; $value )&quot;</dt> 
<dd>sets the respective query form value and returns a new IRI object.</dd>
</dl> <h2>SEE ALSO</h2>
<p>&lt;http://www.ietf.org/rfc/rfc3987.txt&gt;</p> <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2014--2024 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
