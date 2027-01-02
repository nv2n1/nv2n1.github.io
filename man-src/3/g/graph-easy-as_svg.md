---
title: "Graph::Easy::As_svg(3)"
name: "graph-easy-as_svg"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graph-easy-as_svg/"
description: "Graph::Easy::As_svg – Output a Graph::Easy as Scalable Vector Graphics (SVG)"
---

<p>Graph::Easy::As_svg – Output a Graph::Easy as Scalable Vector Graphics (SVG)</p> <h2>VERSION</h2>
<p>version 0.28</p> <h2>SYNOPSIS</h2>
<pre><code>        use Graph::Easy;
        my $graph = Graph::Easy-&gt;new();
        $graph-&gt;add_edge ('Bonn', 'Berlin');
        print $graph-&gt;as_svg_file();</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Graph::Easy::As_svg&quot; contains just the code for converting a Graph::Easy object to a SVG text.</p> <h2>EXPORT</h2>
<p>Exports nothing.</p> <h2>SEE ALSO</h2>
<p>Graph::Easy.</p> <h2>AUTHOR</h2>
<p>Copyright (C) 2004 - 2008 by Tels &lt;http://bloodgate.com&gt;</p>
<p>See the LICENSE file for information.</p> <h2>SUPPORT</h2> <h3>Websites</h3>
<p>The following websites have more information about this module, and may be of help to you. As always, in addition to those websites please use your favorite search engine to discover more resources.</p>
<ul> <li>MetaCPAN <p>A modern, open-source CPAN search engine, useful to view POD in HTML format.</p> <p>&lt;https://metacpan.org/release/Graph-Easy-As_svg&gt;</p> </li> <li>RT: CPAN's Bug Tracker <p>The RT ( Request Tracker ) website is the default bug/issue tracking system for CPAN.</p> <p>&lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Graph-Easy-As_svg&gt;</p> </li> <li>CPANTS <p>The CPANTS is a website that analyzes the Kwalitee ( code metrics ) of a distribution.</p> <p>&lt;http://cpants.cpanauthors.org/dist/Graph-Easy-As_svg&gt;</p> </li> <li>CPAN Testers <p>The CPAN Testers is a network of smoke testers who run automated tests on uploaded CPAN distributions.</p> <p>&lt;http://www.cpantesters.org/distro/G/Graph-Easy-As_svg&gt;</p> </li> <li>CPAN Testers Matrix <p>The CPAN Testers Matrix is a website that provides a visual overview of the test results for a distribution on various Perls/platforms.</p> <p>&lt;http://matrix.cpantesters.org/?dist=Graph-Easy-As_svg&gt;</p> </li> <li>CPAN Testers Dependencies <p>The CPAN Testers Dependencies is a website that shows a chart of the test results of all dependencies for a distribution.</p> <p>&lt;http://deps.cpantesters.org/?module=Graph::Easy::As_svg&gt;</p> </li>
</ul> <h3>Bugs / Feature Requests</h3>
<p>Please report any bugs or feature requests by email to &quot;bug-graph-easy-as_svg at rt.cpan.org&quot;, or through the web interface at &lt;https://rt.cpan.org/Public/Bug/Report.html?Queue=Graph-Easy-As_svg&gt;. You will be automatically notified of any progress on the request by the system.</p> <h3>Source Code</h3>
<p>The code is open to the world, and available for you to hack on. Please feel free to browse it and play with it, or whatever. If you want to contribute patches, please send me a diff or prod me to pull from your repository :)</p>
<p>&lt;https://github.com/shlomif/Graph-Easy-As_svg&gt;</p>

<pre>  git clone https://github.com/shlomif/Graph-Easy-As_svg.git
</pre> <h2>AUTHOR</h2>
<p>Shlomi Fish &lt;shlomif@cpan.org&gt;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://github.com/shlomif/Graph-Easy-As_svg/issues&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2004 by Tels.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 2, June 1991
</pre>
