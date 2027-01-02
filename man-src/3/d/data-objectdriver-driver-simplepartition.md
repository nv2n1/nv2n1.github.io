---
title: "Data::ObjectDriver::Driver::SimplePartition(3)"
name: "data-objectdriver-driver-simplepartition"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-objectdriver-driver-simplepartition/"
description: "Data::ObjectDriver::Driver::SimplePartition – basic partitioned object driver"
---

<p>Data::ObjectDriver::Driver::SimplePartition – basic partitioned object driver</p> <h2>SYNOPSIS</h2>
<pre><code>    package ParentObject;
    use base qw( Data::ObjectDriver::BaseObject );
    __PACKAGE__-&gt;install_properties({
        columns     =&gt; [ 'parent_id', 'partition_id', ... ],
        ...
        driver      =&gt; Data::ObjectDriver::Driver::DBI-&gt;new( @$GLOBAL_DB_INFO ),
        primary_key =&gt; 'parent_id',
    });
    __PACKAGE__-&gt;has_partitions(
        number     =&gt; scalar @PARTITIONS,
        get_driver =&gt; \&amp;get_driver_by_partition,
    );
    package SomeObject;
    use base qw( Data::ObjectDriver::BaseObject );
    __PACKAGE__-&gt;install_properties({
        ...
        driver               =&gt; Data::ObjectDriver::Driver::SimplePartition-&gt;new(
                                    using =&gt; 'ParentObject'
                                ),
        primary_key          =&gt; ['parent_id', 'object_id'],
    });</code></pre><h2>DESCRIPTION</h2>
<p><i>Data::ObjectDriver::Driver::SimplePartition</i> is a basic driver for objects partitioned into separate databases. See Data::ObjectDriver::Driver::Partition for more about partitioning databases.</p>
<p><i>SimplePartition</i> helps you partition objects into databases based on their association with one record of a <i>parent</i> class. If your classes don't meet the requirements imposed by <i>SimplePartition</i>, you can still write your own partitioning driver. See Data::ObjectDriver::Driver::Partition.</p> <h2>SUGGESTED PRACTICES</h2>
<p>Often this is used for user partitioning, where the parent class is your user account class; all records of other classes that are &quot;owned&quot; by that user are partitioned into the same database. This allows you to scale horizontally with the number of users, at the cost of complicating querying multiple users' data together.</p>
<p><i>SimplePartition</i> will load the related instance of the parent class every time it needs to find the partition for a related object. Consider using a minimal mapping class for the parent, keeping as much data as possible in other related classes. For example, if &quot;User&quot; were your parent class, you might keep <i>only</i> the user ID and other data used to find users (such as login name and email address) in &quot;User&quot;, keeping further profile data in another &quot;UserProfile&quot; class.</p>
<p>As all the partitioned classes related to a given parent class will share the same &quot;partition_get_driver&quot; logic to turn a partition ID into a driver, you might put the &quot;partition_get_driver&quot; function in the parent class, or use a custom subclass of <i>SimplePartition</i> that contains and automatically specifies the &quot;partition_get_driver&quot; function.</p> <h2>USAGE</h2> <h3>Data::ObjectDriver::Driver::SimplePartition-&gt;new(%params)</h3>
<p>Creates a new basic partitioning driver for a particular class. The required members of %params are:</p>
<dl> 
<dt>•</dt> 
<dd>&quot;using&quot; <p>The name of the parent class on which the driven class is partitioned.</p> <p>Using a class as a parent partitioned class requires these properties to be defined:</p> </dd>
</dl> <ul> <li>&quot;columns&quot; <p>The parent class must have a &quot;partition_id&quot; column containing a partition identifier. This identifier is passed to the &quot;partition_get_driver&quot; function to identify a driver to return.</p> </li> <li>&quot;primary_key&quot; <p>The parent class's primary key must be a simple single-column key, and that column must be the same as the referencing column in the partitioned classes.</p> </li> <li>&quot;partition_get_driver&quot; <p>The &quot;partition_get_driver&quot; property must be a function that returns an object driver, given a partition ID and any extra parameters given to the &quot;SimplePartition&quot; constructor.</p> <p>This property can also be defined as &quot;get_driver&quot; in a call to &quot;Class-&gt;has_partitions()&quot;. See Data::ObjectDriver::BaseObject.</p> </li>
</ul> 
<p>You can also include any further optional parameters you like. They will be passed to the partitioned class's &quot;partition_get_driver&quot; function as given.</p>
<p>A <i>SimplePartition</i> driver will require these properties to be defined for partitioned classes:</p>
<dl> 
<dt>•</dt> 
<dd>&quot;primary_key&quot; <p>Your primary key should be a complex primary key (arrayref) with the simple key of the parent object for the first field.</p> </dd>
</dl> <h2>DIAGNOSTICS</h2>
<ul> <li>&quot;using is required.&quot; <p>The &quot;using&quot; parameter to the <i>SimplePartition</i> constructor is required to create the partitioned class's &quot;get_driver&quot; function. Perhaps you omitted it, or your subclass of <i>SimplePartition</i> did not properly specify it to its parent's constructor.</p> </li> <li>&quot;Bogus classname.&quot; <p>The parent class name you specified in your &quot;using&quot; parameter does not appear to be a valid class name. If you are automatically generating parent class names, check that your method of converting strings to class names is correct.</p> </li> <li>&quot;Failed to load parent class: <i>error</i>&quot; <p>The parent class you specified in your &quot;using&quot; parameter could not be loaded, for the given reason. Perhaps you didn't include its location in your library path.</p> </li> <li>&quot;Partitioning driver not defined for <i>partitioned class</i>&quot; <p>The partitioned class named in the error is configured to use the <i>SimplePartition</i> driver but does not have a &quot;partition_get_driver&quot; set. Check that you intended to use <i>SimplePartition</i> with that class or, if you're automatically specifying the &quot;partition_get_driver&quot; function, that your technique is working correctly.</p> </li> <li>&quot;Cannot extract <i>column</i> from terms <i>search terms or primary key</i>&quot; <p>The <i>SimplePartition</i> driver could not determine from the given search terms or object key what the ID of the related parent record was. Check that your columns in the partitioned and parent classes share the same name, and that your application includes the parent ID in all search() calls for the partitioned class and instances of partitioned objects before attempting to save them.</p> <p>Optionally you can enable a basic support of search across multiple partition by passing the 'multi_partition' arg (true value) to the search query.</p> </li> <li>&quot;Member of <i>class</i> with ID <i>parent ID</i> not found&quot; <p>The parent record associated with the partitioned object could not be loaded. Perhaps your application deleted the parent record without removing its associated partitioned objects first.</p> </li>
</ul> <h2>BUGS AND LIMITATIONS</h2>
<p>There are no known bugs in this module.</p> <h2>SEE ALSO</h2>
<p>Data::ObjectDriver::Driver::Partition</p> <h2>LICENSE</h2>
<p><i>Data::ObjectDriver</i> is free software; you may redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR &amp; COPYRIGHT</h2>
<p>Except where otherwise noted, <i>Data::ObjectDriver</i> is Copyright 2005-2006 Six Apart, cpan@sixapart.com. All rights reserved.</p>
