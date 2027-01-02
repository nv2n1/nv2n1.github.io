---
title: "List::Objects::WithUtils::Array::Junction(3)"
name: "list-objects-withutils-array-junction"
section: "3"
letter: "l"
url: "/docs/linux/man/3-list-objects-withutils-array-junction/"
description: "List::Objects::WithUtils::Array::Junction – Lightweight junction classes"
---

<p>List::Objects::WithUtils::Array::Junction – Lightweight junction classes</p> <h2>SYNOPSIS</h2>
<pre><code>  # See List::Objects::WithUtils::Role::Array::WithJunctions</code></pre><h2>DESCRIPTION</h2>
<p>These are light-weight junction objects covering most of the functionality provided by Syntax::Keyword::Junction. They provide the objects created by the &quot;all_items&quot; and &quot;any_items&quot; methods defined by List::Objects::WithUtils::Role::Array::WithJunctions.</p>
<p>Only the junction types used by List::Objects::WithUtils ('any' and 'all') are implemented; nothing is exported. The &quot;~~&quot; smart-match operator is not supported. See Syntax::Keyword::Junction if you were looking for a stand-alone implementation with more features.</p>
<p>The junction objects produced are subclasses of List::Objects::WithUtils::Array.</p>
<p>See List::Objects::WithUtils::Role::Array::WithJunctions for usage details.</p> <h3>Motivation</h3>
<p>My original goal was to get Sub::Exporter out of the List::Objects::WithUtils dependency tree; that one came along with Syntax::Keyword::Junction.</p>
<p>Perl6::Junction would have done that for me. Unfortunately, that comes with some unresolved RT bugs right now that are reasonably annoying (especially warnings under perl-5.18.x).</p> <h2>AUTHOR</h2>
<p>This code is originally derived from Perl6::Junction by way of Syntax::Keyword::Junction; the original author is Carl Franks, based on the Perl6 design documentation.</p>
<p>Adapted to List::Objects::WithUtils by Jon Portnoy &lt;avenj@cobaltirc.org&gt;</p>
