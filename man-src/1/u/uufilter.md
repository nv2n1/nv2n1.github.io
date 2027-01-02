---
title: "uufilter(1)"
name: "uufilter"
section: "1"
letter: "u"
url: "/docs/linux/man/1-uufilter/"
description: "uufilter – decode uuencoded files to stdout"
---

<p>uufilter – decode uuencoded files to stdout</p> <h2>SYNOPSIS</h2>
<pre><code>uufilter [-f outfilename] [-l] [-s] [-v] [infilename]</code></pre><h2>DESCRIPTION</h2>
<p><i>Uufilter</i> is a &quot;smart&quot; uuencoded file decoder that can optionally dump the file to stdout.</p>
<p>If no filename is supplied, input is read from stdin.</p>
<p><i>Uufilter</i> automatically ignores lines that do not appear to be part of the uuencoded file. This is particularly useful in uudecoding files that have been concatenated from several email or news postings without stripping off the headers or otherwise editing extraneous content.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-f <i>filename</i></dt> 
<dd>Dump output to <i>filename</i> rather than the name specified in the uuencoded file.</dd> 
<dt>-l</dt> 
<dd>Lenient mode. This is useful if passed through a mailer that adds trailing spaces.</dd> 
<dt>-s</dt> 
<dd>Dump output to stdout rather than to the filename indicated in the uuencoded file.</dd> 
<dt>-v</dt> 
<dd>Verbose mode; talks about what's going on.</dd>
</dl> <h2>AUTHOR</h2>
<p>Jim Frost (jimf@centerline.com)</p>
