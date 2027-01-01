---
title: "Template::Stash::Context(3)"
name: "template-stash-context"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template-stash-context/"
description: "Template::Stash::Context – Experimetal stash allowing list/scalar context definition"
---

<p>Template::Stash::Context – Experimetal stash allowing list/scalar context definition</p> <h2>SYNOPSIS</h2>
<pre><code>    use Template;
    use Template::Stash::Context;
    my $stash = Template::Stash::Context-&gt;new(\%vars);
    my $tt2   = Template-&gt;new({ STASH =&gt; $stash });</code></pre><h2>DESCRIPTION</h2>
<p>This is an alternate stash object which includes a patch from Craig Barratt to implement various new virtual methods to allow dotted template variable to denote if object methods and subroutines should be called in scalar or list context. It adds a little overhead to each stash call and I'm a little wary of applying that to the core default stash without investigating the effects first. So for now, it's implemented as a separate stash module which will allow us to test it out, benchmark it and switch it in or out as we require.</p>
<p>This is what Craig has to say about it:</p>
<p>Here's a better set of features for the core. Attached is a new version of Stash.pm (based on TT2.02) that:</p>
<p>* supports the special op &quot;scalar&quot; that forces scalar context on function calls, eg:</p>

<pre>    cgi.param(&quot;foo&quot;).scalar
</pre>
<p>calls cgi.param(&quot;foo&quot;) in scalar context (unlike my wimpy scalar op from last night). Array context is the default.</p>
<p>With non-function operands, scalar behaves like the perl version (eg: no-op for scalar, size for arrays, etc).</p>
<p>* supports the special op &quot;ref&quot; that behaves like the perl ref. If applied to a function the function is not called. Eg:</p>

<pre>    cgi.param(&quot;foo&quot;).ref
</pre>
<p>does *not* call cgi.param and evaluates to &quot;CODE&quot;. Similarly, HASH.ref, ARRAY.ref return what you expect.</p>
<p>* adds a new scalar and list op called &quot;array&quot; that is a no-op for arrays and promotes scalars to one-element arrays.</p>
<p>* allows scalar ops to be applied to arrays and hashes in place, eg: <b>ARRAY.repeat</b>(3) repeats each element in place.</p>
<p>* allows list ops to be applied to scalars by promoting the scalars to one-element arrays (like an implicit &quot;array&quot;). So you can do things like SCALAR.size, SCALAR.join and get a useful result.</p>
<p>This also means you can now use x.0 to safely get the first element whether x is an array or scalar.</p>
<p>The new Stash.pm passes the TT2.02 test suite. But I haven't tested the new features very much. One nagging implementation problem is that the &quot;scalar&quot; and &quot;ref&quot; ops have higher precedence than user variable names.</p> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;abw@wardley.org&gt;</p>
<p>&lt;http://wardley.org/&gt;</p> <h2>VERSION</h2>
<p>1.63, distributed as part of the Template Toolkit version 3.100, released on 30 March 2020.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1996-2022 Andy Wardley. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Template::Stash</p>
