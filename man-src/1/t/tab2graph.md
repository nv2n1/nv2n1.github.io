---
title: "tab2graph(1)"
name: "tab2graph"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tab2graph/"
description: "tab2graph – turn tabular data into a graph"
---

<p>tab2graph – turn tabular data into a graph</p> <h2>SYNOPSIS</h2>
<pre><code>  tab2graph [options] file.tab</code></pre><p>Options:</p><pre><code>  -c|--color           Add some color to the output (default is white)
  -d|--directed        Make graph directed (default is not)
  -l|--layout          GraphViz layout; choose from dot, neato, twopi,
                       circo (default), and fdp
  -f|--fields          Restrict to set of fields in first row
  -n|--numbers         Show the numbers (default is not)
  -o|--out             Name of output file (default is STDOUT)
  --format             Output format (default is PNG)
  --fs=x               Use "x" as the field separator (default is tab)
  --rs=x               Use "x" as the record separator (default is newline)
  --help               Show brief help and quit
  --man                Show full documentation</code></pre><h2>DESCRIPTION</h2>
<p>Turns tabular data into a graph using GraphViz. This may or may not be useful.</p> <h2>SEE ALSO</h2>
<ul> <li>Text::RecordParser</li> <li>GraphViz</li>
</ul> <h2>AUTHOR</h2>
<p>Ken Youens-Clark &lt;kclark@cpan.org&gt;.</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (C) 2009-10 Ken Youens-Clark. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; version 2.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
