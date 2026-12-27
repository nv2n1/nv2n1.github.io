---
title: "autodie::Scope::Guard(3)"
name: "autodie-scope-guard"
section: "3"
letter: "a"
url: "/docs/linux/man/3-autodie-scope-guard/"
description: "autodie::Scope::Guard – Wrapper class for calling subs at end of scope"
---

<p>autodie::Scope::Guard – Wrapper class for calling subs at end of scope</p> <h2>SYNOPSIS</h2>
<pre><code>    use autodie::Scope::Guard;
    $^H{'my-key'} = autodie::Scope::Guard-&gt;new(sub {
        print "Hallo world\n";
    });</code></pre><h2>DESCRIPTION</h2>
<p>This class is used to bless perl subs so that they are invoked when they are destroyed. This is mostly useful for ensuring the code is invoked at end of scope. This module is not a part of autodie's public API.</p>
<p>This module is directly inspired by chocolateboy's excellent Scope::Guard module.</p> <h3>Methods</h3>
<p><i>new</i></p>

<pre>  my $hook = autodie::Scope::Guard-&gt;new(sub {});
</pre>
<p>Creates a new &quot;autodie::Scope::Guard&quot;, which will invoke the given sub once it goes out of scope (i.e. its DESTROY handler is called).</p> <h2>AUTHOR</h2>
<p>Copyright 2008-2009, Paul Fenwick &lt;pjf@perltraining.com.au&gt;</p> <h2>LICENSE</h2>
<p>This module is free software. You may distribute it under the same terms as Perl itself.</p>
