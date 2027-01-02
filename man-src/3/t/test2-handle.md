---
title: "Test2::Handle(3)"
name: "test2-handle"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-handle/"
description: "Test2::Handle – Base class for Test2 handles used in V# bundles."
---

<p>Test2::Handle – Base class for Test2 handles used in V# bundles.</p> <h2>DESCRIPTION</h2>
<p>This is what you interact with when you use the T2() function in a test that uses Test2::V1.</p> <h2>SYNOPSIS</h2>
<h3>RECOMMENDED</h3><pre><code>    use Test2::V1;
    my $handle = T2();
    $handle-&gt;ok(1, "Passing Test");</code></pre><h3>WITHOUT SUGAR</h3><pre><code>    use Test2::Handle();
    my $handle = Test2::Handle-&gt;new(base =&gt; 'Test2::V1::Base');
    $handle-&gt;ok(1, "Passing test");</code></pre><h2>METHODS</h2>
<p>Most methods are delegated to the base class provided at construction. There are however a few methods that are defined by this package itself.</p>
<dl> 
<dt>$base = $class_or_inst-&gt;DEFAULT_HANDLE_BASE</dt> 
<dd>Get the default handle base. This throws an exception on the base handle class, you should override it in a subclass.</dd> 
<dt>$base = $inst-&gt;HANDLE_BASE</dt> 
<dd>In this base class this method always throws an exception. In a subclass it should return the default base class to use for that subclass.</dd> 
<dt>$namespace = $inst-&gt;HANDLE_NAMESPACE</dt> 
<dd>Get the namespace used to store function we wrap as methods.</dd> 
<dt>@sub_names = $inst-&gt;HANDLE_SUBS</dt> 
<dd>Get a list of all subs available in the handle namespace.</dd> 
<dt>$inst-&gt;HANDLE_INCLUDE($package, @subs)</dt> 
<dd>Import the specified subs from the specified package into our internal namespace.</dd> 
<dt>$inst = $class-&gt;<b>import()</b></dt> 
<dd>Used to create a T2() sub in your namsepace at import.</dd> 
<dt>$inst-&gt;<b>init()</b></dt> 
<dd>Internally used to intialize and validate the handle object.</dd> 
<dt>AUTOLOAD</dt> 
<dd>Internally used to wrap functions as methods.</dd>
</dl> <h2>SOURCE</h2>
<p>The source code repository for Test2-Suite can be found at <i>https://github.com/Test-More/test-more/</i>.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright Chad Granum &lt;exodist@cpan.org&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See <i>http://dev.perl.org/licenses/</i></p>
