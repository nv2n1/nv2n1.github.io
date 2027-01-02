---
title: "Catalyst::Component::ContextClosure(3)"
name: "catalyst-component-contextclosure"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-component-contextclosure/"
description: "Catalyst::Component::ContextClosure – Moose Role for components which need to close over the $ctx, without leaking"
---

<p>Catalyst::Component::ContextClosure – Moose Role for components which need to close over the $ctx, without leaking</p> <h2>SYNOPSIS</h2>
<pre><code>    package MyApp::Controller::Foo;
    use Moose;
    use namespace::clean -except =&gt; 'meta';
    BEGIN {
        extends 'Catalyst::Controller';
        with 'Catalyst::Component::ContextClosure';
    }
    sub some_action : Local {
        my ($self, $ctx) = @_;
        $ctx-&gt;stash(a_closure =&gt; $self-&gt;make_context_closure(sub {
            my ($ctx) = @_;
            $ctx-&gt;response-&gt;body('body set from closure');
        }, $ctx));
    }</code></pre><h2>DESCRIPTION</h2>
<p>A common problem with stashing a closure, that closes over the Catalyst context (often called $ctx or $c), is the circular reference it creates, as the closure holds onto a reference to context, and the context holds a reference to the closure in its stash. This creates a memory leak, unless you always carefully weaken the closures context reference.</p>
<p>This role provides a convenience method to create closures, that closes over $ctx.</p> <h2>METHODS</h2> <h3>make_context_closure ($closure, $ctx)</h3>
<p>Returns a code reference, that will invoke $closure with a weakened reference to $ctx. All other parameters to the returned code reference will be passed along to $closure.</p> <h2>SEE ALSO</h2>
<p>Catalyst::Component</p>
<p>Catalyst::Controller</p>
<p>CatalystX::LeakChecker</p> <h2>COPYRIGHT</h2>
<p>This library is free software. You can redistribute it and/or modify it under the same terms as Perl itself.</p>
