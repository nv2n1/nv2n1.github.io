---
title: "MooX::ShortHas(3)"
name: "moox-shorthas"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moox-shorthas/"
description: "MooX::ShortHas – shortcuts for common Moo has attribute configurations"
---

<p>MooX::ShortHas – shortcuts for common Moo has attribute configurations</p> <h2>VERSION</h2>
<p>version 1.202040</p> <h2>SYNOPSIS</h2>
<p>Instead of:</p><pre><code>    use Moo;
    
    has hro =&gt; is =&gt; ro =&gt; required =&gt; 1;
    has hlazy =&gt; is =&gt; lazy =&gt; builder =&gt; sub { 2 };
    has hrwp =&gt; is =&gt; rwp =&gt; required =&gt; 1;
    has hrw =&gt; is =&gt; rw =&gt; required =&gt; 1;</code></pre><p>You can now write:</p><pre><code>    use Moo;
    use MooX::ShortHas;
    
    ro "hro";
    lazy hlazy =&gt; sub { 2 };
    rwp "hrwp";
    rw "hrw";</code></pre><p>And options can be added or overridden by appending them:</p><pre><code>    ro hro_opt =&gt; required =&gt; 0;</code></pre><h2>DESCRIPTION</h2>
<p>Moo's &quot;has&quot; asks developers to repeat themselves a lot to set up attributes, and since its inceptions the most common configurations of attributes have crystallized through long usage.</p>
<p>This module provides sugar shortcuts that wrap around has under the appropriate names to reduce the effort of setting up an attribute to naming it with a shortcut.</p> <h2>EXPORTS</h2> <h3>ro, rwp, rw</h3>
<p>These three work the same, they convert a call like this:</p>

<pre>    ro $name =&gt; @extra_args;
</pre>
<p>To this corresponding has call:</p>

<pre>    has $name =&gt; is =&gt; ro =&gt; required =&gt; 1 =&gt; @extra_args;
</pre>
<p>The appending of extra args makes it easy to override the required if necessary.</p> <h3>lazy</h3>
<p>This one is slightly different than the others, as lazy arguments don't require a constructor value, but almost always want a builder of some kind:</p>

<pre>    lazy $name =&gt; @extra_args;
</pre>
<p>Corresponds to:</p>

<pre>    has $name =&gt; is =&gt; lazy =&gt; builder =&gt; @extra_args;
</pre>
<p>The first extra argument is thus expected to be any of the values appropriate for the builder option.</p> <h2>SEE ALSO</h2>
<ul> <li>Mu - automatically wraps this module into Moo</li> <li>Mu::Role - automatically wraps this module into Moo::Role</li> <li>Mus - Mu but with slightly more typing and strict constructors</li>
</ul> <h2>SUPPORT</h2> <h3>Bugs / Feature Requests</h3>
<p>Please report any bugs or feature requests through the issue tracker at &lt;https://github.com/wchristian/MooX-ShortHas/issues&gt;. You will be notified automatically of any progress on your issue.</p> <h3>Source Code</h3>
<p>This is open source software. The code repository is available for public review and contribution under the terms of the license.</p>
<p>&lt;https://github.com/wchristian/MooX-ShortHas&gt;</p>

<pre>  git clone https://github.com/wchristian/MooX-ShortHas.git
</pre> <h2>AUTHOR</h2>
<p>Christian Walde &lt;walde.christian@gmail.com&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Graham Knop &lt;haarg@haarg.org&gt;</li> <li>Zakariyya Mughal &lt;zaki.mughal@gmail.com&gt;</li> <li>mst - Matt S. Trout (cpan:MSTROUT) &lt;mst@shadowcat.co.uk&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>Christian Walde has dedicated the work to the Commons by waiving all of his or her rights to the work worldwide under copyright law and all related or neighboring legal rights he or she had in the work, to the extent allowable by law.</p>
<p>Works under CC0 do not require attribution. When citing the work, you should not imply endorsement by the author.</p>
