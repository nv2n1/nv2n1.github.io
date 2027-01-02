---
title: "sgfsplit(1)"
name: "sgfsplit"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sgfsplit/"
description: "sgfsplit – split Smart Go Format (SGF) files into their component variations"
---

<p>sgfsplit – split Smart Go Format (SGF) files into their component variations</p> <h2>SYNOPSIS</h2>
<pre><code>sgfsplit [ option(s) ] file[.sgf|.mgt]</code></pre><h2>DESCRIPTION</h2>
<p><b>sgfsplit</b> takes a Smart Go Format (SGF) file containing variations, and splits it up into a series of files, named <i>filename</i>.0.sgf, <i>filename</i>.1.sgf, ..., one for each variation. The first file <i>filename</i>.0.sgf is the main line.</p>
<p><b>sgfsplit</b> also creates a shell script called <i>filename.sgf2dg</i> which contains suggested options for invoking sgf2dg on the individual files. In particular, a breakpoint is specified in each variation file so that a single diagram is created, the first move of the variation being move 1.</p>
<p>The options(s) to <b>sgfsplit</b>, if specified, are incorporated into <i>filename.sgf2dg</i> and are passed as options to sgf2dg. <i>filename.sgf2dg</i> may of course be edited before being invoked if different options are wanted for the different variations.</p> <h2>SEE ALSO</h2>
<p>sgf2dg(1) for description of the option(s).</p> <h2>AUTHOR</h2>
<p>Daniel Bump (bump@math.stanford.edu): <br/> &lt;http://match.stanford.edu/bump/go.html&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 1997-2005 by Daniel Bump</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>sgfsplit is published under the terms of the GNU General Public Licence, version 2. Consult the file COPYING for details, or write the Free Software Foundation, Inc., 59 Temple Place - Suite 330, Boston, MA 02111, USA.</p>
