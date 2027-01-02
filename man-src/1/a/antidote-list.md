---
title: "antidote-list(1)"
name: "antidote-list"
section: "1"
letter: "a"
url: "/docs/linux/man/1-antidote-list/"
description: "antidote-list – list cloned bundles"
---

<p>antidote-list – list cloned bundles</p> <h2>SYNOPSIS</h2>
<pre><code>antidote list [-h|--help] antidote list [-l|--long] [-d|--dirs] [-u|--url] [-j|--jsonl]</code></pre><h2>DESCRIPTION</h2>
<p><b>antidote-list</b> lists the cloned bundles in <b>antidote home</b>.</p>
<p>By default, bundle path and URL pairs are shown one per line with path first. Use <b>--long</b> for a verbose key-value view of each bundle, <b>--dirs</b> to show directory paths, <b>--url</b> to show URLs only, or <b>--jsonl</b> for machine-readable output.</p> <h2>OPTIONS</h2>
<p><b>-h, --help</b></p>
<p>Show the help documentation.</p>
<p><b>-l, --long</b></p>
<p>Show detailed information for each bundle (repo, path, URL, SHA, pin status).</p>
<p><b>-d, --dirs</b></p>
<p>Show bundle directory paths.</p>
<p><b>-u, --url</b></p>
<p>Show bundle URLs only.</p>
<p><b>-j, --jsonl</b></p>
<p>Output the bundle list in JSONL format.</p> <h2>BUGS</h2>
<p>See GitHub Issues: <i></i> &lt;https://github.com/mattmc3/antidote/issues&gt;</p> <h2>AUTHORS</h2>
<p>•Copyright (c) 2021-2026 Matt McElheny</p>

<p>•antidote contributors: <i></i> &lt;https://github.com/mattmc3/antidote/graphs/contributors&gt;</p> <h2>LICENSE</h2>
<p>MIT</p>
