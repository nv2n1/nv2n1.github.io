---
title: "opendkim-stats(8)"
name: "opendkim-stats"
section: "8"
letter: "o"
url: "/docs/linux/man/8-opendkim-stats/"
description: "opendkim-stats – output opendkim statistics"
---

<p><b>opendkim-stats</b> - output opendkim statistics</p> <h2>SYNOPSIS</h2>
<pre><code>opendkim-stats file</code></pre><h2>DESCRIPTION</h2>
<p>The <b>opendkim-stats</b> utility reads from an <i>opendkim</i> statistics database and dumps the data therein to standard output. It takes as its only argument the path to this database. The <i>opendkim</i> statistics gathering is disabled by default, but can be enabled through a <i>Statistics</i> entry in <i>/etc/opendkim.conf.</i></p>
<p>See the <i>opendkim.conf(5)</i> man page for details.</p> <h2>SEE ALSO</h2>
<p><i>opendkim(8), opendkim.conf(5)</i></p> <h2>VERSION</h2>
<p>This man page covers the <i>opendkim-stats</i> that shipped with version 2.11.0 of <i>OpenDKIM.</i></p>
