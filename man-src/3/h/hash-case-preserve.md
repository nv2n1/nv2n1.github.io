---
title: "Hash::Case::Preserve(3)"
name: "hash-case-preserve"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hash-case-preserve/"
description: "Hash::Case::Preserve – hash with enforced lower cased keys"
---

<p>Hash::Case::Preserve – hash with enforced lower cased keys</p> <h2>INHERITANCE</h2>
<pre> Hash::Case::Preserve
   is a Hash::Case
   is a Tie::StdHash
</pre> <h2>SYNOPSIS</h2>
<pre><code>  use Hash::Case::Preserve;
  tie my(%cphash), 'Hash::Case::Preserve';
  $cphash{StraNGeKeY} = 3;
  print keys %cphash;         # StraNGeKeY
  print $cphash{strangekey};  # 3
  print $cphash{STRANGEKEY};  # 3</code></pre><h2>DESCRIPTION</h2>
<p>Hash::Case::Preserve extends Hash::Case, which lets you play various trics with hash keys. This extension implements a fake hash which is case-insentive. The keys are administered in the casing as they were used: case-insensitive but case-preserving.</p>
<p>Extends &quot;DESCRIPTION&quot; in Hash::Case.</p> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in Hash::Case.</p> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in Hash::Case.</p>
<dl> 
<dt>tie <b>%hash</b><b></b>, 'Hash::Case::Preserve', [$values,] %options</dt> 
<dd>Define %hash to be case insensitive, but case preserving. The hash is initialized with the $values, specified as ARRAY (passing flat key-value pairs) or HASH. Improves base, see &quot;Constructors&quot; in Hash::Case  <pre> -Option--Default
  keep    'LAST'
    </pre> </dd>
</dl> <dl> 
<dt>keep =&gt; 'FIRST'|'LAST'</dt> 
<dd>Which casing is the preferred casing? The FIRST appearance or the LAST. Only stores will affect the casing, deletes will undo the definition. Defaults to LAST, which is slightly faster.</dd>
</dl>  <h3>Hidden object access</h3>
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
