---
title: "POE::Component(3)"
name: "poe-component"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-component/"
description: "POE::Component – event driven objects or subsystems"
---

<p>POE::Component – event driven objects or subsystems</p> <h2>SYNOPSIS</h2>
<pre><code>See specific components.</code></pre><h2>DESCRIPTION</h2>
<p>POE &quot;components&quot; are event-driven modules that generally encapsulate mid- to high-level program features. For example, POE::Component::Client::DNS performs message-based asynchronous resolver lookups. POE::Component::Server::TCP is a basic asynchronous network server.</p>
<p>The POE::Component namespace was started as place for contributors to publish their POE-based modules without requiring coordination with the main POE distribution. The namespace predates the -X convention, otherwise you'd be reading about POEx instead.</p>
<p>As with many things in Perl, there is more than one way to implement component interfaces. Newer components sport OO interfaces, and some even use Moose, but older ones are solely message driven.</p> <h2>OBJECT ORIENTED COMPONENTS</h2>
<p>One way to create object-oriented components is to embed a POE::Session instance within an object. This is done by creating the session during the object's constructor, setting the session's alias to something unique, and saving a copy of the alias in the object.</p>

<pre>  package Asynchrotron;
  my $alias_index = 0;
  sub new {
    my $class = shift;
    my $self = bless {
      alias =&gt; __PACKAGE__ . &quot; &quot; . ++$alias_index;
    }, $class;
    POE::Session-&gt;create(
      object_states =&gt; [
        $self =&gt; {
          _start       =&gt; &quot;_poe_start&quot;,
          do_something =&gt; &quot;_poe_do_something&quot;,
        },
      ],
    );
    return $self;
  }
  sub _poe_start {
    $_[KERNEL]-&gt;alias_set($_[OBJECT]-&gt;{alias});
  }
</pre>
<p>The alias allows object methods to pass events into the session without having to store something about the session. The POE::Kernel <b>call()</b> transfers execution from the caller session's context into the component's session.</p>

<pre>  sub do_something {
    my $self = shift;
    print &quot;Inside the caller's session right now: @_\n&quot;;
    $poe_kernel-&gt;call($self-&gt;{alias}, &quot;do_something&quot;, @_);
  }
  sub _poe_do_something {
    my @args = @_[ARG0..$#_];
    print &quot;Inside the component's session now: @args\n&quot;;
    $_[OBJECT]{count}++;
  }
</pre>
<p>Both $_[HEAP] and $_[OBJECT] are visible within the component's session. $_[HEAP] can be used for ultra-private encapsulation, while $_[OBJECT] may be used for data visible by accessors.</p>

<pre>  sub get_count {
    my $self = shift;
    return $self-&gt;{count}; # $_[OBJECT]{count} above
  }
</pre>
<p>Too many sessions may bog down object creation and destruction, so avoid creating them for every object.</p> <h2>SEE ALSO</h2>
<p>The SEE ALSO section in POE contains a table of contents covering the entire POE distribution.</p>
<p>POE::Stage is a nascent project to formalize POE components, make POE::Kernel more object-oriented, and provide syntactic and semantic sugar for many common aspects of POE::Component development. It's also easier to type. Please investigate the project. Ideas and <i>tuits</i> are badly needed to help get the project off the ground.</p> <h2>TO DO</h2>
<p>Document the customary (but not mandatory!) process of creating and publishing a component.</p> <h2>AUTHORS &amp; COPYRIGHTS</h2>
<p>Each component is written and copyrighted separately.</p>
<p>Please see POE for more information about authors and contributors.</p>
