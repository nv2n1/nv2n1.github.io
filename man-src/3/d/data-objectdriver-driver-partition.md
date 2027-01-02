---
title: "Data::ObjectDriver::Driver::Partition(3)"
name: "data-objectdriver-driver-partition"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-objectdriver-driver-partition/"
description: "Data::ObjectDriver::Driver::Partition – base class for partitioned object drivers"
---

<p>Data::ObjectDriver::Driver::Partition – base class for partitioned object drivers</p> <h2>SYNOPSIS</h2>
<pre><code>    package SomeObject;
    __PACKAGE__-&gt;install_properties({
        ...
        primary_key =&gt; 'id',
        driver      =&gt; Data::ObjectDriver::Driver::Partition-&gt;new(get_driver =&gt; \&amp;find_partition),
    });
    # Say we have a list of 5 arrayrefs of the DBI driver information.
    my @DBI_INFO;
    sub find_partition {
        my ($part_key, $args) = @_;
        my $id;
        if (ref $terms &amp;&amp; ref $terms eq 'HASH') {
            # This is a search($terms, $args) call.
            my $terms = $part_key;
            $id = $terms-&gt;{id}
                or croak "Can't determine partition from a search() with no id field";
        }
        else {
            # This is a lookup($id) or some method invoked on an object where we know the ID.
            my $id = $part_key;
        }
        # "ID modulo N" is not a good partitioning strategy, but serves as an example.
        my $partition = $id % 5;
        return Data::ObjectDriver::Driver::DBI-&gt;new( @{ $DBI_INFO[$partition] } );
    }</code></pre><h2>DESCRIPTION</h2>
<p><i>Data::ObjectDriver::Driver::Partition</i> provides the basic structure for partitioning objects into different databases. Using partitions, you can horizontally scale your application by using different database servers to hold sets of data.</p>
<p>To partition data, you need a certain criteria to determine which partition data goes in. Partition drivers use a &quot;get_driver&quot; function to find the database driver for the correct partition, given either the arguments to a search() or the object's primary key for a lookup(), update(), etc where the key is known.</p> <h2>SUGGESTED PRACTICES</h2>
<p>While you can use any stable, predictable method of selecting the partition for an object, the most flexible way is to keep an unpartitioned table that maps object keys to their partitions. You can then look up the appropriate record in your get_driver method to find the partition.</p>
<p>For many applications, you can partition several classes of data based on the ID of the user account that &quot;owns&quot; them. In this case, you would include the user ID as the first part of a complex primary key.</p>
<p>Because multiple objects can use the same partitioning scheme, often <i>Data::ObjectDriver::Driver::Partition</i> is subclassed to define the &quot;get_driver&quot; function once and automatically specify it to the <i>Data::ObjectDriver::Driver::Partition</i> constructor.</p>
<p>Note these practices are codified into the <i>Data::ObjectDriver::Driver::SimplePartition</i> class.</p> <h2>USAGE</h2> <h3>&quot;Data::ObjectDriver::Driver::Partition-&gt;new(%params)&quot;</h3>
<p>Creates a new partitioning driver. The required members of %params are:</p>
<dl> 
<dt>•</dt> 
<dd>&quot;get_driver&quot; <p>A reference to a function to be used to retrieve for a given object or set of search terms. Your function is invoked as either:</p> </dd>
</dl> <ul> <li>&quot;get_driver(\%terms, \%args)&quot; <p>Return a driver based on the given search() parameters.</p> </li> <li>get_driver($id) <p>Return a driver based on the given object ID. Note that $id may be an arrayref, if the class was defined with a complex primary key.</p> </li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>&quot;pk_generator&quot; <p>A reference to a function that, given a data object, generates a primary key for it. This is the same &quot;pk_generator&quot; given to &quot;Data::ObjectDriver&quot;'s constructor.</p> </dd>
</dl> <h3>&quot;$driver-&gt;search($class, $terms, $args)&quot;</h3> <h3>&quot;$driver-&gt;lookup($class, $id)&quot;</h3> <h3>&quot;$driver-&gt;lookup_multi($class, @ids)&quot;</h3> <h3>&quot;$driver-&gt;exists($obj)&quot;</h3> <h3>&quot;$driver-&gt;insert($obj)&quot;</h3> <h3>&quot;$driver-&gt;update($obj)&quot;</h3> <h3>&quot;$driver-&gt;remove($obj)&quot;</h3> <h3>&quot;$driver-&gt;fetch_data($what)&quot;</h3>
<p>Performs the named action, by passing these methods through to the appropriate database driver as determined by $driver's &quot;get_driver&quot; function.</p> <h2>DIAGNOSTICS</h2>
<p>No errors are created by <i>Data::ObjectDriver::Driver::Partition</i> itself. Errors may come from a specific partitioning subclass or the driver for a particular database.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>There are no known bugs in this module.</p> <h2>SEE ALSO</h2>
<p><i>Data::ObjectDriver::Driver::SimplePartition</i></p> <h2>LICENSE</h2>
<p><i>Data::ObjectDriver</i> is free software; you may redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR &amp; COPYRIGHT</h2>
<p>Except where otherwise noted, <i>Data::ObjectDriver</i> is Copyright 2005-2006 Six Apart, cpan@sixapart.com. All rights reserved.</p>
