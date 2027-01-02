---
title: "clasp(1)"
name: "clasp"
section: "1"
letter: "c"
url: "/docs/linux/man/1-clasp/"
description: "clasp – a conflict-driven nogood learning answer set solver"
---

<p>clasp – a conflict-driven nogood learning answer set solver</p> <h2>SYNOPSIS</h2>
<pre><code>clasp [number] [options]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>clasp</b> command.</p>
<p><b>clasp</b> is an answer set solver for (extended) normal logic programs. It combines the high-level modeling capacities of answer set programming (ASP) with state-of-the-art techniques from the area of Boolean constraint solving. The primary clasp algorithm relies on conflict-driven nogood learning, a technique that proved very successful for satisfiability checking (SAT). Unlike other learning ASP solvers, clasp does not rely on legacy software, such as a SAT solver or any other existing ASP solver. Rather, clasp has been genuinely developed for answer set solving based on conflict-driven nogood learning. clasp can be applied as an ASP solver (on LPARSE output format), as a SAT solver (on simplified DIMACS/CNF format), or as a PB solver (on OPB format).</p> <h2>OPTIONS</h2>
<p>These programs follow the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options is included below. For a complete description, see &lt;http://www.potassco.org/clasp/&gt;.</p>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>-v, --version</b></dt> 
<dd>Show version of program.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>gringo</b>(1).</p> <h2>AUTHOR</h2>
<p>clasp was written by Benjamin Kaufmann &lt;kaufmann@cs.uni-potsdam.de&gt;.</p>
<p>This manual page was written by Thomas Krennwallner &lt;tkren@kr.tuwien.ac.at&gt;, for the Debian project (and may be used by others).</p>
