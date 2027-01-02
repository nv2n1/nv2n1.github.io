---
title: "gitinternal(1)"
name: "gitinternal"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gitinternal/"
description: "gitwhich, gitmkdirs, gitxgrep – Helper programs for gnuit"
---

<p>gitwhich, gitmkdirs, gitxgrep – Helper programs for gnuit</p> <h2>SYNOPSIS</h2>
<pre><code>gitwhich file ...
gitmkdirs path ...
gitxgrep grepcmd args ...</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>gitwhich</b>, <b>gitmkdirs</b> and <b>gitxgrep</b> commands. These commands are internal to gnuit and should generally not be run directly.</p>
<dl> 
<dt><b>gitwhich</b><i> file ...</i></dt> 
<dd>gitwitch returns with an exit status of 0 if any of its <b>file</b> arguments exist in the PATH, otherwise it returns 1.</dd> 
<dt><b>gitmkdirs</b><i> path ...</i></dt> 
<dd>Creates the directory <b>path</b> and any required parent directories.</dd> 
<dt><b>gitxgrep</b><i> grepcmd args ...</i></dt> 
<dd>Used as a helper script by <b>gitrgrep</b>(1), <b>gitregrep</b>(1), and <b>gitrfgrep</b>(1). Calls <i>grepcmd</i>, passing <i>args</i> to it.</dd>
</dl>
<p><b>gitwhich</b>, <b>gitmkdirs</b> and <b>gitxgrep</b> are part of <b>gnuit</b>, the GNU Interactive Tools.</p>
 <h2>SEE ALSO</h2>
<p><b>gitfm</b>(1)</p>
<p><b>These tools are documented fully in</b> <i>GNU Interactive Tools</i>, available via the Info system.</p>
 <h2>BUGS</h2>
<p>Please send bug reports to: <br/> <i>gnuit-dev@gnu.org</i></p>
 <h2>AUTHORS</h2>
<p><i>Tudor Hulubei &lt;tudor@cs.unh.edu&gt;</i> <br/> <i>Andrei Pitis &lt;pink@pub.ro&gt;</i> <br/> <i>Ian Beckwith &lt;ianb@erislabs.net&gt; (Current maintainer)</i></p>
