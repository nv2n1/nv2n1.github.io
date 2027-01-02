---
title: "dawgdic-build(1)"
name: "dawgdic-build"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dawgdic-build/"
description: "dawgdic-build – build a DAWG-based dictionary"
---

<p>dawgdic-build - build a DAWG-based dictionary</p> <h2>Usage</h2>
<p><b>dawgdic-build</b> [<i>options</i>] [<i>lexicon-file</i> [<i>dictionary-file</i>]]</p> <h2>Description</h2>
<p><b>dawgdic-build</b> reads sorted list of words from <i>lexicon-file</i> (or standard input), builds a DAWG dictionary and saves it to <i>dictionary-file</i> (or to standard output).</p> <h2>Options</h2> <dl> 
<dt><b>-h</b></dt> 
<dd>Display help and exit.</dd> 
<dt><b>-t</b></dt> 
<dd>Handle tab as separator.</dd> 
<dt><b>-g</b></dt> 
<dd>Build dictionary with guide.</dd> 
<dt><b>-r</b></dt> 
<dd>Build dictionary with ranked guide.</dd>
</dl><h2>See also</h2>
<p><b>dawgdic-find</b>(1)</p>
