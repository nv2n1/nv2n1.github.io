---
title: "Data::Compare(3)"
name: "data-compare"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-compare/"
description: "Data::Compare – compare perl data structures"
---

<p>Data::Compare – compare perl data structures</p> <h2>SYNOPSIS</h2>
<pre><code>    use Data::Compare;
    my $h1 = { 'foo' =&gt; [ 'bar', 'baz' ],  'FOO' =&gt; [ 'one', 'two' ] };
    my $h2 = { 'foo' =&gt; [ 'bar', 'barf' ], 'FOO' =&gt; [ 'one', 'two' ] };
    my @a1 = ('one', 'two');
    my @a2 = ('bar', 'baz');
    my %v = ( 'FOO', \@a1, 'foo', \@a2 );
    # simple procedural interface
    print 'structures of $h1 and \%v are ',
      Compare($h1, \%v) ? "" : "not ", "identical.\n";
    print 'structures of $h1 and $h2 are ',
      Compare($h1, $h2, { ignore_hash_keys =&gt; [qw(foo)] }) ? '' : 'not ',
      "close enough to identical.\n";
    # OO usage
    my $c = new Data::Compare($h1, \%v);
    print 'structures of $h1 and \%v are ',
      $c-&gt;Cmp ? "" : "not ", "identical.\n";
    # or
    my $c = new Data::Compare;
    print 'structures of $h and \%v are ',
      $c-&gt;Cmp($h1, \%v) ? "" : "not ", "identical.\n";</code></pre><h2>DESCRIPTION</h2>
<p>Compare two perl data structures recursively. Returns 0 if the structures differ, else returns 1.</p>
<p>A few data types are treated as special cases:</p>
<dl> 
<dt>Scalar::Properties objects</dt> 
<dd>This has been moved into a plugin, although functionality remains the same as with the previous version. Full documentation is in Data::Compare::Plugins::Scalar::Properties.</dd> 
<dt>Compiled regular expressions, eg qr/foo/</dt> 
<dd>These are stringified before comparison, so the following will match:  <pre>    $r = qr/abc/i;
    $s = qr/abc/i;
    Compare($r, $s);
    </pre> <p>and the following won't, despite them matching *exactly* the same text:</p>  <pre>    $r = qr/abc/i;
    $s = qr/[aA][bB][cC]/;
    Compare($r, $s);
    </pre> <p>Sorry, that's the best we can do.</p> </dd> 
<dt>CODE and GLOB references</dt> 
<dd>These are assumed not to match unless the references are identical - ie, both are references to the same thing.</dd>
</dl>
<p>You may also customise how we compare structures by supplying options in a hashref as a third parameter to the &quot;Compare()&quot; function. This is not yet available through the OO-ish interface. These options will be in force for the *whole* of your comparison, so will apply to structures that are lurking deep down in your data as well as at the top level, so beware!</p>
<dl> 
<dt>ignore_hash_keys</dt> 
<dd>an arrayref of strings. When comparing two hashes, any keys mentioned in this list will be ignored.</dd>
</dl> <h2>CIRCULAR STRUCTURES</h2>
<p>Comparing a circular structure to itself returns true:</p>

<pre>    $x = \$y;
    $y = \$x;
    Compare([$x, $y], [$x, $y]);
</pre>
<p>And on a sort-of-related note, if you try to compare insanely deeply nested structures, the module will spit a warning. For this to affect you, you need to go around a hundred levels deep though, and if you do that you have bigger problems which I can't help you with ;-)</p> <h2>PLUGINS</h2>
<p>The module takes plug-ins so you can provide specialised routines for comparing your own objects and data-types. For details see Data::Compare::Plugins.</p>
<p>Plugins are *not* available when running in &quot;taint&quot; mode. You may also make it not load plugins by providing an empty list as the argument to <b>import()</b> - ie, by doing this:</p>

<pre>    use Data::Compare ();
</pre>
<p>A couple of functions are provided to examine what goodies have been made available through plugins:</p>
<dl> 
<dt>plugins</dt> 
<dd>Returns a structure (a hash ref) describing all the comparisons made available through plugins. This function is *not* exported, so should be called as <b>Data::Compare::plugins()</b>. It takes no parameters.</dd> 
<dt>plugins_printable</dt> 
<dd>Returns formatted text</dd>
</dl> <h2>EXPORTS</h2>
<p>For historical reasons, the <b>Compare()</b> function is exported. If you don't want this, then pass an empty list to <b>import()</b> as explained under PLUGINS. If you want no export but do want plugins, then pass the empty list, and then call the register_plugins class method:</p>

<pre>    use Data::Compare ();
    Data::Compare-&gt;register_plugins;
</pre>
<p>or you could call it as a function if that floats your boat.</p> <h2>SOURCE CODE REPOSITORY</h2>
<p>&lt;git://github.com/DrHyde/perl-modules-Data-Compare.git&gt;</p> <h2>BUGS</h2>
<p>Plugin support is not quite finished (see the the Github issue #5 &lt;http://github.com/DrHyde/perl-modules-Data-Compare/issues/5&gt; for details) but is usable. The missing bits are bells and whistles rather than core functionality.</p>
<p>Plugins are unavailable if you can't change to the current directory. This might happen if you started your process as a priveleged user and then dropped priveleges. If this affects you, please supply a portable patch with tests.</p>
<p>Bug reports should be made on Github or by email.</p> <h2>AUTHOR</h2>
<p>Fabien Tassin &lt;fta@sofaraway.org&gt;</p>
<p>Portions by David Cantrell &lt;david@cantrell.org.uk&gt;</p> <h2>COPYRIGHT and LICENCE</h2>
<p>Copyright (c) 1999-2001 Fabien Tassin. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>Some parts copyright 2003 - 2023 David Cantrell.</p>
<p>Seeing that Fabien seems to have disappeared, David Cantrell has become a co-maintainer so he can apply needed patches. The licence, of course, remains the same. As the &quot;perl licence&quot; is &quot;Artistic or GPL, your choice&quot;, you can find them as the files ARTISTIC.txt and GPL2.txt in the distribution.</p> <h2>SEE ALSO</h2>
<p>Test::Deep::NoTest</p>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b><a href="/docs/linux/man/1-perlref/">perlref</a></b>(1)</p>
