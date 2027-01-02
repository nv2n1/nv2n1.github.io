---
title: "ufo-runjson(1)"
name: "ufo-runjson"
section: "1"
letter: "u"
url: "/docs/linux/man/1-ufo-runjson/"
description: "ufo-runjson – Run UFO workflows defined as JSON"
---

<p>ufo-runjson – Run UFO workflows defined as JSON</p> <h2>SYNOPSIS</h2>
<pre><code>ufo-runjson [-t] [-a] [-s dynamic|fixed] [-v] FILE.json</code></pre><h2>DESCRIPTION</h2>
<p>Execute the workflow defined in <i>FILE.json</i>.</p> <h2>OPTIONS</h2>
<p><b>--trace</b>, <b>-t</b></p>
<p>Output execution profiles that can be analysed with ufo-prof.</p>
<p><b>--address</b>, <b>-a</b></p>
<p>Host address of one or more ufod instances.</p>
<p><b>--scheduler</b>, <b>-s</b></p>
<p>Choose a scheduler other than the default dynamic scheduler.</p>
<p><b>--version</b></p>
<p>Output version number.</p>
