---
title: "MooX::BuildArgs(3)"
name: "moox-buildargs"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moox-buildargs/"
description: "MooX::BuildArgs – Save instantiation arguments for later use."
---

<p>MooX::BuildArgs – Save instantiation arguments for later use.</p> <h2>SYNOPSIS</h2>
<pre><code>    package Foo;
    use Moo;
    with 'MooX::BuildArgs';
    has bar =&gt; (is =&gt; 'ro');
    
    my $foo = Foo-&gt;new( bar =&gt; 32 );
    print $foo-&gt;build_args-&gt;{bar}; # 32</code></pre><h2>DESCRIPTION</h2>
<p>It is often useful to be able to access the arguments that were used to create an object in their unadulterated form, before any coercions or init_args have changed them. This Moo role provides the arguments via the &quot;build_args&quot; attribute.</p>
<p>Note that no attempt is made to weaken the args. So, if you use this module and you have attributes with &quot;weak_ref&quot; set the references will not be weakened within &quot;build_args&quot;.</p> <h2>ATTRIBUTES</h2> <h3>build_args</h3>
<pre>    my $args_hashref = $object-&gt;build_args();
</pre>
<p>Returns a hashref containing the captured arguments.</p> <h2>SEE ALSO</h2>
<ul> <li>MooX::BuildArgsHooks</li> <li>MooX::MethodProxyArgs</li> <li>MooX::Rebuild</li> <li>MooX::SingleArg</li>
</ul> <h2>SUPPORT</h2>
<p>Please submit bugs and feature requests to the MooX-BuildArgs GitHub issue tracker:</p>
<p>&lt;https://github.com/bluefeet/MooX-BuildArgs/issues&gt;</p> <h2>AUTHORS</h2>
<pre>    Aran Clary Deltac &lt;bluefeet@gmail.com&gt;
    Peter Pentchev &lt;roam@ringlet.net&gt;
    Mohammad S Anwar &lt;mohammad.anwar@yahoo.com&gt;
</pre> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
