---
title: "KiokuDB::TypeMap::Entry::MOP(3)"
name: "kiokudb-typemap-entry-mop"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kiokudb-typemap-entry-mop/"
description: "KiokuDB::TypeMap::Entry::MOP – A KiokuDB::TypeMap entry for objects with a metaclass."
---

<p>KiokuDB::TypeMap::Entry::MOP – A KiokuDB::TypeMap entry for objects with a metaclass.</p> <h2>VERSION</h2>
<p>version 0.57</p> <h2>SYNOPSIS</h2>
<pre><code>    KiokuDB::TypeMap-&gt;new(
        entries =&gt; {
            'My::Class' =&gt; KiokuDB::TypeMap::Entry::MOP-&gt;new(
                intrinsic =&gt; 1,
            ),
        },
    );</code></pre><h2>DESCRIPTION</h2>
<p>This typemap entry handles collapsing and expanding of Moose based objects.</p>
<p>It supports anonymous classes with runtime roles, the KiokuDB::Role::ID role.</p>
<p>Code for immutable classes is cached and performs several orders of magnitude better, so make use of &quot;make_immutable&quot; in Moose::Meta::Class.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt>intrinsic</dt> 
<dd>If true the object will be collapsed as part of its parent, without an ID.</dd> 
<dt>check_class_versions</dt> 
<dd>If true (the default) then class versions will be checked on load and if there is a mismatch between the stored version number and the current version number, the version upgrade handler tables will be used to convert the out of date entry.</dd> 
<dt>version_table</dt> 
 
<dt>class_version_table</dt> 
<dd>Tables of handlers. <p>See also KiokuDB::Role::Upgrade::Data and KiokuDB::Role::Upgrade::Handlers::Table for convenience roles that do not require a central table.</p> <p>The first is a global version table (useful when the typemap entry is only handling one class) and the second is a table of tables keyed by the class name.</p> <p>The tables are keyed by version number (as a string, &quot;undef&quot; and &quot;&quot; are considered the same), and the value can be either a code reference that processes the entry to bring it up to date, a hash reference of overridden fields, or a string denoting a version number that this version is equivalent to.</p> <p>Version numbers have no actual ordinal meaning, they are taken as simple string identifiers.</p> <p>If we had 3 versions, 1.0, 1.1 and 2.0, where 1.1 is a minor update to the class that requires no structural changes from 1.0, our table could be written like this:</p>  <pre>    {
        '1.0' =&gt; '1.1', # upgrading the data from 1.0 to 1.1 is a noop
        '1.1' =&gt; sub {
            my ( $self, %args ) = @_;
            # manually convert the entry data
            return $entry-&gt;clone(
                class_version =&gt; '2.0',
                prev =&gt; $entry,
                data =&gt; ...,
            ),
        },
    }
    </pre> <p>When an object that was stored as version 1.0 is retrieved from the database, and the current definition of the class has $VERSION 2.0, table declares 1.0 is the same as 1.1, so we search for the handler for 1.1 and apply it.</p> <p>The resulting class has the version 2.0 which is the same as what we have now, so this object can be thawed.</p> <p>The callback is invoked with the following arguments:</p> </dd>
</dl> <dl> 
<dt>entry</dt> 
<dd>The entry to upgrade.</dd> 
<dt>from_version</dt> 
<dd>The key under which the handler was found (not necessarily the same as &quot;$entry-&gt;class_version&quot;).</dd> 
<dt>meta</dt> 
<dd>The Class::MOP::Class of the entry's class.</dd> 
<dt>linker</dt> 
<dd>The KiokuDB::Linker instance that is inflating this object. <p>Can be used to retrieve additional required objects (cycles are not a problem but be aware that the objects might not be usable yet at the time of the callback's invocation).</p> </dd>
</dl> <p>When a hash is provided as a handler it'll be used to create an entry like this:</p>

<pre>    $entry-&gt;derive(
        %$handler,
        data =&gt; {
            %{ $entry-&gt;data },
            %{ $handler-&gt;{data} || {} },
        },
    );
</pre>
<p>The field &quot;class_version&quot; is required, and &quot;data&quot; must contain a hash:</p>

<pre>    KiokuDB-&gt;connect(
        class_version_table =&gt; {
            Foo =&gt; {
                &quot;0.02&quot; =&gt; {
                    class_version =&gt; &quot;0.03&quot;, # upgrade 0.02 to 0.03
                    data =&gt; {
                        a_new_field =&gt; &quot;default_value&quot;,
                    },
                },
            },
        },
    );
</pre> <dl> 
<dt>write_upgrades</dt> 
<dd>If true, after applying version upgrade handlers, the updated entry will be written back to the database. <p>Defaults to false but might default to true in future versions (unless the database is in readonly mode).</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Yuval Kogman, Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
