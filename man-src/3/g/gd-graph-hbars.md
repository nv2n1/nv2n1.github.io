---
title: "GD::Graph::hbars(3)"
name: "gd-graph-hbars"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd-graph-hbars/"
description: "GD::Graph::hbars – make bar graphs with horizontal bars"
---

<p>GD::Graph::hbars – make bar graphs with horizontal bars</p> <h2>SYNOPSIS</h2>
<pre><code>use GD::Graph::hbars;</code></pre><h2>DESCRIPTION</h2>
<p>This is a wrapper module which is completely identical to creating a GD::Graph::bars object with the &quot;rotate_chart&quot; attribute set to a true value.</p> <h2>SEE ALSO</h2>
<p>GD::Graph</p> <h2>AUTHOR</h2>
<p>Martien Verbruggen &lt;mgjv@tradingpost.com.au&gt;</p> <h3>Copyright</h3>
<p>(c) Martien Verbruggen</p> <h3>Acknowledgements</h3>
<p>The original author of most of the code needed to implement this was brian d foy, who sent this module to me after I complained I didn't have the time to implement horizontal bar charts. I took the code that lived in here, and distributed it over axestype.pm and bars.pm, to allow for a better integration all around. His code, in turn, was mainly based on an earlier version of bars.pm and axestype.pm.</p>
