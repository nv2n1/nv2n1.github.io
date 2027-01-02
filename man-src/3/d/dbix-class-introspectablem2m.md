---
title: "DBIx::Class::IntrospectableM2M(3)"
name: "dbix-class-introspectablem2m"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-introspectablem2m/"
description: "DBIx::Class::IntrospectableM2M – Introspect many-to-many shortcuts"
---

<p>DBIx::Class::IntrospectableM2M – Introspect many-to-many shortcuts</p> <h2>SYNOPSIS</h2>
<p>In your DBIx::Class Result class (sometimes erroneously referred to as the 'table' class):</p><pre><code>  __PACKAGE__-&gt;load_components(qw/IntrospectableM2M ... Core/);
  #Digest encoder with hex format and SHA-1 algorithm
  __PACKAGE__-&gt;many_to_many(roles =&gt; user_roles =&gt; 'role);</code></pre><p>When you want to introspect this data</p><pre><code>   my $metadata = $result_class-&gt;_m2m_metadata-&gt;{roles};
   #  $metadata-&gt;{accessor} method name e.g. 'roles'
   #  $metadata-&gt;{relation} maping relation e.g. 'user_roles'
   #  $metadata-&gt;{foreign_relation} far-side relation e.g. 'role
   #  $metadata-&gt;{attrs}  relationship attributes, if any
   # Convenience methods created by DBIx::Class
   #  $metadata-&gt;{rs_method}     'roles_rs'
   #  $metadata-&gt;{add_method}    'add_to_roles',
   #  $metadata-&gt;{set_method}    'set_roles',
   #  $metadata-&gt;{remove_method} 'remove_from_roles'</code></pre><p>Note: The component needs to be loaded before Core.</p><h2>COMPATIBILITY NOTICE</h2>
<p>This module is fairly esoteric and, unless you are dynamically creating something out of a DBIC Schema, is probably the wrong solution for whatever it is you are trying to do. Please be advised that compatibility is not guaranteed for DBIx::Class 0.09000+. We will try to manitain all compatibility, but internal changes might make it impossible.</p> <h2>DESCRIPTION</h2>
<p>Because the many-to-many relationships are not real relationships, they can not be introspected with DBIx::Class. Many-to-many relationships are actually just a collection of convenience methods installed to bridge two relationships. This DBIx::Class component can be used to store all relevant information about these non-relationships so they can later be introspected and examined.</p> <h2>METHODS</h2> <h3>many_to_many</h3>
<p>Extended to store all relevant information in the &quot;_m2m_metadata&quot; HASH ref.</p> <h3>_m2m_metadata</h3>
<p>Accessor to a HASH ref where the keys are the names of m2m relationships and the value is a HASH ref as described in the SYNOPSIS.</p> <h2>AUTHOR</h2>
<p>Guillermo Roditi (groditi) &lt;groditi@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2008 by Guillermo Roditi</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
