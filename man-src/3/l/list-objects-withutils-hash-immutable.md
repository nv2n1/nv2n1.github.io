---
title: "List::Objects::WithUtils::Hash::Immutable(3)"
name: "list-objects-withutils-hash-immutable"
section: "3"
letter: "l"
url: "/docs/linux/man/3-list-objects-withutils-hash-immutable/"
description: "List::Objects::WithUtils::Hash::Immutable – Immutable hash objects"
---

<p>List::Objects::WithUtils::Hash::Immutable – Immutable hash objects</p> <h2>SYNOPSIS</h2>
<pre><code>  use List::Objects::WithUtils 'immhash';
  my $hash = immhash( foo =&gt; 1, bar =&gt; 2 );</code></pre><h2>DESCRIPTION</h2>
<p>These are immutable hash objects; attempting to call list-mutating methods (or modify the backing hash directly) will throw an exception.</p>
<p>This class consumes the following roles, which contain most of the relevant documentation:</p>
<p>List::Objects::WithUtils::Role::Hash</p>
<p>List::Objects::WithUtils::Role::Hash::Immutable</p>
<p>(See List::Objects::WithUtils::Hash for a mutable implementation.)</p> <h3>immhash</h3>
<p>Creates a new immutable hash object.</p> <h2>AUTHOR</h2>
<p>Jon Portnoy &lt;avenj@cobaltirc.org&gt;</p>
