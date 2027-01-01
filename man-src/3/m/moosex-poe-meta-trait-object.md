---
title: "MooseX::POE::Meta::Trait::Object(3)"
name: "moosex-poe-meta-trait-object"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-poe-meta-trait-object/"
description: "MooseX::POE::Meta::Trait::Object – The base class role for MooseX::POE"
---

<p>MooseX::POE::Meta::Trait::Object – The base class role for MooseX::POE</p> <h2>VERSION</h2>
<p>version 0.215</p> <h2>SYNOPSIS</h2>
<pre><code>    package Counter;
    use MooseX::Poe;
    has name =&gt; (
        isa     =&gt; 'Str',
        is      =&gt; 'rw',
        default =&gt; sub { 'Foo ' },
    );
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
    sub increment {
        my ($self) = @_;
        $self-&gt;count( $self-&gt;count + 1 );
        $self-&gt;yield('increment') unless $self-&gt;count &gt; 3;
    }
    no MooseX::Poe;</code></pre><h2>DESCRIPTION</h2>
<p>MooseX::POE::Meta::TraitObject is a role that is applied to the object base classe (usually Moose::Object) that implements a POE::Session.</p> <h2>METHODS</h2> <h3>get_session_id</h3>
<p>Get the internal POE Session ID, this is useful to hand to other POE aware functions.</p> <h3>yield</h3> <h3>call</h3> <h3>delay</h3> <h3>alarm</h3> <h3>alarm_add</h3> <h3>delay_add</h3> <h3>alarm_set</h3> <h3>alarm_adjust</h3> <h3>alarm_remove</h3> <h3>alarm_remove_all</h3> <h3>delay_set</h3> <h3>delay_adjust</h3>
<p>A cheap alias for the same POE::Kernel function which will gurantee posting to the object's session.</p> <h3>STARTALL</h3>
<p>Along similar lines to Moose's &quot;BUILDALL&quot; method which calls all the &quot;BUILD&quot; methods, this function will call all the &quot;START&quot; methods in your inheritance hierarchy automatically when POE first runs your session. (This corresponds to the &quot;_start&quot; event from POE.)</p> <h3>STOPALL</h3>
<p>Along similar lines to &quot;STARTALL&quot;, but for &quot;STOP&quot; instead.</p> <h3>START</h3> <h3>STOP</h3> <h3>DEFAULT</h3> <h3>CHILD</h3> <h3>PARENT</h3>   <h2>AUTHORS</h2>
<ul> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Ash Berlin &lt;ash@cpan.org&gt;</li> <li>Chris Williams &lt;chris@bingosnet.co.uk&gt;</li> <li>Yuval (nothingmuch) Kogman</li> <li>Torsten Raudssus &lt;torsten@raudssus.de&gt; &lt;http://www.raudssus.de/&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by Chris Prather, Ash Berlin, Chris Williams, Yuval Kogman, Torsten Raudssus.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
