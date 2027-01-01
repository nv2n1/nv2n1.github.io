---
title: "ircdwatch(8)"
name: "ircdwatch"
section: "8"
letter: "i"
url: "/docs/linux/man/8-ircdwatch/"
description: "ircdwatch – check ircds current state"
---

<p>ircdwatch – check ircds current state</p> <h2>SYNOPSIS</h2>
<pre><code>ircdwatch [--kill | --rest | --help]</code></pre><h2>DESCRIPTION</h2>
<p><i>ircdwatch</i> checks ircd's current state and starts/kills it if necessary.</p>
<p><b>--kill</b> stop both ircdwatch and ircd</p>
<p><b>--rest</b> stop ircdwatch but let ircd alone</p>
<p><b>--help</b> display help text</p>
<p>If you start <i>ircdwatch</i> without any arguments, it will check if ircd runs and start it if it doesn't.</p> <h2>COPYRIGHT</h2>
<p>(c) 1988,1989 University of Oulu, Computing Center, Finland,</p>
<p>(c) 1988,1989 Department of Information Processing Science, University of Oulu, Finland</p>
<p>(c) 1988,1989,1990,1991 Jarkko Oikarinen</p>
<p>For full COPYRIGHT see LICENSE file with IRC package.</p> <h2>SEE ALSO</h2>
<p>irc(1), <a href="/docs/linux/man/8-ircd/">ircd</a>(8)</p> <h2>AUTHOR</h2>
<p>ircdwatch was written by Christophe Kalt &lt;kalt@stealth.net&gt; Manual page was written by Martin Loschwitz in May 2002.</p>
