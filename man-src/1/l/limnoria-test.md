---
title: "limnoria-test(1)"
name: "limnoria-test"
section: "1"
letter: "l"
url: "/docs/linux/man/1-limnoria-test/"
description: "limnoria-test – Runs the test suite for a Limnoria plugin"
---

<p>limnoria-test – Runs the test suite for a Limnoria plugin</p> <h2>SYNOPSIS</h2>
<pre><code>limnoria-test [options] plugins</code></pre><h2>DESCRIPTION</h2>
<p><b>limnoria-test</b> Runs the test suite for a Limnoria plugin</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--version</b></dt> 
<dd>Show version of program.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>-c</b>, <b>--clean</b></dt> 
<dd>Cleans the various data/conf/logs directories before running tests.</dd> 
<dt><b>-t</b> TIMEOUT<b>, --timeout=</b>TIMEOUT</dt> 
<dd>Specifies the timeout for tests to return responses.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Sets the verbose flag, logging extra information about each test that runs.</dd> 
<dt><b>--no-network</b></dt> 
<dd>Prevents the network-based tests from being run.</dd> 
<dt><b>--trace</b></dt> 
<dd>Traces all calls made. Unless you're really in a pinch, you probably shouldn't do this; it results in copious amounts of output.</dd> 
<dt><b>, --plugins-dir=</b>PLUGINSDIR</dt> 
<dd>Looks in the given directory for plugins and loads the tests for all of them.</dd>
</dl> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-python/">python</a></i>(1), <i>limnoria</i>(1), <i>limnoria-botchk</i>(1), <i>limnoria-wizard</i>(1), <i>limnoria-adduser</i>(1), <i>limnoria-plugin-doc</i>(1), <i>limnoria-plugin-create</i>(1)</p> <h2>AUTHOR</h2>
<p>This manual page was originally written by James McCoy &lt;vega dot james at gmail dot com&gt;. Permission is granted to copy, distribute and/or modify this document under the terms of the Limnoria license, a BSD-style license.</p>
