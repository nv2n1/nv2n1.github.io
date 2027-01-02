---
title: "failures(3)"
name: "failures"
section: "3"
letter: "f"
url: "/docs/linux/man/3-failures/"
description: "failures – Minimalist exception hierarchy generator"
---

<p>failures – Minimalist exception hierarchy generator</p> <h2>VERSION</h2>
<p>version 0.004</p> <h2>SYNOPSIS</h2>
<pre><code>    use failures qw/io::file io::network/;
    use Try::Tiny;
    use Safe::Isa; # for $_isa
    try {
        process_file or
            failure::io::file-&gt;throw("oops, something bad happened: $!");
    }
    catch {
        if   ( $_-&gt;$_isa("failure::io::file") ) {
            ...
        }
        elsif( $_-&gt;$_isa("failure::io") ) {
            ...
        }
        elsif( $_-&gt;$_isa("failure") ) {
            ...
        }
        else {
            ...
        }
    }</code></pre><h2>DESCRIPTION</h2>
<p>This module lets you define an exception hierarchy quickly and simply.</p>
<p>Here were my design goals:</p>
<ul> <li>minimalist interface</li> <li>80% of features in 20% of lines of code</li> <li>depend only on core modules (nearly achieved)</li> <li>support hierarchical error types</li> <li>identify errors types by name (class) not by parsing strings</li> <li>leave (possibly expensive) trace decisions to the thrower</li>
</ul>
<p>Currently, &quot;failures&quot; is implemented in under 70 lines of code.</p>
<p>Failure objects are implemented with Class::Tiny to allow easy subclassing (see custom::failures), but &quot;Class::Tiny&quot; only requires core modules, so other than that exception, the 'core only' goal is achieved.</p> <h2>USAGE</h2> <h3>Defining failure categories</h3>
<pre>    use failures qw/foo::bar foo::baz/;
</pre>
<p>This will define the following classes in the &quot;failure&quot; namespace:</p>
<ul> <li>&quot;failure&quot;</li> <li>&quot;failure::foo&quot;</li> <li>&quot;failure::foo::bar&quot;</li> <li>&quot;failure::foo::baz&quot;</li>
</ul>
<p>Subclasses inherit, so &quot;failure::foo::bar&quot; is-a &quot;failure::foo&quot; and &quot;failure::foo&quot; is-a &quot;failure&quot;.</p> <h3>Attributes</h3>
<p>A failure class has three attributes: &quot;msg&quot;, &quot;payload&quot;, and &quot;trace&quot;. Their usage is described below. Accessors exist for all three.</p> <h3>Throwing failures</h3>
<p>The &quot;throw&quot; method of a failure class takes a single, optional argument that modifies how failure objects are stringified.</p>
<p>If no argument is given, a default message is generated if the object is stringified:</p>

<pre>    say failure::foo::bar-&gt;throw;
    # Caught failure::foo::bar
</pre>
<p>With a single, non-hash-reference argument, the argument is used for the &quot;msg&quot; attribute and is appended if the object is stringified.</p>

<pre>    say failure::foo::bar-&gt;throw(&quot;Ouch!&quot;);
    # Caught failure::foo::bar: Ouch!
</pre>
<p>With a hash reference argument, the &quot;msg&quot; key provides the string to append to the default error. If you have extra data to attach to the exception, use the &quot;payload&quot; key:</p>

<pre>    failure::foo::bar-&gt;throw({
        msg     =&gt; &quot;Ouch!&quot;,
        payload =&gt; $extra_data,
    });
</pre>
<p>If an optional &quot;trace&quot; key is provided, it is appended if the object is stringified. To loosely emulate &quot;die&quot; and provide a simple filename and line number, use the &quot;failure-&gt;line_trace&quot; class method:</p>

<pre>    failure::foo::bar-&gt;throw({
        msg =&gt; &quot;Ouch!&quot;,
        trace =&gt; failure-&gt;line_trace,
    });
    # Caught failure::foo::bar: Ouch!
    #
    # Failure caught at &lt;FILENAME&gt; line &lt;NUMBER&gt;
</pre>
<p>To provide a trace just like the Carp module (including respecting @CARP_NOT) use the &quot;croak_trace&quot; or &quot;confess_trace&quot; class methods:</p>

<pre>    failure::foo::bar-&gt;throw({
        msg =&gt; &quot;Ouch!&quot;,
        trace =&gt; failure-&gt;croak_trace,
    });
    # Caught failure::foo::bar: Ouch!
    #
    # Failure caught at &lt;CALLING-FILENAME&gt; line &lt;NUMBER&gt;
    failure::foo::bar-&gt;throw({
        msg =&gt; &quot;Ouch!&quot;,
        trace =&gt; failure-&gt;confess_trace,
    });
    # Caught failure::foo::bar: Ouch!
    #
    # Failure caught at &lt;FILENAME&gt; line &lt;NUMBER&gt;
    #   [confess stack trace continues]
</pre>
<p>You can provide a &quot;trace&quot; key with any object that overrides stringification, like Devel::StackTrace:</p>

<pre>    failure::foo::bar-&gt;throw({
        msg =&gt; &quot;Ouch!&quot;,
        trace =&gt; Devel::StackTrace-&gt;new,
    });
    # Caught failure::foo::bar: Ouch!
    #
    # [stringified Devel::StackTrace object]
</pre> <h3>Catching failures</h3>
<p>Use Try::Tiny, of course. Within a catch block, you know that $_ is defined, but it still might be an unblessed reference or something that is risky to call &quot;isa&quot; on. If you load Safe::Isa, you get a code reference in $_isa that calls &quot;isa&quot; only on objects.</p>
<p>So catching looks like this:</p>

<pre>    use Try::Tiny;
    use Safe::Isa;
    try { ... }
    catch {
        if ( $_-&gt;$_isa(&quot;failure::foo&quot;) ) {
            # handle it
        }
    };
</pre>
<p>If you need to rethrow the exception, just use &quot;die&quot;:</p>

<pre>    elsif ( $_-&gt;$_isa(&quot;failure&quot;) ) {
        die $_;
    }
</pre> <h3>Overriding failure class behavior</h3>
<p>See custom::failures.</p> <h2>SEE ALSO</h2>
<p>There are many error/exception systems on CPAN. This one is designed to be minimalist.</p>
<p>If you have more complex or substantial needs, people I know and trust seem to be recommending:</p>
<ul> <li>Throwable — exceptions as a Moo/Moose role</li> <li>Throwable::X — Throwable extended with extra goodies</li>
</ul>
<p>Here are other modules I found that weren't appropriate for my needs or didn't suit my taste:</p>
<ul> <li>Class::Throwable — no hierarchy and always builds a full stack trace</li> <li>Error::Tiny — blends Try::Tiny and a trivial exception base class</li> <li>Exception::Base — complexity on par with Exception::Class, but highly optimized for speed</li> <li>Exception::Class — once highly recommended, but even the author now suggests Throwable</li> <li>Exception::Simple — very simple, but always uses &quot;caller&quot; and has no hierarchy</li> <li>Exception::Tiny — not bad, but always uses &quot;caller&quot; and setting up a hierarchy requires extra work</li> <li>Ouch — simple, well-thought out, but no hierarchy; also cutesy function names</li>
</ul>
<p>Here are some that I'm very dubious about:</p>
<ul> <li>Err — alpha since 2012</li> <li>Error — no longer recommended by maintainer</li> <li>errors — &quot;still under design&quot; since 2009</li> <li>Exception — dates back to 1996 and undocumented</li>
</ul> <h2>SUPPORT</h2> <h3>Bugs / Feature Requests</h3>
<p>Please report any bugs or feature requests through the issue tracker at &lt;https://github.com/dagolden/failures/issues&gt;. You will be notified automatically of any progress on your issue.</p> <h3>Source Code</h3>
<p>This is open source software. The code repository is available for public review and contribution under the terms of the license.</p>
<p>&lt;https://github.com/dagolden/failures&gt;</p>

<pre>  git clone https://github.com/dagolden/failures.git
</pre> <h2>AUTHOR</h2>
<p>David Golden &lt;dagolden@cpan.org&gt;</p> <h2>CONTRIBUTOR</h2>
<p>Michael Jemmeson &lt;mjemmeson@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2013 by David Golden.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
