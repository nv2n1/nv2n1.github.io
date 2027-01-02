---
title: "ex::monkeypatched(3)"
name: "ex-monkeypatched"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ex-monkeypatched/"
description: "ex::monkeypatched – Experimental API for safe monkey-patching"
---

<p>ex::monkeypatched – Experimental API for safe monkey-patching</p> <h2>SYNOPSIS</h2>
<pre><code>    use ex::monkeypatched 'Third::Party::Class' =&gt; (
        clunk =&gt; sub { ... },
        eth   =&gt; sub { ... },
    );
    use Foo::TopLevel; # provides Foo::Bar, which isn't a module
    use ex::monkeypatched -norequire =&gt; 'Foo::Bar' =&gt; (
        thwapp =&gt; sub { ... },
        urkk   =&gt; sub { ... },
    );</code></pre><h2>BACKGROUND</h2>
<p>The term &quot;monkey patching&quot; describes injecting additional methods into a class whose implementation you don't control. If done without care, this is dangerous; the problematic case arises when:</p>
<ul> <li>You add a method to a class;</li> <li>A newer version of the monkey-patched class adds another method <i>of the</i> <i>same name</i></li> <li>And uses that new method in some other part of its own implementation.</li>
</ul>
<p>&quot;ex::monkeypatched&quot; lets you do this sort of monkey-patching safely: before it injects a method into the target class, it checks whether the class already has a method of the same name. If it finds such a method, it throws an exception (at compile-time with respect to the code that does the injection).</p>
<p>See &lt;http://aaroncrane.co.uk/talks/monkey_patching_subclassing/&gt; for more details.</p> <h2>DESCRIPTION</h2>
<p>&quot;ex::monkeypatched&quot; injects methods when you &quot;use&quot; it. There are two ways to invoke it with &quot;use&quot;: one is easy but inflexible, and the other is more flexible but also more awkward.</p>
<p>In the easy form, your &quot;use&quot; call should supply the name of a class to patch, and a listified hash from method names to code references implementing those methods:</p>

<pre>    use ex::monkeypatched 'Some::Class' =&gt; (
        m1 =&gt; sub { ... },  # $x-&gt;m1 on Some::Class will now run this
        m2 =&gt; sub { ... },  # $x-&gt;m2 on Some::Class will now run this
    );
</pre>
<p>In the flexible form, your &quot;use&quot; call supplies a single hashref saying what methods to create. That last example can be done exactly like this:</p>

<pre>    use ex::monkeypatched { class =&gt; 'Some::Class', methods =&gt; {
        m1 =&gt; sub { ... },  # $x-&gt;m1 on Some::Class will now run this
        m2 =&gt; sub { ... },  # $x-&gt;m2 on Some::Class will now run this
    } };
</pre>
<p>However, this flexible form also lets you add a method of a single name to several classes at once:</p>

<pre>    use ex::monkeypatched { method =&gt; 'm3', implementations =&gt; {
        'Some::BaseClass'     =&gt; sub { ... },
        'Some::Subclass::One' =&gt; sub { ... }
        'Some::Subclass::Two' =&gt; sub { ... },
    } };
</pre>
<p>This is helpful when you want to provide a method for several related classes, with a different implementation in each of them.</p>
<p>The classes to be patched will normally be loaded automatically before any patching is done (thus ensuring that all their base classes are also loaded).</p>
<p>That doesn't work when you're trying to modify a class which can't be loaded directly; for example, the XML::LibXML CPAN distribution provides a class named &quot;XML::LibXML::Node&quot;, but trying to &quot;use XML::LibXML::Node&quot; fails. In that situation, you can tell &quot;ex::monkeypatched&quot; not to load the original class:</p>

<pre>    use ex::monkeypatched -norequire =&gt; 'XML::LibXML::Node' =&gt; (
        clunk =&gt; sub { ... },
        eth   =&gt; sub { ... },
    );
    # Equivalently:
    use ex::monkeypatched -norequire =&gt; {
        class   =&gt; 'XML::LibXML::Node',
        methods =&gt; {
            clunk =&gt; sub { ... },
            eth   =&gt; sub { ... },
        },
    };
</pre>
<p>Alternatively, you can inject methods after a class has already been loaded, using the &quot;inject&quot; method:</p>

<pre>    use ex::monkeypatched;
    ex::monkeypatched-&gt;inject('XML::LibXML::Node' =&gt; (
        clunk =&gt; sub { ... },
        eth   =&gt; sub { ... },
    );
    # Equivalently:
    ex::monkeypatched-&gt;inject({ class =&gt; 'XML::LibXML::Node', methods =&gt; {
        clunk =&gt; sub { ... },
        eth   =&gt; sub { ... },
    }});
</pre>
<p>Neither of these approaches (&quot;-norequire&quot; and &quot;inject&quot;) loads the class in question, so when you use them, &quot;ex::monkeypatched&quot; is unable to guarantee that all the target class's methods have been loaded at the point the new methods are injected.</p>
<p>The &quot;ex::&quot; prefix on the name of this module indicates that its API is still considered experimental. However, the underlying code has been in use in production for an extended period, and seems to be reliable.</p> <h2>CAVEATS</h2>
<p>If the class you're monkeying around in uses &quot;AUTOLOAD&quot; to implement some of its methods, and doesn't also implement its own &quot;can&quot; method to accurately report which method names are autoloaded, &quot;ex::monkeypatched&quot; will incorrectly assume that an autoloaded method does not exist. The solution is to fix the broken class; implementing &quot;AUTOLOAD&quot; but not &quot;can&quot; is always an error.</p> <h2>AUTHOR</h2>
<p>Aaron Crane &lt;arc@cpan.org&gt;</p> <h2>LICENCE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the terms of either the GNU General Public License version 2 or, at your option, the Artistic License.</p>
