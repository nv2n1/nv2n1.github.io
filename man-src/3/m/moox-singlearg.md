---
title: "MooX::SingleArg(3)"
name: "moox-singlearg"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moox-singlearg/"
description: "MooX::SingleArg – Support single-argument instantiation."
---

<p>MooX::SingleArg – Support single-argument instantiation.</p> <h2>SYNOPSIS</h2>
<pre><code>    package Foo;
    use Moo;
    with 'MooX::SingleArg';
    Foo-&gt;single_arg('bar');
    has bar =&gt; ( is=&gt;'ro' );
    
    my $foo = Foo-&gt;new( 'goo' );
    print $foo-&gt;bar(); # goo</code></pre><h2>CLASS ARGUMENTS</h2> <h3>single_arg</h3>
<pre>    __PACKAGE__-&gt;single_arg( 'foo' );
</pre>
<p>Use this to declare the &quot;init_arg&quot; of the single argument.</p> <h3>force_single_arg</h3>
<pre>    __PACKAGE__-&gt;force_single_arg( 1 );
</pre>
<p>Causes single-argument processing to happen even if a hashref is passed in as the single argument.</p> <h2>CLASS METHODS</h2> <h3>has_single_arg</h3>
<p>Returns true if &quot;single_arg&quot; has been called.</p> <h2>SEE ALSO</h2>
<ul> <li>MooX::BuildArgs</li> <li>MooX::BuildArgsHooks</li> <li>MooX::MethodProxyArgs</li> <li>MooX::Rebuild</li>
</ul> <h2>SUPPORT</h2>
<p>See &quot;SUPPORT&quot; in MooX::BuildArgs.</p> <h2>AUTHORS</h2>
<p>See &quot;AUTHORS&quot; in MooX::BuildArgs.</p> <h2>LICENSE</h2>
<p>See &quot;LICENSE&quot; in MooX::BuildArgs.</p>
