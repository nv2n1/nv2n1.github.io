---
title: "VCS::Lite::Delta(3)"
name: "vcs-lite-delta"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vcs-lite-delta/"
description: "VCS::Lite::Delta – VCS::Lite differences"
---

<p>VCS::Lite::Delta – VCS::Lite differences</p> <h2>SYNOPSIS</h2>
<pre><code>  use VCS::Lite;
  # diff
  my $lit = VCS::Lite-&gt;new('/home/me/foo1.txt');
  my $lit2 = VCS::Lite-&gt;new('/home/me/foo2.txt');
  my $difftxt = $lit-&gt;delta($lit2)-&gt;diff;
  print OUTFILE $difftxt;
  # patch
  my $delt = VCS::Lite::Delta-&gt;new('/home/me/patch.diff');
  my $lit3 = $lit-&gt;patch($delt);
  print OUTFILE $lit3-&gt;text;</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a Delta class for the differencing functionality of VCS::Lite</p> <h2>API</h2> <h3>new</h3>
<p>The underlying object of VCS::Lite::Delta is an array of difference chunks (hunks) such as that returned by Algorithm::Diff.</p>
<p>The constructor takes the following forms:</p>

<pre>  my $delt = VCS::Lite::Delta-&gt;new( '/my/file.diff',$sep); # File name
  my $delt = VCS::Lite::Delta-&gt;new( \*FILE,$sep);       # File handle
  my $delt = VCS::Lite::Delta-&gt;new( \$string,$sep); # String as scalar ref
  my $delt = VCS::Lite::Delta-&gt;new( \@foo, $id1, $id2) # Array ref
</pre>
<p>$sep here is a regexp by which to split strings into tokens. The default is to use the natural perl mechanism of $/ (which is emulated when not reading from a file). The arrayref form is assuming an array of hunks such as the output from Algorithm::Diff::diff.</p>
<p>The other forms assume the input is the text form of a diff listing, either in diff format, or in unified format. The input is parsed, and errors are reported.</p> <h3>diff</h3>
<pre>  print OUTFILE $delt-&gt;diff
</pre>
<p>This generates a standard diff format, for example:</p>
<p>4c4 &lt; Now wherefore stopp'st thou me? --- &gt; Now wherefore stoppest thou me?</p> <h3>udiff</h3>
<pre>  print OUTFILE $delt-&gt;udiff
</pre>
<p>This generates a unified diff (like diff -u) similar to the form in which patches are submitted.</p> <h3>id</h3>
<pre>  my ($id1,$id2) = $delt-&gt;id;
  $delt2-&gt;id('foo.pl@@1','foo.pl@@3')
</pre>
<p>The <i>id</i> method allows get and set of the names associated with the two elements being diffed. The id is set for delta objects returned by VCS::Lite-&gt;diff, to the element IDs of the VCS::Lite objects being diffed.</p>
<p>Diff format omits the file names, hence the IDs will not be populated by new. This is not the case with diff -u format, which includes the file names which are passed in and available as IDs.</p> <h3>hunks</h3>
<pre>  my @hunklist = $delt-&gt;hunks
</pre>
<p>A hunk is a technical term for a section of input containing a difference. Each hunk is an arrayref, containing the block of lines. Each line is itself an arrayref, for example:</p>

<pre>  [
    [ '+', 9, 'use Acme::Foo;'],
    [ '-', 9, 'use Acme::Bar;'],
  ]
</pre>
<p>See the documentation on Algorithm::Diff for more details of this structure.</p> <h2>SEE ALSO</h2>
<p>Algorithm::Diff.</p> <h2>BUGS, PATCHES &amp; FIXES</h2>
<p>There are no known bugs at the time of this release. However, if you spot a bug or are experiencing difficulties that are not explained within the POD documentation, please send an email to barbie@cpan.org or submit a bug to the RT system (see link below). However, it would help greatly if you are able to pinpoint problems or even supply a patch.</p>
<p>http://rt.cpan.org/Public/Dist/Display.html?Name=VCS-Lite</p>
<p>Fixes are dependent upon their severity and my availability. Should a fix not be forthcoming, please feel free to (politely) remind me.</p> <h2>AUTHOR</h2>
<pre>  Original Author: Ivor Williams (RIP)          2002-2009
  Current Maintainer: Barbie &lt;barbie@cpan.org&gt;  2009-2015
</pre> <h2>COPYRIGHT</h2>
<pre>  Copyright (c) Ivor Williams, 2002-2006
  Copyright (c) Barbie,        2009-2015
</pre> <h2>LICENCE</h2>
<p>This distribution is free software; you can redistribute it and/or modify it under the Artistic Licence v2.</p>
