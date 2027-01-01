---
title: "MooseX::POE(3)"
name: "moosex-poe"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-poe/"
description: "MooseX::POE – The Illicit Love Child of Moose and POE"
---

<p>MooseX::POE – The Illicit Love Child of Moose and POE</p> <h2>VERSION</h2>
<p>version 0.215</p> <h2>SYNOPSIS</h2>
<pre><code>    package Counter;
    use MooseX::POE;
    has count =&gt; (
        isa     =&gt; 'Int',
        is      =&gt; 'rw',
        lazy    =&gt; 1,
        default =&gt; sub { 0 },
    );
    sub START {
        my ($self) = @_;
        $self-&gt;yield('increment');
    }
    event increment =&gt; sub {
        my ($self) = @_;
        print "Count is now " . $self-&gt;count . "\n";
        $self-&gt;count( $self-&gt;count + 1 );
        $self-&gt;yield('increment') unless $self-&gt;count &gt; 3;
    };
    no MooseX::POE;
    Counter-&gt;new();
    POE::Kernel-&gt;run();</code></pre><p>or with MooseX::Declare:</p><pre><code>    class Counter {
        use MooseX::POE::SweetArgs qw(event);
        
        has count =&gt; (
            isa     =&gt; 'Int',
            is      =&gt; 'rw',
            lazy    =&gt; 1,
            default =&gt; sub { 0 },
        );
        
        sub START { 
            my ($self) = @_;
            $self-&gt;yield('increment')  
        }
        
        event increment =&gt; sub {
            my ($self) = @_;
            print "Count is now " . $self-&gt;count . "\n";
            $self-&gt;count( $self-&gt;count + 1 );
            $self-&gt;yield('increment') unless $self-&gt;count &gt; 3;            
        }
    }
    Counter-&gt;new();
    POE::Kernel-&gt;run();</code></pre><h2>DESCRIPTION</h2>
<p>MooseX::POE is a Moose wrapper around a POE::Session.</p> <h2>METHODS</h2> <h3>event $name $subref</h3>
<p>Create an event handler named $name.</p> <h3>get_session_id</h3>
<p>Get the internal POE Session ID, this is useful to hand to other POE aware functions.</p> <h3>yield</h3> <h3>call</h3> <h3>delay</h3> <h3>alarm</h3> <h3>alarm_add</h3> <h3>delay_add</h3> <h3>alarm_set</h3> <h3>alarm_adjust</h3> <h3>alarm_remove</h3> <h3>alarm_remove_all</h3> <h3>delay_set</h3> <h3>delay_adjust</h3>
<p>A cheap alias for the same POE::Kernel function which will gurantee posting to the object's session.</p> <h3>STARTALL</h3> <h3>STOPALL</h3>  <h2>METHODS</h2>
<p>Default POE-related methods are provided by MooseX::POE::Meta::Trait::Object which is applied to your base class (which is usually Moose::Object) when you use this module. See that module for the documentation for. Below is a list of methods on that class so you know what to look for:</p> <h2>NOTES ON USAGE WITH MooseX::Declare</h2>
<p>MooseX::Declare support is still &quot;experimental&quot;. Meaning that I don't use it, I don't have any code that uses it, and thus I can't adequately say that it won't cause monkeys to fly out of any orifices on your body beyond what the tests and the SYNOPSIS cover.</p>
<p>That said there are a few caveats that have turned up during testing.</p>
<p>1. The &quot;method&quot; keyword doesn't seem to work as expected. This is an integration issue that is being resolved but I want to wait for MooseX::Declare to gain some more polish on their slurpy arguments.</p>
<p>2. MooseX::POE attempts to re-export Moose, which MooseX::Declare has already exported in a custom fashion. This means that you'll get a keyword clash between the features that MooseX::Declare handles for you and the features that Moose handles. To work around this you'll need to write:</p>

<pre>    use MooseX::POE qw(event);
    # or
    use MooseX::POE::SweetArgs qw(event);
    # or 
    use MooseX::POE::Role qw(event);
</pre>
<p>to keep MooseX::POE from exporting the sugar that MooseX::Declare doesn't like. This is fixed in the Git version of MooseX::Declare but that version (as of this writing) is not on the CPAN.</p>  <h2>AUTHORS</h2>
<ul> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Ash Berlin &lt;ash@cpan.org&gt;</li> <li>Chris Williams &lt;chris@bingosnet.co.uk&gt;</li> <li>Yuval (nothingmuch) Kogman</li> <li>Torsten Raudssus &lt;torsten@raudssus.de&gt; &lt;http://www.raudssus.de/&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by Chris Prather, Ash Berlin, Chris Williams, Yuval Kogman, Torsten Raudssus.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
