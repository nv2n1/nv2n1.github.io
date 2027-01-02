---
title: "Hash::Case::Upper(3)"
name: "hash-case-upper"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hash-case-upper/"
description: "Hash::Case::Upper – native hash with enforced lower cased keys"
---

<p>Hash::Case::Upper – native hash with enforced lower cased keys</p> <h2>INHERITANCE</h2>
<pre> Hash::Case::Upper
   is a Hash::Case
   is a Tie::StdHash
</pre> <h2>SYNOPSIS</h2>
<pre><code>  use Hash::Case::Upper;
  tie my(%uchash), 'Hash::Case::Upper';
  $uchash{StraNGeKeY} = 3;
  print keys %uchash;  # STRANGEKEY</code></pre><h2>DESCRIPTION</h2>
<p>Hash::Case::Upper extends Hash::Case, which lets you play various trics with hash keys. In this implementation, the fake hash is case insensitive and the keys stored in upper-case.</p>
<p>Extends &quot;DESCRIPTION&quot; in Hash::Case.</p> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in Hash::Case.</p> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in Hash::Case.</p>
<dl> 
<dt>tie <b>%hash</b><b></b>, 'Hash::Case::Upper', [$values,] %options</dt> 
<dd>Define %hash to have only upper-cased keys. The hash is initialized with the $values, specified as ARRAY or HASH. Currently, there are no %options defined. Improves base, see &quot;Constructors&quot; in Hash::Case</dd>
</dl> <h3>Hidden object access</h3>
<p>Extends &quot;Hidden object access&quot; in Hash::Case.</p>
<dl> 
<dt>$obj-&gt;<b>addHashData</b>(\%data)</dt> 
<dd>Inherited, see &quot;Hidden object access&quot; in Hash::Case</dd> 
<dt>$obj-&gt;<b>addPairs</b>(@pairs)</dt> 
<dd>Inherited, see &quot;Hidden object access&quot; in Hash::Case</dd> 
<dt>$obj-&gt;<b>setHash</b>(\%data)</dt> 
<dd>Inherited, see &quot;Hidden object access&quot; in Hash::Case</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Hash-Case version 1.07, built on January 26, 2026. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2002-2026 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
