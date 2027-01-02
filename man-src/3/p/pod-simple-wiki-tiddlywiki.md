---
title: "Pod::Simple::Wiki::Tiddlywiki(3)"
name: "pod-simple-wiki-tiddlywiki"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-simple-wiki-tiddlywiki/"
description: "Pod::Simple::Wiki::Tiddlywiki – A class for creating Pod to Tiddlywiki wiki filters."
---

<p>Pod::Simple::Wiki::Tiddlywiki – A class for creating Pod to Tiddlywiki wiki filters.</p> <h2>SYNOPSIS</h2>
<p>This module isn't used directly. Instead it is called via "Pod::Simple::Wiki":</p><pre><code>    #!/usr/bin/perl -w
    use strict;
    use Pod::Simple::Wiki;
    my $parser = Pod::Simple::Wiki-&gt;new('tiddlywiki');
    ...</code></pre><p>Convert Pod to a Tiddlywiki wiki format using the installed "pod2wiki" utility:</p><pre><code>    pod2wiki --style tiddlywiki file.pod &gt; file.wiki</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;Pod::Simple::Wiki::Tiddlywiki&quot; module is used for converting Pod text to Wiki text.</p>
<p>Pod (Plain Old Documentation) is a simple markup language used for writing Perl documentation.</p>
<p>For an introduction to Tiddlywiki see: &lt;http://tiddlywiki.com/&gt;</p>
<p>This module isn't generally invoked directly. Instead it is called via &quot;Pod::Simple::Wiki&quot;. See the Pod::Simple::Wiki and pod2wiki documentation for more information.</p> <h2>METHODS</h2>
<p>Pod::Simple::Wiki::Tiddlywiki inherits all of the methods of &quot;Pod::Simple&quot; and &quot;Pod::Simple::Wiki&quot;. See Pod::Simple and Pod::Simple::Wiki for more details.</p>  <h2>SEE ALSO</h2>
<p>This module also installs a &quot;pod2wiki&quot; command line utility. See &quot;pod2wiki --help&quot; for details.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Submit a bugfix or test and your name will go here.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>Please refer to the DISCLAIMER OF WARRANTY in Pod::Simple::Wiki.</p> <h2>AUTHORS</h2>
<p>John McNamara jmcnamara@cpan.org</p>
<p>Ron Savage, ron@savage.net.au</p>
<p>Olivier 'dolmen' Mengu�</p> <h2>COPYRIGHT</h2>
<p>MMIII-MMXV, John McNamara.</p>
<p>All Rights Reserved. This module is free software. It may be used, redistributed and/or modified under the same terms as Perl itself.</p>
