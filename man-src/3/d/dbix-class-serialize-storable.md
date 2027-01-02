---
title: "DBIx::Class::Serialize::Storable(3)"
name: "dbix-class-serialize-storable"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-serialize-storable/"
description: "DBIx::Class::Serialize::Storable – This component adds hooks for Storable so that result objects can be serialized."
---

<pre>    DBIx::Class::Serialize::Storable - hooks for Storable nfreeze/thaw
</pre> <h2>DEPRECATION NOTE</h2>
<p>This component is now <b>DEPRECATED</b>. It has not been providing any useful functionality for quite a while, and in fact destroys prefetched results in its current implementation. Do not use!</p> <h2>SYNOPSIS</h2>
<pre><code>    # in a table class definition
    __PACKAGE__-&gt;load_components(qw/Serialize::Storable/);
    # meanwhile, in a nearby piece of code
    my $cd = $schema-&gt;resultset('CD')-&gt;find(12);
    # if the cache uses Storable, this will work automatically
    $cache-&gt;set($cd-&gt;ID, $cd);</code></pre><h2>DESCRIPTION</h2>
<p>This component adds hooks for Storable so that result objects can be serialized. It assumes that your result object class (&quot;result_class&quot;) is the same as your table class, which is the normal situation.</p> <h2>HOOKS</h2>
<p>The following hooks are defined for Storable - see the documentation for &quot;Hooks&quot; in Storable for detailed information on these hooks.</p> <h3>STORABLE_freeze</h3>
<p>The serializing hook, called on the object during serialization. It can be inherited, or defined in the class itself, like any other method.</p> <h3>STORABLE_thaw</h3>
<p>The deserializing hook called on the object during deserialization.</p> <h2>FURTHER QUESTIONS?</h2>
<p>Check the list of additional DBIC resources.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This module is free software copyright by the DBIx::Class (DBIC) authors. You can redistribute it and/or modify it under the same terms as the DBIx::Class library.</p>
