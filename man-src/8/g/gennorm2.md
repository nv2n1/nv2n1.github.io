---
title: "gennorm2(8)"
name: "gennorm2"
section: "8"
letter: "g"
url: "/docs/linux/man/8-gennorm2/"
description: "gennorm2 – Builds binary data file with Unicode normalization data."
---

<p><code>gennorm2</code> &#8211; Builds binary data file with Unicode normalization data.</p>
<h2>Synopsis</h2>
<p><code>gennorm2</code> [ <code>-h</code>, <code>-?</code>, <code>--help</code> ] [ <code>-V</code>, <code>--version</code> ] [ <code>-c</code>, <code>--copyright</code> ] [ <code>-v</code>, <code>--verbose</code> ] [ <code>-u</code>, <code>--unicode</code><i> unicode-version-number</i> ] [ <code>-s</code>, <code>--sourcedir</code><i> source-directory</i> ] [ <code>-o</code>, <code>--output</code><i> output-filename</i> ] <code>--fast</code></p>
<h2>Description</h2>
<p><code>gennorm2</code> reads text files that define Unicode normalization, them, and builds a binary data file.</p>
<h2>Options</h2>
<dl>
<dt><code>-h</code>, <code>-?</code>, <code>--help</code></dt>
<dd>Print help about usage and exit.</dd>
<dt><code>-V</code>, <code>--version</code></dt>
<dd>Print the version of <code>gennorm2</code> and exit.</dd>
<dt><code>-c</code>, <code>--copyright</code></dt>
<dd>Include a copyright notice.</dd>
<dt><code>-v</code>, <code>--verbose</code></dt>
<dd>Display extra informative messages during execution.</dd>
<dt><code>-u</code>, <code>--unicode</code></dt>
<dd>Specify Unicode version number, such as 5.2.0.</dd>
<dt><code>-s</code>, <code>--sourcedir</code><i> source-directory</i></dt>
<dd>Specify the input directory.</dd>
<dt><code>-s</code>, <code>--sourcedir</code><i> source-directory</i></dt>
<dd>Set the name of the output file.</dd>
<dt><code>--fast</code></dt>
<dd>optimize the .nrm file for fast normalization, which might increase its size (Writes fully decomposed regular mappings instead of delta mappings. You should measure the runtime speed to make sure that this is a good trade-off.)</dd></dl>
<h2>Copyright</h2>
<p>Copyright (C) 2009-2010 International Business Machines Corporation and others</p>
