---
title: "gitregrep(1)"
name: "gitregrep"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gitregrep/"
description: "gitrgrep – GNU Interactive Tools – recursive grep"
---

<p>gitrgrep – GNU Interactive Tools - recursive grep</p> <h2>SYNTAX</h2>
<p><i>gitrgrep [grep-like options]</i></p>
 <h2>DESCRIPTION</h2>
<p><i>gitrgrep</i> is a very small script that calls grep recursively. It accepts grep-like options/parameters, the only difference being that file specifications should be quoted:</p>
<p>	gitrgrep main '*.c'</p>
<p>or</p>
<p>	gitrgrep errno '*.c *.h'</p>

 <h2>BUGS</h2>
<p>/bin/sh should support functions in order to run <i>gitrgrep</i>. Use bash to be sure.</p>
<p>Please send bug reports to <i>gnuit-dev@gnu.org</i></p>
 <h2>SEE ALSO</h2>
<p>gitfm(1) gitps(1) gitview(1) gitkeys(1) gitaction(1) gitmount(1) gitunpack(1)</p>
 <h2>AUTHORS</h2>
<p><i>Tudor Hulubei &lt;tudor@cs.unh.edu&gt;</i> <br/> <i>Andrei Pitis &lt;pink@pub.ro&gt;</i> <br/> <i>Ian Beckwith &lt;ianb@erislabs.net&gt; (Current maintainer)</i></p>
