---
title: "Data::ObjectDriver::Driver::Multiplexer(3)"
name: "data-objectdriver-driver-multiplexer"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-objectdriver-driver-multiplexer/"
description: "Data::ObjectDriver::Driver::Multiplexer – Multiplex multiple partitioned drivers"
---

<p>Data::ObjectDriver::Driver::Multiplexer – Multiplex multiple partitioned drivers</p> <h2>SYNOPSIS</h2>
<pre><code>    package MappingTable;
    use Foo;
    use Bar;
    my $foo_driver = Foo-&gt;driver;
    my $bar_driver = Bar-&gt;driver;
    __PACKAGE__-&gt;install_properties({
        columns =&gt; [ qw( foo_id bar_id value ) ],
        primary_key =&gt; 'foo_id',
        driver =&gt; Data::ObjectDriver::Driver::Multiplexer-&gt;new(
            on_search =&gt; {
                foo_id =&gt; $foo_driver,
                bar_id =&gt; $bar_driver,
            },
            on_lookup =&gt; $foo_driver,
            drivers =&gt; [ $foo_driver, $bar_driver ],
        ),
    });</code></pre><h2>DESCRIPTION</h2>
<p><i>Data::ObjectDriver::Driver::Multiplexer</i> associates a set of drivers to a particular class. In practice, this means that all INSERTs and DELETEs are propagated to all associated drivers (for example, all associated databases or tables in a database), and that SELECTs are sent to the appropriate multiplexed driver, based on partitioning criteria.</p>
<p>Note that this driver has the following limitations currently:</p>
<dl> 
<dt>1. It's very experimental.</dt> 
 
<dt>2. It's very experimental.</dt> 
 
<dt>3. IT'S VERY EXPERIMENTAL.</dt> 
 
<dt>4. This documentation you're reading is incomplete. the api is likely to evolve</dt> 

</dl>
