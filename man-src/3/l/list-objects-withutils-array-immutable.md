---
title: "List::Objects::WithUtils::Array::Immutable(3)"
name: "list-objects-withutils-array-immutable"
section: "3"
letter: "l"
url: "/docs/linux/man/3-list-objects-withutils-array-immutable/"
description: "List::Objects::WithUtils::Array::Immutable – Immutable array objects"
---

<p>List::Objects::WithUtils::Array::Immutable – Immutable array objects</p> <h2>SYNOPSIS</h2>
<pre><code>  use List::Objects::WithUtils 'immarray';
  my $array = immarray(qw/ a b c /);
  my ($head, $rest) = $array-&gt;head;</code></pre><h2>DESCRIPTION</h2>
<p>These are immutable array objects; attempting to call list-mutating methods (or modify the backing array directly) will throw an exception.</p>
<p>This class consumes the following roles, which contain most of the relevant documentation:</p>
<p>List::Objects::WithUtils::Role::Array</p>
<p>List::Objects::WithUtils::Role::Array::WithJunctions</p>
<p>List::Objects::WithUtils::Role::Array::Immutable</p>
<p>(See List::Objects::WithUtils::Array for a mutable implementation.)</p> <h3>immarray</h3>
<p>Creates a new immutable array object.</p> <h2>AUTHOR</h2>
<p>Jon Portnoy &lt;avenj@cobaltirc.org&gt;</p>
<p>Licensed under the same terms as Perl.</p>
