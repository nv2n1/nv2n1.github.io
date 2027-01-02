---
title: "MooX::Rebuild(3)"
name: "moox-rebuild"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moox-rebuild/"
description: "MooX::Rebuild – Rebuild your Moo objects."
---

<p>MooX::Rebuild – Rebuild your Moo objects.</p> <h2>SYNOPSIS</h2>
<pre><code>    package Foo;
    use Moo;
    with 'MooX::Rebuild';
    has get_bar =&gt; (
        is       =&gt; 'ro',
        init_arg =&gt; 'bar',
    );
    
    my $foo1 = Foo-&gt;new( bar =&gt; 'lala' );
    my $foo2 = $foo1-&gt;rebuild();
    print $foo2-&gt;get_bar(); # lala</code></pre><h2>DESCRIPTION</h2>
<p>Make copies of Moo objects using the same arguments used to create the original objects.</p>
<p>This Moo role depends on, and uses, the MooX::BuildArgs role in order to capture the original arguments used to create an object.</p> <h2>METHODS</h2> <h3>rebuild</h3>
<pre>    my $clone   = $object-&gt;rebuild();
    my $similar = $object-&gt;rebuild( %extra_args );
</pre>
<p>Creates a new instance in the same class as the source object and using the same arguments used to make the source object.</p> <h2>SEE ALSO</h2>
<ul> <li>MooX::BuildArgs</li> <li>MooX::BuildArgsHooks</li> <li>MooX::MethodProxyArgs</li> <li>MooX::SingleArg</li>
</ul> <h2>SUPPORT</h2>
<p>See &quot;SUPPORT&quot; in MooX::BuildArgs.</p> <h2>AUTHORS</h2>
<p>See &quot;AUTHORS&quot; in MooX::BuildArgs.</p> <h2>LICENSE</h2>
<p>See &quot;LICENSE&quot; in MooX::BuildArgs.</p>
