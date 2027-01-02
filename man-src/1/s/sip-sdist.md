---
title: "sip-sdist(1)"
name: "sip-sdist"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sip-sdist/"
description: "sip-sdist – build an sdist for the sip project"
---

<p>sip-sdist – build an sdist for the sip project</p> <h2>SYNOPSIS</h2>
<pre><code>sip-sdist [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>sip-sdist</b> creates an sdist (a source distribution) than be uploaded to PyPI.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Display a help message.</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Display the SIP version number.</dd> 
<dt><b>--abi-version M[.N]</b></dt> 
<dd>The version number of the ABI of the <b>sip</b> module to target is <b>M.N</b>. By default the latest major version is used. If the minor version is not specified then the latest minor version of the major version is used.</dd> 
<dt><b>--deprecations-are-errors</b></dt> 
<dd>The use of any deprecated feature is handled as an error rather than a warning.</dd> 
<dt><b>--name NAME</b></dt> 
<dd><b>NAME</b> is used instead of the PyPI project name in the <b>pyproject.toml</b> file in the name of the sdist file.</dd>
</dl>
