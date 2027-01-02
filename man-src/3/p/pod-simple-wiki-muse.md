---
title: "Pod::Simple::Wiki::Muse(3)"
name: "pod-simple-wiki-muse"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-simple-wiki-muse/"
description: "Pod::Simple::Wiki::Muse – A class for creating Pod to Muse wiki filters."
---

<p>Pod::Simple::Wiki::Muse – A class for creating Pod to Muse wiki filters.</p> <h2>SYNOPSIS</h2>
<p>This module isn't used directly. Instead it is called via "Pod::Simple::Wiki":</p><pre><code>    #!/usr/bin/perl -w
    use strict;
    use Pod::Simple::Wiki;
    my $parser = Pod::Simple::Wiki-&gt;new('muse');
    ...</code></pre><p>Convert Pod to a Muse wiki format using the installed "pod2wiki" utility:</p><pre><code>    pod2wiki --style muse file.pod &gt; file.wiki</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;Pod::Simple::Wiki::Muse&quot; module is used for converting Pod text to Wiki text.</p>
<p>Pod (Plain Old Documentation) is a simple markup language used for writing Perl documentation.</p>
<p>For an introduction to Muse see: &lt;http://www.gnu.org/software/emacs-muse/&gt;.</p>
<p>For a Muse parser you may want to look at Text::Amuse and Text::Amuse::Compile</p>
<p>For a wiki engine written in perl using this markup, please see &lt;https://amusewiki.org&gt;.</p>
<p>This module isn't generally invoked directly. Instead it is called via &quot;Pod::Simple::Wiki&quot;. See the Pod::Simple::Wiki and pod2wiki documentation for more information.</p> <h2>METHODS</h2>
<p>Pod::Simple::Wiki::Muse inherits all of the methods of &quot;Pod::Simple&quot; and &quot;Pod::Simple::Wiki&quot;. See Pod::Simple and Pod::Simple::Wiki for more details.</p>  <h2>SEE ALSO</h2>
<p>This module also installs a &quot;pod2wiki&quot; command line utility. See &quot;pod2wiki --help&quot; for details.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>This module was written during the Perl Dancer Conference in Vienna, October 19 2015 at the Metalab.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>Please refer to the DISCLAIMER OF WARRANTY in Pod::Simple::Wiki.</p> <h2>AUTHORS</h2>
<p>John McNamara jmcnamara@cpan.org</p>
<p>Marco Pessotto melmothx@gmail.com</p> <h2>COPYRIGHT</h2>
<p>MMIII-MMXV, John McNamara. 2015, Marco Pessotto.</p>
<p>All Rights Reserved. This module is free software. It may be used, redistributed and/or modified under the same terms as Perl itself.</p>
