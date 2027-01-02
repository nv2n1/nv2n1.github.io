---
title: "antidote-update(1)"
name: "antidote-update"
section: "1"
letter: "a"
url: "/docs/linux/man/1-antidote-update/"
description: "antidote-update – update bundles"
---

<p>antidote-update – update bundles</p> <h2>SYNOPSIS</h2>
<pre><code>antidote update [-h|--help] [-s|--self] [-b|--bundles] [-n|--dry-run]</code></pre><h2>DESCRIPTION</h2>
<p><b>antidote-update</b> updates antidote and its cloned bundles. Bundles that have been pinned with the pin: annotation will be skipped. After a successful update in static mode, a snapshot is automatically saved to record the updated state (see <b>antidote-snapshot</b>).</p> <h2>OPTIONS</h2>
<p><b>-h, --help</b></p>
<p>Show the help documentation.</p>
<p><b>-s, --self</b></p>
<p>Update antidote.</p>
<p><b>-b, --bundles</b></p>
<p>Update bundles.</p>
<p><b>-n, --dry-run</b></p>
<p>Check for available updates without making any changes.</p> <h2>EXAMPLES</h2> <pre>antidote update</pre> <h2>BUGS</h2>
<p>See GitHub Issues: <i></i> &lt;https://github.com/mattmc3/antidote/issues&gt;</p> <h2>AUTHORS</h2>
<p>•Copyright (c) 2021-2026 Matt McElheny</p>

<p>•antidote contributors: <i></i> &lt;https://github.com/mattmc3/antidote/graphs/contributors&gt;</p> <h2>LICENSE</h2>
<p>MIT</p>
