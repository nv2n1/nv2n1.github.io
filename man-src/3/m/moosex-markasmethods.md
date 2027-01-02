---
title: "MooseX::MarkAsMethods(3)"
name: "moosex-markasmethods"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-markasmethods/"
description: "MooseX::MarkAsMethods – Mark overload code symbols as methods"
---

<p>MooseX::MarkAsMethods – Mark overload code symbols as methods</p> <h2>VERSION</h2>
<p>This document describes version 0.15 of MooseX::MarkAsMethods - released May 30, 2012 as part of MooseX-MarkAsMethods.</p> <h2>SYNOPSIS</h2>
<pre><code>    package Foo;
    use Moose;
    # mark overloads as methods and wipe other non-methods
    use MooseX::MarkAsMethods autoclean =&gt; 1;
    # define overloads, etc as normal
    use overload '""' =&gt; sub { shift-&gt;stringify };
    package Baz;
    use Moose::Role;
    use MooseX::MarkAsMethods autoclean =&gt; 1;
    # overloads defined in a role will "just work" when the role is
    # composed into a class; they MUST use the anon-sub style invocation
    use overload '""' =&gt; sub { shift-&gt;stringify };
    # additional methods generated outside Class::MOP/Moose can be marked, too
    use constant foo =&gt; 'bar';
    __PACKAGE__-&gt;meta-&gt;mark_as_method('foo');
    package Bar;
    use Moose;
    # order is important!
    use namespace::autoclean;
    use MooseX::MarkAsMethods;
    # ...</code></pre><h2>DESCRIPTION</h2>
<p>MooseX::MarkAsMethods allows one to easily mark certain functions as Moose methods. This will allow other packages such as namespace::autoclean to operate without blowing away your overloads. After using MooseX::MarkAsMethods your overloads will be recognized by Class::MOP as being methods, and class extension as well as composition from roles with overloads will &quot;just work&quot;.</p>
<p>By default we check for overloads, and mark those functions as methods.</p>
<p>If &quot;autoclean =&amp;gt; 1&quot; is passed to import on using this module, we will invoke namespace::autoclean to clear out non-methods.</p> <h2>TRAITS APPLIED</h2>
<p>Using this package causes a trait to be applied to your metaclass (for both roles and classes), that provides a <b>mark_as_method()</b> method. You can use this to mark newly generated methods at runtime (e.g. during class composition) that some other package has created for you.</p>
<p><b>mark_as_method()</b> is invoked with one or more names to mark as a method. We die on any error (e.g. name not in symbol table, already a method, etc). e.g.</p>

<pre>    __PACKAGE__-&gt;meta-&gt;mark_as_method('newly_generated');
</pre>
<p>e.g. say you have some sugar from another package that creates accessors of some sort; you could mark them as methods via a method modifier:</p>

<pre>    # called as __PACKAGE__-&gt;foo_generator('name', ...)
    after 'foo_generator' =&gt; sub {
        shift-&gt;meta-&gt;mark_as_method(shift);
    };
</pre> <h2>IMPLICATIONS FOR ROLES</h2>
<p>Using MooseX::MarkAsMethods in a role will cause Moose to track and treat your overloads like any other method defined in the role, and things will &quot;just work&quot;. That's it.</p>
<p>Except... note that due to the way overloads, roles, and Moose work, you'll need to use the coderef or anonymous subroutine approach to overload declaration, or things will not work as you expect. Remember, we're talking about _methods_ here, so we need to make it easy for overload to find the right method. The easiest (and supported) way to do this is to create an anonymous sub to wrap the overload method.</p>
<p>That is, this will work:</p>

<pre>    # note method resolution, things will &quot;just work&quot;
    use overload '&quot;&quot;' =&gt; sub { shift-&gt;stringify };
</pre>
<p>...and this will not:</p>

<pre>    use overload '&quot;&quot;' =&gt; 'stringify';
</pre>
<p>...and will result in an error message like:</p>

<pre>    # wah-wah
    Can't resolve method &quot;???&quot; overloading &quot;&quot;&quot;&quot; in package &quot;overload&quot;
</pre> <h2>CAVEATS</h2> <h3>Roles</h3>
<p>See the &quot;IMPLICATIONS FOR ROLES&quot; section, above.</p> <h3>meta-&gt;<b>mark_as_method()</b></h3>
<p><b>You almost certainly don't need or want to do this.</b> CMOP/Moose are fairly good about determining what is and what isn't a method, but not perfect. Before using this method, you should pause and think about why you need to.</p> <h3>namespace::autoclean</h3>
<p>As currently implemented, we run our &quot;method maker&quot; at the end of the calling package's compile scope (B::Hooks::EndOfScope). As namespace::autoclean does the same thing, it's important that if namespace::autoclean is used that it be used BEFORE MooseX::MarkAsMethods, so that its end_of_scope block is run after ours.</p>
<p>e.g.</p>

<pre>    # yes!
    use namespace::autoclean;
    use MooseX::MarkAsMethods;
    # no -- overloads will be removed
    use MooseX::MarkAsMethods;
    use namespace::autoclean;
</pre>
<p>The easiest way to invoke this module and clean out non-methods without having to worry about ordering is:</p>

<pre>    use MooseX::MarkAsMethods autoclean =&gt; 1;
</pre> <h2>SEE ALSO</h2>
<p>Please see those modules/websites for more information related to this module.</p>
<ul> <li>, , , ,</li> <li>.</li> <li> <br/> does allow for overload application from</li> <li>roles, but it does this by copying the overload symbols from the (not</li> <li>'ed role) the symbols handing overloads during class</li> <li>composition; we work by marking the overloads as methods and letting</li> <li>CMOP/Moose handle them.</li>
</ul> <h2>SOURCE</h2>
<p>The development version is on github at &lt;http://github.com/RsrchBoy/moosex-markasmethods&gt; and may be cloned from &lt;git://github.com/RsrchBoy/moosex-markasmethods.git&gt;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website https://github.com/RsrchBoy/moosex-markasmethods/issues</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>AUTHOR</h2>
<p>Chris Weyl &lt;cweyl@alumni.drew.edu&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2011 by Chris Weyl.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU Lesser General Public License, Version 2.1, February 1999
</pre> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 296:</dt> 
<dd>Nested L&lt;&gt; are illegal. Pretending inner one is X&lt;...&gt; so can continue looking for other errors. <p>Nested L&lt;&gt; are illegal. Pretending inner one is X&lt;...&gt; so can continue looking for other errors.</p> <p>Nested L&lt;&gt; are illegal. Pretending inner one is X&lt;...&gt; so can continue looking for other errors.</p> <p>Nested L&lt;&gt; are illegal. Pretending inner one is X&lt;...&gt; so can continue looking for other errors.</p> <p>Nested L&lt;&gt; are illegal. Pretending inner one is X&lt;...&gt; so can continue looking for other errors.</p> <p>Nested L&lt;&gt; are illegal. Pretending inner one is X&lt;...&gt; so can continue looking for other errors.</p> <p>Nested L&lt;&gt; are illegal. Pretending inner one is X&lt;...&gt; so can continue looking for other errors.</p> <p>Nested L&lt;&gt; are illegal. Pretending inner one is X&lt;...&gt; so can continue looking for other errors.</p> </dd> 
<dt>Around line 300:</dt> 
<dd>Nested L&lt;&gt; are illegal. Pretending inner one is X&lt;...&gt; so can continue looking for other errors. <p>Nested L&lt;&gt; are illegal. Pretending inner one is X&lt;...&gt; so can continue looking for other errors.</p> </dd> 
<dt>Around line 304:</dt> 
<dd>Nested L&lt;&gt; are illegal. Pretending inner one is X&lt;...&gt; so can continue looking for other errors. <p>Nested L&lt;&gt; are illegal. Pretending inner one is X&lt;...&gt; so can continue looking for other errors.</p> </dd> 
<dt>Around line 312:</dt> 
<dd>Nested L&lt;&gt; are illegal. Pretending inner one is X&lt;...&gt; so can continue looking for other errors. <p>Nested L&lt;&gt; are illegal. Pretending inner one is X&lt;...&gt; so can continue looking for other errors.</p> </dd> 
<dt>Around line 320:</dt> 
<dd>alternative text 'CMOP/Moose handle them.' contains non-escaped | or /</dd>
</dl>
