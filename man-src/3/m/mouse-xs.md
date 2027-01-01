---
title: "Mouse::XS(3)"
name: "mouse-xs"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mouse-xs/"
description: "Mouse::XS – A Mouse guts in XS"
---

<p>Mouse::XS – A Mouse guts in XS</p> <h2>VERSION</h2>
<p>This document describes Mouse version 2.0.0</p> <h2>DESCRIPTION</h2>
<p>Mouse has an optional XS implementation, which is automatically built and used if available. According to benchmarks, this is about 2 times faster than Mouse::PurePerl.</p> <h3>INSTALL</h3>
<p>The XS implementation are selected by default, but you can force it by passing the &quot;--xs&quot; option to <i>Makefile.PL</i>.</p>

<pre>    perl Makefile.PL --xs
</pre>
<p>If you do not want to build the XS implementation, you can pass the &quot;--pp&quot; option to <i>Makefile.PL</i>.</p>

<pre>    perl Makefile.PL --pp
</pre>
<p>Or if you use &quot;cpanm&quot; (&gt;= 1.7), you can give &quot;--pp&quot; option to &quot;cpanm&quot;.</p>

<pre>    cpanm --pp Mouse
</pre> <h3>The MOUSE_PUREPERL (or PERL_ONLY) environment variable</h3>
<p>It can be used to enable the use of Mouse::PurePerl in order to test and debug programs that use Mouse.</p> <h2>CAVEAT</h2>
<p>There are some Mouse::XS specific features.</p>
<dl> 
<dt>Mutating references to the return values of getters</dt> 
<dd>When you take a reference from Mouse getters, like &quot;$ref = \$obj-&gt;foo&quot;, the $ref refers &quot;\$obj-&gt;{foo}&quot;. That is, mutating $$ref also alters &quot;$obj-&gt;{foo}&quot;. The behavior may confuse you so you'd better avoid to take a reference directly from getters. <p>See &lt;https://rt.cpan.org/Ticket/Display.html?id=82945&gt; for details.</p> </dd>
</dl> <h2>DEPENDENCIES</h2>
<p>The XS implementation requires Perl 5.10.1 or later, and a C compiler.</p> <h2>SEE ALSO</h2>
<p>Mouse</p>
<p>Mouse::PurePerl</p>
