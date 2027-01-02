---
title: "Catalyst::Component::InstancePerContext(3)"
name: "catalyst-component-instancepercontext"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-component-instancepercontext/"
description: "Catalyst::Component::InstancePerContext – Return a new instance a component on each request"
---

<p>Catalyst::Component::InstancePerContext – Return a new instance a component on each request</p> <h2>SYNOPSYS</h2>
<pre>    package MyComponent;
    use Moose;
    with 'Catalyst::Component::InstancePerContext';
    sub build_per_context_instance{
        my ($self, $c) = @_;
        # ... do your thing here
        return SomeModule-&gt;new(%args);
    }
</pre> <h2>REQUIRED METHODS</h2>
<p>Your consuming class <b>must</b> implement the following method.</p> <h3>build_per_context_instance</h3>
<p>The value returned by this call is what you will receive when you call $c-&gt;component('YourComponent').</p> <h2>PROVIDED METHODS</h2>
<p>This role will add the following method to your consuming class.</p> <h3>ACCEPT_CONTEXT</h3>
<p>If the context is not blessed, it will simple pass through the value of &quot;build_per_context_instance&quot;. If context is blessed it will look in the &quot;stash&quot; for an instance of the requested component and return that or, if the value is not found, the value returned by &quot;build_per_context_instance&quot; will be stored and return.</p>
<p>The idea behind this behavior is that a component can be built on a per-request basis, as the name of this module implies.</p> <h2>SEE ALSO</h2>
<p>Moose, Moose::Role, Catalyst::Component</p> <h2>AUTHOR</h2>
<p>Guillermo Roditi (groditi) &lt;groditi@cpan.org&gt;</p> <h2>LICENSE</h2>
<p>You may distribute this code under the same terms as Perl itself.</p>
