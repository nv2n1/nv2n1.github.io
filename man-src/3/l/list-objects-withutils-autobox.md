---
title: "List::Objects::WithUtils::Autobox(3)"
name: "list-objects-withutils-autobox"
section: "3"
letter: "l"
url: "/docs/linux/man/3-list-objects-withutils-autobox/"
description: "List::Objects::WithUtils::Autobox – Native data types WithUtils"
---

<p>List::Objects::WithUtils::Autobox – Native data types WithUtils</p> <h2>SYNOPSIS</h2>
<pre><code>  use List::Objects::WithUtils 'autobox';
  my @upper = [ qw/foo bar baz/ ]-&gt;map(sub { uc })-&gt;all;
  my @sorted_keys = { foo =&gt; 'bar', baz =&gt; 'quux' }-&gt;keys-&gt;sort-&gt;all;
  # See List::Objects::WithUtils::Role::Array
  # and List::Objects::WithUtils::Role::Hash</code></pre><h2>DESCRIPTION</h2>
<p>This module is a subclass of autobox that provides List::Objects::WithUtils methods for native ARRAY and HASH types; you can treat native Perl list references as if they were List::Objects::WithUtils::Array or List::Objects::WithUtils::Hash instances.</p>
<p>Like autobox, the effect is lexical in scope and can be disabled:</p>

<pre>  use List::Objects::WithUtils::Autobox;
  my $foo = [3,2,1]-&gt;sort;
  
  no List::Objects::WithUtils::Autobox;
  [3,2,1]-&gt;sort;  # dies
</pre> <h3>CAVEATS</h3>
<p>You can't call <b>new</b> on autoboxed refs (but that would be a silly thing to do anyway -- and if you're really determined, &quot;[]-&gt;copy&quot; has the same effect).</p>
<p>It's worth noting that methods that create new lists will return blessed objects, not native data types. This lets you continue passing result collections around to other pieces of Perl that wouldn't otherwise know how to call the autoboxed methods. (Some methods do return the object they were originally operating on, in which case the original reference is indeed returned, as expected.)</p> <h2>AUTHOR</h2>
<p>Jon Portnoy &lt;avenj@cobaltirc.org&gt;</p>
