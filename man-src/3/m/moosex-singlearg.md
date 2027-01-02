---
title: "MooseX::SingleArg(3)"
name: "moosex-singlearg"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-singlearg/"
description: "MooseX::SingleArg – No-fuss instantiation of Moose objects using a single argument."
---

<p>MooseX::SingleArg – No-fuss instantiation of Moose objects using a single argument.</p> <h2>SYNOPSIS</h2>
<pre><code>    package Person;
    use Moose;
    
    use MooseX::SingleArg;
    
    single_arg 'name';
    
    has name =&gt; ( is=&gt;'ro', isa=&gt;'Str' );
    
    my $john = Person-&gt;new( 'John Doe' );
    print $john-&gt;name();</code></pre><h2>DESCRIPTION</h2>
<p>This module allows Moose instances to be constructed with a single argument. Your class or role must use this module and then use the single_arg sugar to declare which attribute will be assigned the single argument value.</p>
<p>If the class is constructed using the typical argument list name/value pairs, or with a hashref, then things work as is usual. But, if the arguments are a single non-hashref value then that argument will be assigned to whatever attribute you have declared.</p>
<p>The reason for this module's existence is that when people want this feature they usually find Moose::Cookbook::Basics::Person_BUILDARGSAndBUILD which asks that something like the following be written:</p>

<pre>    around BUILDARGS =&gt; sub {
        my $orig = shift;
        my $class = shift;
        
        if ( @_ == 1 &amp;&amp; ! ref $_[0] ) {
            return $class-&gt;$orig(ssn =&gt; $_[0]);
        }
        else {
            return $class-&gt;$orig(@_);
        }
    };
</pre>
<p>The above is complex boilerplate for a simple feature. This module aims to make it simple and fool-proof to support single-argument Moose object construction.</p> <h2>INIT_ARG BEHAVIOR</h2>
<p>If setting a custom init_arg for an attribute which you will be assigning as the single_arg then use the init_arg value, rather than the attribute key, for it. For example:</p>

<pre>    single_arg 'moniker';
    has name =&gt; ( is=&gt;'ro', isa=&gt;'Str', init_arg=&gt;'moniker' );
</pre> <h2>FORCING SINGLE ARG PROCESSING</h2>
<p>An optional force parameter may be specified:</p>

<pre>    single_arg name =&gt; (
        force =&gt; 1,
    );
</pre>
<p>This causes constructor argument processing to only work in single-argument mode. If more than one argument is passed then an error will be thrown. The benefit of forcing single argument processing is that hashrefs may now be used as the value of the single argument when force is on.</p> <h2>SEE ALSO</h2>
<p>MooseX::OneArgNew solves the same problem that this module solves. I considered using OneArgNew for my own needs, but found it oddly cumbersome and confusing. Maybe that's just me, but I hope that this module's design is much simpler to comprehend and more natural to use.</p> <h2>AUTHOR</h2>
<p>Aran Clary Deltac &lt;bluefeet@gmail.com&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Xavier Guimard &lt;x.guimard@free.fr&gt;</li> <li>Mohammad S Anwar &lt;mohammad.anwar@yahoo.com&gt;</li>
</ul> <h2>LICENSE</h2>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
