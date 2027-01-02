---
title: "Declare::Constraints::Simple::Library::Hash(3)"
name: "declare-constraints-simple-library-hash"
section: "3"
letter: "d"
url: "/docs/linux/man/3-declare-constraints-simple-library-hash/"
description: "Declare::Constraints::Simple::Library::Hash – Hash Constraints"
---

<p>Declare::Constraints::Simple::Library::Hash – Hash Constraints</p> <h2>SYNOPSIS</h2>
<pre><code>  my $constraint = And(
    # make sure all keys are present
    HasAllKeys( qw(foo bar) ),
    # constraints for the keys
    OnHashKeys( foo =&gt; IsInt, bar =&gt; HasLength )
  );</code></pre><h2>DESCRIPTION</h2>
<p>This module contains all constraints that can be applied to hash references.</p> <h3>HasAllKeys(@keys)</h3>
<p>The value has to be a hashref, and contain all keys listed in @keys to pass this constraint.</p>
<p>The stack or path part of &quot;HasAllKeys&quot; is &quot;HasAllKeys[$key]&quot; where $key is the missing key.</p> <h3>OnHashKeys(key =&gt; $constraint, key =&gt; $constraint, ...)</h3>
<p>This allows you to pass a constraint for each specific key in a hash reference. If a specified key is not in the validated hash reference, the validation for this key is not done. To make a key a requirement, use HasAllKeys(@keys) above in combination with this, e.g. like:</p>

<pre>  And( HasAllKeys( qw(foo bar baz) )
       OnHashKeys( foo =&gt; IsInt,
                   bar =&gt; Matches(qr/bar/),
                   baz =&gt; IsArrayRef( HasLength )));
</pre>
<p>Also, as you might see, you don't have to check for &quot;IsHashRef&quot; validity here. The hash constraints are already doing that by themselves.</p>
<p>The stack or path part of &quot;OnHashKeys&quot; looks like &quot;OnHashKeys[$key]&quot; where $key is the key of the failing value.</p> <h2>SEE ALSO</h2>
<p>Declare::Constraints::Simple, Declare::Constraints::Simple::Library</p> <h2>AUTHOR</h2>
<p>Robert 'phaylon' Sedlacek &quot;&lt;phaylon@dunkelheit.at&gt;&quot;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>This module is free software, you can redistribute it and/or modify it under the same terms as perl itself.</p>
