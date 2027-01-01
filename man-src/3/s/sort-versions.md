---
title: "Sort::Versions(3)"
name: "sort-versions"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sort-versions/"
description: "Sort::Versions – a perl 5 module for sorting of revision-like numbers"
---

<p>Sort::Versions – a perl 5 module for sorting of revision-like numbers</p> <h2>SYNOPSIS</h2>
<pre><code>        use Sort::Versions;
        @l = sort { versioncmp($a, $b) } qw( 1.2 1.2.0 1.2a.0 1.2.a 1.a 02.a );
        ...
        use Sort::Versions;
        print 'lower' if versioncmp('1.2', '1.2a') == -1;
        ...
        use Sort::Versions;
        %h = (1 =&gt; 'd', 2 =&gt; 'c', 3 =&gt; 'b', 4 =&gt; 'a');
        @h = sort { versioncmp($h{$a}, $h{$b}) } keys %h;</code></pre><h2>DESCRIPTION</h2>
<p>Sort::Versions allows easy sorting of mixed non-numeric and numeric strings, like the 'version numbers' that many shared library systems and revision control packages use. This is quite useful if you are trying to deal with shared libraries. It can also be applied to applications that intersperse variable-width numeric fields within text. Other applications can undoubtedly be found.</p>
<p>For an explanation of the algorithm, it's simplest to look at these examples:</p>

<pre>  1.1   &lt;  1.2
  1.1a  &lt;  1.2
  1.1   &lt;  1.1.1
  1.1   &lt;  1.1a
  1.1.a &lt;  1.1a
  1     &lt;  a
  a     &lt;  b
  1     &lt;  2
  1.1-3 &lt;  1.1-4
  1.1-5 &lt;  1.1.6
</pre>
<p>More precisely (but less comprehensibly), the two strings are treated as subunits delimited by periods or hyphens. Each subunit can contain any number of groups of digits or non-digits. If digit groups are being compared on both sides, a numeric comparison is used, otherwise a ASCII ordering is used. A group or subgroup with more units will win if all comparisons are equal. A period binds digit groups together more tightly than a hyphen.</p>
<p>Some packages use a different style of version numbering: a simple real number written as a decimal. Sort::Versions has limited support for this style: when comparing two subunits which are both digit groups, if either subunit has a leading zero, then both are treated like digits after a decimal point. So for example:</p>

<pre>  0002  &lt;  1
  1.06  &lt;  1.5
</pre>
<p>This won't always work, because there won't always be a leading zero in real-number style version numbers. There is no way for Sort::Versions to know which style was intended. But a lot of the time it will do the right thing. If you are making up version numbers, the style with (possibly) more than one dot is the style to use.</p> <h2>USAGE</h2>
<p>The function &quot;versioncmp()&quot; takes two arguments and compares them like &quot;cmp&quot;. With perl 5.6 or later, you can also use this function directly in sorting:</p>

<pre>    @l = sort versioncmp qw(1.1 1.2 1.0.3);
</pre>
<p>The function &quot;versions()&quot; can be used directly as a sort function even on perl 5.005 and earlier, but its use is deprecated.</p> <h2>SEE ALSO</h2>
<p>version, CPAN::Version which is part of the CPAN distribution.</p> <h2>REPOSITORY</h2>
<p>&lt;https://github.com/neilb/Sort-Versions&gt;</p> <h2>AUTHOR</h2>
<p>Ed Avis &lt;ed@membled.com&gt; and Matt Johnson &lt;mwj99@doc.ic.ac.uk&gt; for recent releases; the original author is Kenneth J. Albanowski &lt;kjahds@kjahds.com&gt;. Thanks to Hack Kampbjørn and Slaven Rezic for patches and bug reports.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 1996 by Kenneth J. Albanowski.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
