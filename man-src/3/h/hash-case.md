---
title: "Hash::Case(3)"
name: "hash-case"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hash-case/"
description: "Hash::Case – base class for hashes with key-casing requirements"
---

<p>Hash::Case – base class for hashes with key-casing requirements</p> <h2>INHERITANCE</h2>
<pre> Hash::Case
   is a Tie::StdHash
 Hash::Case is extended by
   Hash::Case::Lower
   Hash::Case::Preserve
   Hash::Case::Upper
</pre> <h2>SYNOPSIS</h2>
<pre><code>  use Hash::Case::Lower;
  tie my(%lchash), 'Hash::Case::Lower';
  $lchash{StraNGeKeY} = 3;
  print keys %lchash;  # strangekey
  (tied %lchash)-&gt;addPairs(key =&gt; value, ...);
  (tied %lchash)-&gt;addHashData(\%data);
  (tied %lchash)-&gt;setHash(\%replacement);</code></pre><h2>DESCRIPTION</h2>
<p>Hash::Case is the base class for various classes which tie special treatment for the casing of keys. Be aware of the differences in implementation: &quot;Lower&quot; and &quot;Upper&quot; are tied native hashes: these hashes have no need for hidden fields or other assisting data structured. A case &quot;Preserve&quot; hash will actually create three hashes.</p>
<p>The following strategies are implemented:</p>
<ul> <li>Hash::Case::Lower (native hash) <p>Keys are always considered lower case. The internals of this module translate any incoming key to lower case before it is used.</p> </li> <li>Hash::Case::Upper (native hash) <p>Like the ::Lower, but then all keys are always translated into upper case. This module can be of use for some databases, which do translate everything to capitals as well. To avoid confusion, you may want to have you own internal Perl hash do this as well.</p> </li> <li>Hash::Case::Preserve <p>The actual casing is ignored, but not forgotten.</p> </li>
</ul> <h2>METHODS</h2> <h3>Constructors</h3>
<dl> 
<dt>tie <b>%hash</b><b></b>, $class, [$values,] %options</dt> 
<dd>Tie the %hash with the $class (package which extends Hash::Case). The %options differ per implementation: read the manual page for the package you actually use. The optional $values is a reference to an ARRAY (containing key-value PAIRS) or a HASH: they fill-in the initial %hash. <p>» example:</p>  <pre>  my %x;
  tie %x, 'Hash::Case::Lower';
  $x{Upper} = 3;
  print keys %x;       # 'upper'
  my @y = (ABC =&gt; 3, DeF =&gt; 4);
  tie %x, 'Hash::Case::Lower', \@y;
  print keys %x;       # 'abc' 'def'
  my %z = (ABC =&gt; 3, DeF =&gt; 4);
  tie %x, 'Hash::Case::Lower', \%z;
    </pre> </dd>
</dl> <h3>Hidden object access</h3>
<p>Besides all the usual HASH actions which are implemented for the tied %hash, you can also call methods on the tied() object.</p>
<dl> 
<dt>$obj-&gt;<b>addHashData</b>(\%data)</dt> 
<dd>Add the %data to the created tied hash. The existing values in the hash remain, the keys are adapted to the needs of the the casing.</dd> 
<dt>$obj-&gt;<b>addPairs</b>(@pairs)</dt> 
<dd>Specify an even length list of alternating key and value to be stored in the hash.</dd> 
<dt>$obj-&gt;<b>setHash</b>(\%data)</dt> 
<dd>The functionality differs for native and wrapper hashes. For native hashes, this is the same as first clearing the hash, and then a call to <b>addHashData()</b>. Wrapper hashes will use the hash you specify here to store the data, and re-create the mapping hash.</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Hash-Case version 1.07, built on January 26, 2026. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2002-2026 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
