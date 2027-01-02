---
title: "Taint::Util(3)"
name: "taint-util"
section: "3"
letter: "t"
url: "/docs/linux/man/3-taint-util/"
description: "Taint::Util – Test for and flip the taint flag without regex matches or \"eval\""
---

<p>Taint::Util – Test for and flip the taint flag without regex matches or &quot;eval&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>    #!/usr/bin/env perl -T
    use Taint::Util;
    # eek!
    untaint $ENV{PATH};
    # $sv now tainted under taint mode (-T)
    taint(my $sv = "hlagh");
    # Untaint $sv again
    untaint $sv if tainted $sv;</code></pre><h2>DESCRIPTION</h2>
<p>Wraps perl's internal routines for checking and setting the taint flag and thus does not rely on regular expressions for untainting or odd tricks involving &quot;eval&quot; and &quot;kill&quot; for checking whether data is tainted, instead it checks and flips a flag on the scalar in-place.</p> <h2>FUNCTIONS</h2> <h3>tainted</h3>
<p>Returns a boolean indicating whether a scalar is tainted. Always false when not under taint mode.</p> <h3>taint &amp; untaint</h3>
<p>Taints or untaints given values, arrays will be flattened and their elements tainted, likewise with the values of hashes (keys can't be tainted, see perlsec). Returns no value (which evaluates to false).</p>

<pre>    untaint(%ENV);                  # Untaints the environment
    taint(my @hlagh = qw(a o e u)); # elements of @hlagh now tainted
</pre>
<p>References (being scalars) can also be tainted, a stringified reference reference raises an error where a tainted scalar would:</p>

<pre>    taint(my $ar = \@hlagh);
    system echo =&gt; $ar;      # err: Insecure dependency in system
</pre>
<p>This feature is used by perl internally to taint the blessed object &quot;qr//&quot; stringifies to.</p>

<pre>    taint(my $str = &quot;oh noes&quot;);
    my $re = qr/$str/;
    system echo =&gt; $re;      # err: Insecure dependency in system
</pre>
<p>This does not mean that tainted blessed objects with overloaded stringification via overload need return a tainted object since those objects may return a non-tainted scalar when stringified (see <i>t/usage.t</i> for an example). The internal handling of &quot;qr//&quot; however ensures that this holds true.</p>
<p>File handles can also be tainted, but this is pretty useless as the handle itself and not lines retrieved from it will be tainted, see the next section for details.</p>

<pre>    taint(*DATA);    # *DATA tainted
    my $ln = &lt;DATA&gt;; # $ln not tainted
</pre> <h2>About tainting in Perl</h2>
<p>Since this module is a low level interface that directly exposes the internal &quot;SvTAINTED*&quot; functions it also presents new and exciting ways for shooting yourself in the foot.</p>
<p>Tainting in Perl was always meant to be used for potentially hostile external data passed to the program. Perl is passed a soup of strings from the outside; it never receives any complex datatypes directly.</p>
<p>For instance, you might get tainted hash keys in %ENV or tainted strings from *STDIN, but you'll never get a tainted Hash reference or a tainted subroutine. Internally, the perl compiler sets the taint flag on external data in a select few functions mainly having to do with IO and string operations. For example, the &quot;ucfirst&quot; function will manually set a tainted flag on its newly created string depending on whether the original was tainted or not.</p>
<p>However, since Taint::Util is exposing some of perl's guts, things get more complex. Internally, tainting is implemented via perl's MAGIC facility, which allows you to attach attach magic to any scalar, but since perl doesn't liberally taint scalars it's there to back you up if you do.</p>
<p>You can taint(*DATA) and tainted(*DATA) will subsequently be true but if you read from the filehandle via &quot;&lt;DATA&gt;&quot; you'll get untainted data back. As you might have guessed this is completely useless.</p>
<p>The test file <i>t/usage.t</i> highlights some of these edge cases.</p>
<p>Back in the real world, the only reason tainting makes sense is because perl will back you up when you use it, e.g. it will slap your hand if you try to pass a tainted value to <b>system()</b>.</p>
<p>If you taint references, perl doesn't offer that protection, because it doesn't know anything about tainted references since it would never create one. The things that do work like the stringification of &quot;taint($t = [])&quot; (i.e. ARRAY(0x11a5d48)) being tainted only work incidentally.</p>
<p>But I'm not going to stop you. By all means, have at it! Just don't expect it to do anything more useful than warming up your computer.</p>
<p>See RT #53988 &lt;https://rt.cpan.org/Ticket/Display.html?id=53988&gt; for the bug that inspired this section.</p> <h2>EXPORTS</h2>
<p>Exports &quot;tainted&quot;, &quot;taint&quot; and &quot;untaint&quot; by default. Individual functions can be exported by specifying them in the &quot;use&quot; list, to export none use &quot;()&quot;.</p> <h2>HISTORY</h2>
<p>I wrote this when implementing re::engine::Plugin so that someone writing a custom regex engine with it wouldn't have to rely on perl regexps for untainting capture variables, which would be a bit odd.</p> <h2>SEE ALSO</h2>
<p>perlsec</p> <h2>AUTHOR</h2>
<p>Ævar Arnfjörð Bjarmason &lt;avar@cpan.org&gt;</p> <h2>LICENSE</h2>
<p>Copyright 2007-2010 Ævar Arnfjörð Bjarmason.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
