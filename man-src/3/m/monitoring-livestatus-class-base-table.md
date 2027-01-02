---
title: "Monitoring::Livestatus::Class::Base::Table(3)"
name: "monitoring-livestatus-class-base-table"
section: "3"
letter: "m"
url: "/docs/linux/man/3-monitoring-livestatus-class-base-table/"
description: "Monitoring::Livestatus::Class::Base::Table – Base class for all table objects."
---

<p>Monitoring::Livestatus::Class::Base::Table – Base class for all table objects.</p> <h3>SYNOPSIS</h3>
<pre>    my $class = Monitoring::Livestatus::Class-&gt;new(
        backend =&gt; 'INET',
        socket =&gt; '10.211.55.140:6557',
    );
    my $table_obj = $class-&gt;table('services');
    my $data = $table_obj-&gt;search( {} )-&gt;hashref_array();
</pre> <h2>ATTRIBUTES</h2> <h3>ctx</h3>
<p>Reference to context object Monitoring::Livestatus::Class</p> <h3>filter</h3>
<p>Reference to filter object Monitoring::Livestatus::Class</p> <h3>stats</h3>
<p>Reference to filter object Monitoring::Livestatus::Class</p> <h3>table_name</h3>
<p>Containts the table name.</p> <h3>statments</h3>
<p>Containts all the statments.</p> <h3>options</h3>
<p>Containts all the options.</p> <h2>METHODS</h2> <h3>columns</h3>
<p>Arguments: $colA, $colB, ...</p>
<p>Return: $self</p>
<p>Set columns...</p> <h3>headers</h3>
<p>Returns a array or reference to array, depending on the calling context, of all header columns.</p> <h3>filter</h3>
<p>Example usage:</p>

<pre>    $table_obj-&gt;search( { name =&gt; 'localhost' } );
    $table_obj-&gt;search( { name =&gt; [ 'localhost', 'gateway' ] } );
    $table_obj-&gt;search( [ { name =&gt; 'localhost' }, { name =&gt; 'gateway' } ] );
</pre>
<p>Returns: $self</p> <h3>hashref_array</h3>
<p>Returns a array or reference to array, depending on the calling context.</p>
<p>Example usage:</p>

<pre>    my $hashref_array = $table_obj-&gt;search( { } )-&gt;hashref_array;
    print Dumper $hashref_array;
</pre> <h3>hashref_pk</h3>
<p>Returns a hash of hash references.</p>
<p>Example usage:</p>

<pre>    my $hashref_pk = $table_obj-&gt;search( { } )-&gt;hashref_pk();
    print Dumper $hashref_pk;
</pre> <h3>has_single_primary_key</h3> <h3>single_primary_key</h3> <h3>build_table_name</h3> <h3>build_primary_keys</h3> <h2>AUTHOR</h2>
<p>See &quot;AUTHOR&quot; in Monitoring::Livestatus::Class and &quot;CONTRIBUTORS&quot; in Monitoring::Livestatus::Class.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2009 Robert Bohne.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
