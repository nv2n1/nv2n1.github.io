---
title: "IO::Handle::Prototype::Fallback(3)"
name: "io-handle-prototype-fallback"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-handle-prototype-fallback/"
description: "IO::Handle::Prototype::Fallback – Create IO::Handle like objects using a set of callbacks."
---

<p>IO::Handle::Prototype::Fallback – Create IO::Handle like objects using a set of callbacks.</p> <h2>SYNOPSIS</h2>
<pre><code>    my $fh = IO::Handle::Prototype::Fallback-&gt;new(
        getline =&gt; sub {
            my $fh = shift;
            ...
        },
    );</code></pre><h2>DESCRIPTION</h2>
<p>This class provides a way to define a filehandle based on callbacks.</p>
<p>Fallback implementations are provided to the extent possible based on the provided callbacks, for both writing and reading.</p> <h2>SPECIAL CALLBACKS</h2>
<p>This class provides two additional methods on top of IO::Handle, designed to let you implement things with a minimal amount of baggage.</p>
<p>The fallback methods are all best implemented using these, though these can be implemented in terms of Perl's standard methods too.</p>
<p>However, to provide the most consistent semantics, it's better to do this:</p>

<pre>    IO::Handle::Prototype::Fallback-&gt;new(
        __read =&gt; sub {
            shift @array;
        },
    );
</pre>
<p>Than this:</p>

<pre>    IO::Handle::Prototype::Fallback-&gt;new(
        getline =&gt; sub {
            shift @array;
        },
    );
</pre>
<p>Because the fallback implementation of &quot;getline&quot; implements all of the extra crap you'd need to handle to have a fully featured implementation.</p>
<dl> 
<dt>__read</dt> 
<dd>Return a chunk of data of any size (could use $/ or not, it depends on you, unlike &quot;getline&quot; which probably <i>should</i> respect the value of $/). <p>This avoids the annoying &quot;substr&quot; stuff you need to do with &quot;read&quot;.</p> </dd> 
<dt>__write $string</dt> 
<dd>Write out a string. <p>This is like a simplified &quot;print&quot;, which can disregard $, and &quot;$\&quot; as well as multiple argument forms, and does not have the extra &quot;substr&quot; annoyance of &quot;write&quot; or &quot;syswrite&quot;.</p> </dd>
</dl> <h2>WRAPPING</h2>
<p>If you provide a <b>single</b> reading related callback (&quot;__read&quot;, &quot;getline&quot; or &quot;read&quot;) then your callback will be used to implement all of the other reading primitives using a string buffer.</p>
<p>These implementations handle $/ in all forms (&quot;undef&quot;, ref to number and string), all the funny calling conventions for &quot;read&quot;, etc.</p> <h2>FALLBACKS</h2>
<p>Any callback that can be defined purely in terms of other callbacks in a way will be added. For instance &quot;getc&quot; can be implemented in terms of &quot;read&quot;, &quot;say&quot; can be implemented in terms of &quot;print&quot;, &quot;print&quot; can be implemented in terms of &quot;write&quot;, &quot;write&quot; can be implemented in terms of &quot;print&quot;, etc.</p>
<p>None of these require special wrapping and will always be added if their dependencies are present.</p> <h2>GLOB OVERLOADING</h2>
<p>When overloaded as a glob a tied handle will be returned. This allows you to use the handle in Perl's IO builtins. For instance:</p>

<pre>    my $line = &lt;$fh&gt;
</pre>
<p>will not call the &quot;getline&quot; method natively, but the tied interface arranges for that to happen.</p>
