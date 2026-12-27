---
title: "Pod::Simple::SimpleTree(3)"
name: "pod-simple-simpletree"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-simple-simpletree/"
description: "Pod::Simple::SimpleTree – parse Pod into a simple parse tree"
---

<p>Pod::Simple::SimpleTree -- parse Pod into a simple parse tree</p> <h2>SYNOPSIS</h2>
<pre><code>  % cat ptest.pod
  =head1 PIE
  I like B&lt;pie&gt;!
  % perl -MPod::Simple::SimpleTree -MData::Dumper -e \
     "print Dumper(Pod::Simple::SimpleTree-&gt;new-&gt;parse_file(shift)-&gt;root)" \
     ptest.pod
  $VAR1 = [
            'Document',
            { 'start_line' =&gt; 1 },
            [
              'head1',
              { 'start_line' =&gt; 1 },
              'PIE'
            ],
            [
              'Para',
              { 'start_line' =&gt; 3 },
              'I like ',
              [
                'B',
                {},
                'pie'
              ],
              '!'
            ]
          ];</code></pre><h2>DESCRIPTION</h2>
<p>This class is of interest to people writing a Pod processor/formatter.</p>
<p>This class takes Pod and parses it, returning a parse tree made just of arrayrefs, and hashrefs, and strings.</p>
<p>This is a subclass of Pod::Simple and inherits all its methods.</p>
<p>This class is inspired by XML::Parser's &quot;Tree&quot; parsing-style, although it doesn't use exactly the same LoL format.</p> <h2>METHODS</h2>
<p>At the end of the parse, call &quot;$parser-&gt;root&quot; to get the tree's top node.</p> <h2>Tree Contents</h2>
<p>Every element node in the parse tree is represented by an arrayref of the form: &quot;[ <i>elementname</i>, \%attributes, <i>...subnodes...</i> ]&quot;. See the example tree dump in the Synopsis, above.</p>
<p>Every text node in the tree is represented by a simple (non-ref) string scalar. So you can test ref($node) to see whether you have an element node or just a text node.</p>
<p>The top node in the tree is &quot;[ 'Document', \%attributes, <i>...subnodes...</i> ]&quot;</p> <h2>SEE ALSO</h2>
<p>Pod::Simple</p>
<p>perllol</p>
<p>The &quot;Tree&quot; subsubsection in XML::Parser</p> <h2>SUPPORT</h2>
<p>Questions or discussion about POD and Pod::Simple should be sent to the pod-people@perl.org mail list. Send an empty email to pod-people-subscribe@perl.org to subscribe.</p>
<p>This module is managed in an open GitHub repository, &lt;https://github.com/perl-pod/pod-simple/&gt;. Feel free to fork and contribute, or to clone &lt;https://github.com/perl-pod/pod-simple.git&gt; and send patches!</p>
<p>Patches against Pod::Simple are welcome. Please send bug reports to &lt;bug-pod-simple@rt.cpan.org&gt;.</p> <h2>COPYRIGHT AND DISCLAIMERS</h2>
<p>Copyright (c) 2002 Sean M. Burke.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p> <h2>AUTHOR</h2>
<p>Pod::Simple was created by Sean M. Burke &lt;sburke@cpan.org&gt;. But don't bother him, he's retired.</p>
<p>Pod::Simple is maintained by:</p>
<ul> <li>Allison Randal &quot;allison@perl.org&quot;</li> <li>Hans Dieter Pearcey &quot;hdp@cpan.org&quot;</li> <li>David E. Wheeler &quot;dwheeler@cpan.org&quot;</li>
</ul>
