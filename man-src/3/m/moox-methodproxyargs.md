---
title: "MooX::MethodProxyArgs(3)"
name: "moox-methodproxyargs"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moox-methodproxyargs/"
description: "MooX::MethodProxyArgs – Invoke code to populate static arguments."
---

<p>MooX::MethodProxyArgs – Invoke code to populate static arguments.</p> <h2>SYNOPSIS</h2>
<pre><code>    package Foo;
    use Moo;
    with 'MooX::MethodProxyArgs';
    has bar =&gt; (
        is =&gt; 'ro',
    );
    
    package main;
    
    sub divide {
        my ($class, $number, $divisor) = @_;
        return $number / $divisor;
    }
    
    my $foo = Foo-&gt;new( bar =&gt; ['$proxy', 'main', 'divide', 10, 2 ] );
    
    print $foo-&gt;bar(); # 5</code></pre><h2>DESCRIPTION</h2>
<p>This module munges the class's input arguments by replacing any method proxy values found with the result of calling the methods.</p>
<p>This is done using Data::MethodProxy. See that module for more information on how method proxies work.</p> <h2>SEE ALSO</h2>
<ul> <li>MooX::BuildArgs</li> <li>MooX::BuildArgsHooks</li> <li>MooX::Rebuild</li> <li>MooX::SingleArg</li>
</ul> <h2>SUPPORT</h2>
<p>See &quot;SUPPORT&quot; in MooX::BuildArgs.</p> <h2>AUTHORS</h2>
<p>See &quot;AUTHORS&quot; in MooX::BuildArgs.</p> <h2>LICENSE</h2>
<p>See &quot;LICENSE&quot; in MooX::BuildArgs.</p>
