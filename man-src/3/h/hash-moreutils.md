---
title: "Hash::MoreUtils(3)"
name: "hash-moreutils"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hash-moreutils/"
description: "Hash::MoreUtils – Provide the stuff missing in Hash::Util"
---

<p>Hash::MoreUtils – Provide the stuff missing in Hash::Util</p> <h2>SYNOPSIS</h2>
<pre><code>  use Hash::MoreUtils qw(:all);
  
  my %h = (foo =&gt; "bar", FOO =&gt; "BAR", true =&gt; 1, false =&gt; 0);
  my %s = slice \%h, qw(true false); # (true =&gt; 1, false =&gt; 0)
  my %f = slice_false \%h; # (false =&gt; 0)
  my %u = slice_grep { $_ =~ m/^[A-Z]/ }, \%h; # (FOO =&gt; "BAR")
  
  my %r = safe_reverse \%h; # (bar =&gt; "foo", BAR =&gt; "FOO", 0 =&gt; "false", 1 =&gt; "true")</code></pre><h2>DESCRIPTION</h2>
<p>Similar to List::MoreUtils, &quot;Hash::MoreUtils&quot; contains trivial but commonly-used functionality for hashes. The primary focus for the moment is providing a common API - speeding up by XS is far away at the moment.</p> <h2>FUNCTIONS</h2> <h3>&quot;slice&quot; HASHREF[, LIST]</h3>
<p>Returns a hash containing the (key, value) pair for every key in LIST.</p>
<p>If no &quot;LIST&quot; is given, all keys are assumed as &quot;LIST&quot;.</p> <h3>&quot;slice_def&quot; HASHREF[, LIST]</h3>
<p>As &quot;slice&quot;, but only includes keys whose values are defined.</p>
<p>If no &quot;LIST&quot; is given, all keys are assumed as &quot;LIST&quot;.</p> <h3>&quot;slice_exists&quot; HASHREF[, LIST]</h3>
<p>As &quot;slice&quot; but only includes keys which exist in the hashref.</p>
<p>If no &quot;LIST&quot; is given, all keys are assumed as &quot;LIST&quot;.</p> <h3>&quot;slice_without&quot; HASHREF[, LIST ]</h3>
<p>As &quot;slice&quot; but without any (key/value) pair whose key is in LIST.</p>
<p>If no &quot;LIST&quot; is given, in opposite to slice an empty list is assumed, thus nothing will be deleted.</p> <h3>&quot;slice_missing&quot; HASHREF[, LIST]</h3>
<p>Returns a HASH containing the (key =&gt; undef) pair for every &quot;LIST&quot; element (as key) that does not exist hashref.</p>
<p>If no &quot;LIST&quot; is given there are obviously no non-existent keys in &quot;HASHREF&quot; so the returned HASH is empty.</p> <h3>&quot;slice_notdef&quot; HASHREF[, LIST]</h3>
<p>Searches for undefined slices with the given &quot;LIST&quot; elements as keys in the given &quot;HASHREF&quot;. Returns a &quot;HASHREF&quot; containing the slices (key -&gt; undef) for every undefined item.</p>
<p>To search for undefined slices &quot;slice_notdef&quot; needs a &quot;LIST&quot; with items to search for (as keys). If no &quot;LIST&quot; is given it returns an empty &quot;HASHREF&quot; even when the given &quot;HASHREF&quot; contains undefined slices.</p> <h3>&quot;slice_true&quot; HASHREF[, LIST]</h3>
<p>A special &quot;slice_grep&quot; which returns only those elements of the hash which's values evaluates to &quot;TRUE&quot;.</p>
<p>If no &quot;LIST&quot; is given, all keys are assumed as &quot;LIST&quot;.</p> <h3>&quot;slice_false&quot; HASHREF[, LIST]</h3>
<p>A special &quot;slice_grep&quot; which returns only those elements of the hash which's values evaluates to &quot;FALSE&quot;.</p>
<p>If no &quot;LIST&quot; is given, all keys are assumed as &quot;LIST&quot;.</p> <h3>&quot;slice_grep&quot; BLOCK, HASHREF[, LIST]</h3>
<p>As &quot;slice&quot;, with an arbitrary condition.</p>
<p>If no &quot;LIST&quot; is given, all keys are assumed as &quot;LIST&quot;.</p>
<p>Unlike &quot;grep&quot;, the condition is not given aliases to elements of anything. Instead, %_ is set to the contents of the hashref, to avoid accidentally auto-vivifying when checking keys or values. Also, 'uninitialized' warnings are turned off in the enclosing scope.</p> <h3>&quot;slice_map&quot; HASHREF[, MAP]</h3>
<p>Returns a hash containing the (key, value) pair for every key in &quot;MAP&quot;.</p>
<p>If no &quot;MAP&quot; is given, all keys of &quot;HASHREF&quot; are assumed mapped to themselves.</p> <h3>&quot;slice_def_map&quot; HASHREF[, MAP]</h3>
<p>As &quot;slice_map&quot;, but only includes keys whose values are defined.</p>
<p>If no &quot;MAP&quot; is given, all keys of &quot;HASHREF&quot; are assumed mapped to themselves.</p> <h3>&quot;slice_exists_map&quot; HASHREF[, MAP]</h3>
<p>As &quot;slice_map&quot; but only includes keys which exist in the hashref.</p>
<p>If no &quot;MAP&quot; is given, all keys of &quot;HASHREF&quot; are assumed mapped to themselves.</p> <h3>&quot;slice_missing_map&quot; HASHREF[, MAP]</h3>
<p>As &quot;slice_missing&quot; but checks for missing keys (of &quot;MAP&quot;) and map to the value (of &quot;MAP&quot;) as key in the returned HASH. The slices of the returned &quot;HASHREF&quot; are always undefined.</p>
<p>If no &quot;MAP&quot; is given, &quot;slice_missing&quot; will be used on &quot;HASHREF&quot; which will return an empty HASH.</p> <h3>&quot;slice_notdef_map&quot; HASHREF[, MAP]</h3>
<p>As &quot;slice_notdef&quot; but checks for undefined keys (of &quot;MAP&quot;) and map to the value (of &quot;MAP&quot;) as key in the returned HASH.</p>
<p>If no &quot;MAP&quot; is given, &quot;slice_notdef&quot; will be used on &quot;HASHREF&quot; which will return an empty HASH.</p> <h3>&quot;slice_true_map&quot; HASHREF[, MAP]</h3>
<p>As &quot;slice_map&quot;, but only includes pairs whose values are &quot;TRUE&quot;.</p>
<p>If no &quot;MAP&quot; is given, all keys of &quot;HASHREF&quot; are assumed mapped to themselves.</p> <h3>&quot;slice_false_map&quot; HASHREF[, MAP]</h3>
<p>As &quot;slice_map&quot;, but only includes pairs whose values are &quot;FALSE&quot;.</p>
<p>If no &quot;MAP&quot; is given, all keys of &quot;HASHREF&quot; are assumed mapped to themselves.</p> <h3>&quot;slice_grep_map&quot; BLOCK, HASHREF[, MAP]</h3>
<p>As &quot;slice_map&quot;, with an arbitrary condition.</p>
<p>If no &quot;MAP&quot; is given, all keys of &quot;HASHREF&quot; are assumed mapped to themselves.</p>
<p>Unlike &quot;grep&quot;, the condition is not given aliases to elements of anything. Instead, %_ is set to the contents of the hashref, to avoid accidentally auto-vivifying when checking keys or values. Also, 'uninitialized' warnings are turned off in the enclosing scope.</p> <h3>&quot;hashsort&quot; [BLOCK,] HASHREF</h3>
<pre>  my @array_of_pairs  = hashsort \%hash;
  my @pairs_by_length = hashsort sub { length($a) &lt;=&gt; length($b) }, \%hash;
</pre>
<p>Returns the (key, value) pairs of the hash, sorted by some property of the keys. By default (if no sort block given), sorts the keys with &quot;cmp&quot;.</p>
<p>I'm not convinced this is useful yet. If you can think of some way it could be more so, please let me know.</p> <h3>&quot;safe_reverse&quot; [BLOCK,] HASHREF</h3>
<pre>  my %dup_rev = safe_reverse \%hash
  sub croak_dup {
      my ($k, $v, $r) = @_;
      exists( $r-&gt;{$v} ) and
        croak &quot;Cannot safe reverse: $v would be mapped to both $k and $r-&gt;{$v}&quot;;
      $v;
  };
  my %easy_rev = safe_reverse \&amp;croak_dup, \%hash
</pre>
<p>Returns safely reversed hash (value, key pairs of original hash). If no &quot;BLOCK&quot; is given, following routine will be used:</p>

<pre>  sub merge_dup {
      my ($k, $v, $r) = @_;
      return exists( $r-&gt;{$v} )
             ? ( ref($r-&gt;{$v}) ? [ @{$r-&gt;{$v}}, $k ] : [ $r-&gt;{$v}, $k ] )
             : $k;
  };
</pre>
<p>The &quot;BLOCK&quot; will be called with 3 arguments:</p>
<dl> 
<dt>&quot;key&quot;</dt> 
<dd>The key from the &quot;( key, value )&quot; pair in the original hash</dd> 
<dt>&quot;value&quot;</dt> 
<dd>The value from the &quot;( key, value )&quot; pair in the original hash</dd> 
<dt>&quot;ref-hash&quot;</dt> 
<dd>Reference to the reversed hash (read-only)</dd>
</dl>
<p>The &quot;BLOCK&quot; is expected to return the value which will used for the resulting hash.</p> <h2>AUTHOR</h2>
<p>Hans Dieter Pearcey, &quot;&lt;hdp@cpan.org&gt;&quot;, Jens Rehsack, &quot;&lt;rehsack@cpan.org&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-hash-moreutils@rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Hash-MoreUtils&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc Hash::MoreUtils
</pre>
<p>You can also look for information at:</p>
<ul> <li>RT: CPAN's request tracker <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=Hash-MoreUtils&gt;</p> </li> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/Hash-MoreUtils&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/Hash-MoreUtils&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/Hash-MoreUtils/&gt;</p> </li>
</ul>  <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2005 Hans Dieter Pearcey, all rights reserved. Copyright 2010-2018 Jens Rehsack</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
