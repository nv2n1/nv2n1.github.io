---
title: "Meta::Builder::Base(3)"
name: "meta-builder-base"
section: "3"
letter: "m"
url: "/docs/linux/man/3-meta-builder-base/"
description: "Meta::Builder::Base – Base class for Meta::Builder Meta Objects."
---

<p>Meta::Builder::Base – Base class for Meta::Builder Meta Objects.</p> <h2>DESCRIPTION</h2>
<p>Base class for all Meta::Builder Meta objects. This is where the methods used to define new metrics and actions live. This class allows for the creation of dynamic meta objects.</p> <h2>SYNOPSIS</h2>
<p>My/Meta.pm:</p><pre><code>    package My::Meta;
    use strict;
    use warnings;
    use base 'Meta::Builder::Base';
    # Name the accessor that will be defined in the class that uses the meta object
    # It is used to retrieve the classes meta object.
    __PACKAGE__-&gt;set_accessor( "mymeta" );
    # Add a metric with two actions
    __PACKAGE__-&gt;add_metric(
        mymetric =&gt; sub { [] },
        pop =&gt; sub {
            my $self = shift;
            my ( $data ) = @_;
            pop @$data;
        },
        push =&gt; sub {
            my $self = shift;
            my ( $data, $metric, $action, @args ) = @_;
            push @$data =&gt; @args;
        }
    );
    # Add an additional action to the metric
    __PACKAGE__-&gt;add_action( 'mymetric', get_ref =&gt; sub { shift });
    # Add some predefined metric types + actions
    __PACKAGE__-&gt;add_hash_metric( 'my_hashmetric' );
    __PACKAGE__-&gt;add_lists_metric( 'my_listsmetric' );</code></pre><p>My.pm:</p><pre><code>    package My;
    use strict;
    use warnings;
    use My::Meta;
    My::Meta-&gt;new( __PACKAGE__ );
    # My::Meta defines mymeta() as the accessor we use to get our meta object.
    # this is the ONLY way to get the meta object for this class.
    mymeta()-&gt;mymetric_push( "some data" );
    mymeta()-&gt;my_hashmetric_add( key =&gt; 'value' );
    mymeta()-&gt;my_listsmetric_push( list =&gt; qw/valueA valueB/ );
    # It works fine as an object/class method as well.
    __PACKAGE__-&gt;mymeta-&gt;do_thing(...);
    ...;</code></pre><h2>PACKAGE METRIC</h2>
<p>Whenever you create a new instance of a meta-object you must provide the name of the package to which the meta-object belongs. The 'package' metric will be set to this package name, and can be retrieved via the 'package' method: &quot;$meta-&quot;<b>package()</b>&gt;.</p> <h2>HASH METRICS</h2>
<p>Hash metrics are metrics that hold key/value pairs. A hash metric is defined using either the &quot;hash_metric()&quot; function, or the &quot;$meta-&quot;<b>add_hash_metric()</b>&gt; method. The following actions are automatically defined for hash metrics:</p>
<dl> 
<dt>$meta-&gt;add_METRIC( $key, $value )</dt> 
<dd>Add a key/value pair to the metric. Will throw an exception if the metric already has a value for the specified key.</dd> 
<dt>$value = $meta-&gt;get_METRIC( $key )</dt> 
<dd>Get the value for a specified key.</dd> 
<dt>$bool = $meta-&gt;has_METRIC( $key )</dt> 
<dd>Check that the metric has the specified key defined.</dd> 
<dt>$meta-&gt;clear_METRIC( $key )</dt> 
<dd>Clear the specified key/value pair in the metric. (returns nothing)</dd> 
<dt>$value = $meta-&gt;pull_METRIC( $key )</dt> 
<dd>Get the value for the specified key, then clear the pair form the metric.</dd>
</dl> <h2>LISTS METRICS</h2>
<dl> 
<dt>$meta-&gt;push_METRIC( $key, @values )</dt> 
<dd>Push values into the specified list for the given metric.</dd> 
<dt>@values = $meta-&gt;get_METRIC( $key )</dt> 
<dd>Get the values for a specified key.</dd> 
<dt>$bool = $meta-&gt;has_METRIC( $key )</dt> 
<dd>Check that the metric has the specified list.</dd> 
<dt>$meta-&gt;clear_METRIC( $key )</dt> 
<dd>Clear the specified list in the metric. (returns nothing)</dd> 
<dt>@values = $meta-&gt;pull_METRIC( $key )</dt> 
<dd>Get the values for the specified list in the metric, then clear the list.</dd>
</dl> <h2>CLASS METHODS</h2>
<dl> 
<dt>$meta = $class-&gt;new( $package, %metrics )</dt> 
<dd>Create a new instance of the meta-class, and apply it to $package.</dd> 
<dt>$metadata = $class-&gt;<b>meta_meta()</b></dt> 
<dd>Get the meta data for the meta-class itself. (The meta-class is build using meta-data)</dd> 
<dt>$new_hashref = $class-&gt;<b>gen_hash()</b></dt> 
<dd>Generate a new empty hashref.</dd> 
<dt>$name = $class-&gt;action_method_name( $metric, $action )</dt> 
<dd>Generate the name of the method for the given metric and action. Override this if you do not like the <b>METRIC_ACTION()</b> method names.</dd>
</dl> <h2>OBJECT METHODS</h2>
<dl> 
<dt>$package = $meta-&gt;<b>package()</b></dt> 
<dd>Get the name of the package to which this meta-class applies.</dd> 
<dt>$meta-&gt;set_accessor( $name )</dt> 
<dd>Set the accessor that is used to retrieve the meta-object from the class to which it applies.</dd> 
<dt>$meta-&gt;add_hash_metric( $metric, %actions )</dt> 
<dd>Add a hash metric (see &quot;HASH METRICS&quot;). <p>%actions should contain &quot;action =&lt;gt&quot; sub {...}&gt; pairs for constructing actions (See <b>add_action()</b>).</p> </dd> 
<dt>$meta-&gt;add_lists_metric( $metric, %actions )</dt> 
<dd>Add a lists metric (see &quot;LISTS METRICS&quot;) <p>%actions should contain &quot;action =&lt;gt&quot; sub {...}&gt; pairs for constructing actions (See <b>add_action()</b>).</p> </dd> 
<dt>$meta-&gt;add_metric( $metric, \&amp;generator, %actions )</dt> 
<dd>Add a custom metric. The second argument should be a sub that generates a default value for the metric. <p>%actions should contain &quot;action =&lt;gt&quot; sub {...}&gt; pairs for constructing actions (See <b>add_action()</b>).</p> </dd> 
<dt>$meta-&gt;add_action( $metric, $action =&gt; sub { ... } )</dt> 
<dd>Add an action for the specified metric. See &quot;ACTION AND HOOK METHODS&quot; for details on how to write an action coderef.</dd> 
<dt>$meta-&gt;hook_before( $metric, $action, sub { ... })</dt> 
<dd>Add a hook for the specified metric. See &quot;ACTION AND HOOK METHODS&quot; for details on how to write a hook coderef.</dd> 
<dt>$meta-&gt;hook_after( $metric, $action, sub { ... })</dt> 
<dd>Add a hook for the specified metric. See &quot;ACTION AND HOOK METHODS&quot; for details on how to write a hook coderef.</dd>
</dl> <h2>ACTION AND HOOK METHODS</h2>
<pre>    sub {
        my $self = shift;
        my ( $data, $metric, $action, @args ) = @_;
        ...;
    }
</pre>
<p>Action and hook methods are called when someone calls &quot;$meta-&lt;gt&quot;metric_action(...)&gt;. First all before hooks will be called, the action itself, and finally the after hooks will be called. All methods in the chain get the exact same unaltered arguments. Only the main action sub can return anything.</p>
<p>Arguments are:</p>
<dl> 
<dt>0: $self</dt> 
<dd>These are methods, so the first argument is the meta object itself.</dd> 
<dt>1: $data</dt> 
<dd>This is the data structure stored for the metric. This is the same as calling $meta-&gt;<b>metric()</b></dd> 
<dt>2: $metric</dt> 
<dd>Name of the metric</dd> 
<dt>3: $action</dt> 
<dd>Name of the action</dd> 
<dt>4+: @args</dt> 
<dd>Arguments that <b>metric_action()</b> was called with.</dd>
</dl> <h2>DEFAULT ACTION METHODS</h2>
<p>There are the default action methods used by hashmetrics and listsmetrics.</p>
<dl> 
<dt>$meta-&gt;default_hash_add( $data, $metric, $action, $item, $value )</dt> 
 
<dt>$value = $meta-&gt;default_hash_get( $data, $metric, $action, $item )</dt> 
 
<dt>$bool = $meta-&gt;default_hash_has( $data, $metric, $action, $item )</dt> 
 
<dt>$meta-&gt;default_hash_clear( $data, $metric, $action, $item )</dt> 
 
<dt>$value = $meta-&gt;default_hash_pull( $data, $metric, $action, $item )</dt> 
 
<dt>$meta-&gt;default_list_push( $data, $metric, $action, $item, @values )</dt> 
 
<dt>@values = $meta-&gt;default_list_get( $data, $metric, $action, $item )</dt> 
 
<dt>$bool = $meta-&gt;default_list_has( $data, $metric, $action, $item )</dt> 
 
<dt>$meta-&gt;default_list_clear( $data, $metric, $action, $item )</dt> 
 
<dt>@values = $meta-&gt;default_list_pull( $data, $metric, $action, $item )</dt> 

</dl> <h2>AUTHORS</h2>
<p>Chad Granum exodist7@gmail.com</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010 Chad Granum</p>
<p>Meta-Builder is free software; Standard perl licence.</p>
<p>Meta-Builder is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the license for more details.</p>
