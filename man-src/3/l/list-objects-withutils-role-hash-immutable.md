---
title: "List::Objects::WithUtils::Role::Hash::Immutable(3)"
name: "list-objects-withutils-role-hash-immutable"
section: "3"
letter: "l"
url: "/docs/linux/man/3-list-objects-withutils-role-hash-immutable/"
description: "List::Objects::WithUtils::Role::Hash::Immutable – Immutable hash behavior"
---

<p>List::Objects::WithUtils::Role::Hash::Immutable – Immutable hash behavior</p> <h2>SYNOPSIS</h2>
<pre><code>  # Via List::Objects::WithUtils::Hash::Immutable -&gt;
  use List::Objects::WithUtils 'immhash';
  my $hash = immhash( foo =&gt; 1, bar =&gt; 2 );
  $hash-&gt;set(foo =&gt; 3);  # dies</code></pre><h2>DESCRIPTION</h2>
<p>This role adds immutable behavior to List::Objects::WithUtils::Role::Hash consumers.</p>
<p>The following methods are not available and will throw an exception:</p>

<pre>  clear
  set
  maybe_set
  delete
</pre>
<p>(The backing hash is also marked read-only.)</p>
<p>See List::Objects::WithUtils::Hash::Immutable for a consumer implementation.</p> <h2>AUTHOR</h2>
<p>Jon Portnoy &lt;avenj@cobaltirc.org&gt;</p>
