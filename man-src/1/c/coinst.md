---
title: "coinst(1)"
name: "coinst"
section: "1"
letter: "c"
url: "/docs/linux/man/1-coinst/"
description: "Coinst – computes the co-installability kernel of a package repostory"
---

<p>Coinst – computes the co-installability kernel of a package repostory</p>
 <h2>SYNOPSIS</h2>
<pre><code>coinst [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>coinst</b> reads a package repository in debian format or RPM format from standard input, and computes the co-installability kernel of the repository (see below). The graph of the kernel is written in dot format to a file, and a diagnostic is written to standard output. This diagnostic consists by default of:</p> <ul> <li>the list of equivalence classes of packages</li> <li>the list of non-installable packages</li> <li>the list of not co-installable pairs of packages</li>
</ul>  <h2>CO-INSTALLABILITY KERNELS</h2>
<p>A set of packages is called co-installable with respect to a repository R if it can be extended to a set of packages from R that satisfies all inter-package relations (dependencies, conflicts, etc.). In particular, a package p is installable if the set {p} consisting of p only is co-installable.</p>
<p>This tool reduces a repository R to a much smaller one, its so-called co-installability kernel R', that behaves exactly the same as far as co-installability of package is concerned: Any set of packages P is co-installable with respect to P iff it co-installable with respect to R'. This is achieved by</p> <ul> <li>dropping all relations that are not relevant for this purpose. For instance, dependencies that do not lead directly or indirectly to any conflicts are dropped.</li> <li>identifying all packages that behave the same. For instance, packages that are not in conflict with any other package (even not through dependency chains) behave the same since they are co-installable together with any other co-installable set of packages, and packages that are not installable at all behave the same since they may never be part of any co-installable set of packages.</li>
</ul> <p>A more precise explanation can be found in the original research article underlying this tool.</p>
<p>The interest of computing the kernel is that it is typically orders of magnitude smaller than the original repository.</p>
 <h2>OPTIONS</h2> <h3>Options controlling the input</h3>
<dl> 
<dt><b>-deb</b></dt> 
<dd>expect input in the format of a debian Packages file (default).</dd> 
<dt><b>-rpm</b></dt> 
<dd>expect input in the format of an RPM hdlist.cz file.</dd> 
<dt><b>-ignore <i>package</i><b></b></b></dt> 
<dd>ignore the package named <i>package</i>.  </dd>
</dl> <h3>Options controlling the graph output</h3>
<dl> 
<dt><b>-o <i>file</i><b></b></b></dt> 
<dd>write the graph to <i>file</i> instead of graph.dot</dd> 
<dt><b>-all</b></dt> 
<dd>include all packages in the coinstallability graph</dd> 
<dt><b>-root <i>p</i></b></dt> 
<dd>draw only the relevant portion of the graph around package <i>p</i>.  </dd>
</dl> <h3>Options controlling the diagnostic output</h3>
<dl> 
<dt><b>-explain</b></dt> 
<dd>explain the list of non-installable pairs of packages.</dd> 
<dt><b>-stats</b></dt> 
<dd>show statistics regarding the input and output repositories  </dd>
</dl> <h3>Miscellaneous options</h3>
<dl> 
<dt><b>-help, --help</b></dt> 
<dd>show command synopsis  </dd>
</dl> <h2>EXAMPLE</h2>
<p>Reduce a current debian Packages file to its kernel:</p>
<p> <br/> coinst -all -o raw.dot &lt; sid_main_binary-amd64_Packages</p>
<p>Layout the graph:</p>
<p> <br/> dot raw.dot -o layout.dot:</p>
<p>View the graph with dotty, or the viewer from the coinst_viewer package:</p>
<p> <br/> dotty layout.dot <br/> coinst_viewer layout.dot</p>
 <h2>AUTHOR</h2>
<p>Coinst has been written by Jérome Vouillôn. This manpage has been compiled by Ralf Treinen from the original coinst documentation.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dot/">dot</a></b>(1),<b><a href="/docs/linux/man/1-dotty/">dotty</a></b>(1),<b>coinst_viewer</b>(1) <br/> <i>http://coinst.irill.org</i> <br/> The original research article decribing the algorithm behind this tool is Roberto Di Cosmo and Jérôme Vouillon, <i>On software component</i> <i>co-installability</i>, 19th ACM SIGSOFT Symposium on the Foundations of Software Engineering (FSE-19) and ESEC'11: 13rd European Software Engineering Conference (ESEC-13), Szeged, Hungary, September 5-9, 2011, pages 256-266.</p>
