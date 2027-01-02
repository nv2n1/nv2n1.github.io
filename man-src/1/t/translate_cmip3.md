---
title: "translate_cmip3(1)"
name: "translate_cmip3"
section: "1"
letter: "t"
url: "/docs/linux/man/1-translate_cmip3/"
description: "translate_cmip3 – Translate a stream of filepaths from CMIP3 to CMIP5 syntax"
---

<p>translate_cmip3 – Translate a stream of filepaths from CMIP3 to CMIP5 syntax</p> <h2>SYNOPSIS</h2>
<pre><code>translate_cmip3 [-dryrun] [-copy] cmip3_root cmip5_root</code></pre><h2>DESCRIPTION</h2>
<p>This is a python helper file to translate CMIP3-formatted files to CMIP5 syntax.</p>
 <h2>OPTIONS</h2>
<p><i>-h,</i>--help show short help message and exit</p>
<dl> 
<dt>-i</dt> 
 
<dt>--include=INCLUDE</dt> 
<dd>Include paths matching <i>INCLUDE</i> regular expression</dd> 
<dt>-e</dt> 
 
<dt>--exclude=EXCLUDE</dt> 
<dd>Include paths matching <i>EXCLUDE</i> regular expression</dd> 
<dt>-c,</dt> 
<dd>Copy rather than move files</dd> 
<dt>-d,</dt> 
<dd>Emit log messages but don't translate anything</dd> 
<dt>-l</dt> 
 
<dt>--loglevel=LOGLEVEL</dt> 
<dd>Set logging level</dd>
</dl> <h2>VERSION</h2>
<p>3.0.3.a</p> <h2>BUGS</h2><p> No Known bugs. Please report bugs using <i>reportbug</i> on Debian systems.</p> <h2>SEE ALSO</h2>
<p><b>drs_tool</b>(1), <b>drs_checkthredds</b>(1)</p> <h2>AUTHOR</h2>
<p>DRSLIB was written by Stephen Pascoe, STFC.SC.UK. This manual page was written by Alastair McKinstry.</p>
