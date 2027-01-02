---
title: "Meta::Builder(3)"
name: "meta-builder"
section: "3"
letter: "m"
url: "/docs/linux/man/3-meta-builder/"
description: "Meta::Builder – Tools for creating Meta objects to track custom metrics."
---

<p>Meta::Builder – Tools for creating Meta objects to track custom metrics.</p> <h2>DESCRIPTION</h2>
<p>Meta programming is becoming more and more popular. The popularity of Meta programming comes from the fact that many problems are made significantly easier. There are a few specialized Meta tools out there, for instance &lt;Class:MOP&gt; which is used by Moose to track class metadata.</p>
<p>Meta::Builder is designed to be a generic tool for writing Meta objects. Unlike specialized tools, Meta::Builder makes no assumptions about what metrics you will care about. Meta::Builder also makes it simple for others to extend your meta-object based tools by providing hooks for other packages to add metrics to your meta object.</p>
<p>If a specialized Meta object tool is available to meet your needs please use it. However if you need a simple Meta object to track a couple metrics, use Meta::Builder.</p>
<p>Meta::Builder is also low-sugar and low-dep. In most cases you will not want a class that needs a meta object to use your meta-object class directly. Rather you will usually want to create a sugar class that exports enhanced API functions that manipulate the meta object.</p> <h2>SYNOPSIS</h2>
<p>My/Meta.pm:</p><pre><code>    package My::Meta;
    use strict;
    use warnings;
    use Meta::Builder;
    # Name the accessor that will be defined in the class that uses the meta object
    # It is used to retrieve the classes meta object.
    accessor "mymeta";
    # Add a metric with two actions
    metric mymetric =&gt; sub { [] },
           pop =&gt; sub {
               my $self = shift;
               my ( $data ) = @_;
               pop @$data;
           },
           push =&gt; sub {
               my $self = shift;
               my ( $data, $metric, $action, @args ) = @_;
               push @$data =&gt; @args;
           };
    # Add an additional action to the metric
    action mymetric =&gt; ( get_ref =&gt; sub { shift });
    # Add some predefined metric types + actions
    hash_metric 'my_hashmetric';
    lists_metric 'my_listsmetric';</code></pre><p>My.pm:</p><pre><code>    package My;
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
    ...;</code></pre><h2>USING</h2>
<p>When you use Meta::Builder your class is automatically turned into a subclass of Meta::Builder::Base. In addition several &quot;sugar&quot; functions are exported into your namespace. To avoid the &quot;sugar&quot; functions you can simply subclass Meta::Builder::Base directly.</p> <h2>EXPORTS</h2>
<dl> 
<dt>metric( $name, \&amp;generator, %actions )</dt> 
<dd>Wrapper around &quot;caller-&quot;<b>add_metric()</b>&gt;. See Meta::Builder::Base.</dd> 
<dt>action( $metric, $name, $code )</dt> 
<dd>Wrapper around &quot;caller-&quot;<b>add_action()</b>&gt;. See Meta::Builder::Base.</dd> 
<dt>hash_metric( $name, %additional_actions )</dt> 
<dd>Wrapper around &quot;caller-&quot;<b>add_hash_metric()</b>&gt;. See Meta::Builder::Base.</dd> 
<dt>lists_metric( $name, %additional_actions )</dt> 
<dd>Wrapper around &quot;caller-&quot;<b>add_lists_metric()</b>&gt;. See Meta::Builder::Base.</dd> 
<dt>before( $metric, $action, $code )</dt> 
<dd>Wrapper around &quot;caller-&quot;<b>hook_before()</b>&gt;. See Meta::Builder::Base.</dd> 
<dt>after( $metric, $action, $code )</dt> 
<dd>Wrapper around &quot;caller-&quot;<b>hook_after()</b>&gt;. See Meta::Builder::Base.</dd> 
<dt>accessor( $name )</dt> 
<dd>Wrapper around &quot;caller-&quot;<b>set_accessor()</b>&gt;. See Meta::Builder::Base.</dd> 
<dt><b>make_immutable()</b></dt> 
<dd>Overrides all functions/methods that alter the meta objects meta-data. This in effect prevents anything from adding new metrics, actions, or hooks without directly editing the metadata.</dd>
</dl> <h2>AUTHORS</h2>
<p>Chad Granum exodist7@gmail.com</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010 Chad Granum</p>
<p>Meta-Builder is free software and is licensed under the same terms as Perl itself.</p>
<p>Meta-Builder is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the license for more details.</p>
