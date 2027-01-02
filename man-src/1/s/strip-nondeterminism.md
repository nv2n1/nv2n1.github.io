---
title: "strip-nondeterminism(1)"
name: "strip-nondeterminism"
section: "1"
letter: "s"
url: "/docs/linux/man/1-strip-nondeterminism/"
description: "strip-nondeterminism – strip nondeterministic information from files"
---

<p>strip-nondeterminism – strip nondeterministic information from files</p> <h2>SYNOPSIS</h2>
<pre><code> strip-nondeterminism [-t filetype] filename ...</code></pre><h2>DESCRIPTION</h2>
<p><b>strip-nondeterminism</b> is a tool to strip bits of nondeterministic information, such as timestamps, from files. It can be used as a post-processing step to make a build reproducible, when the build process itself cannot be made deterministic.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-t</b> <i>filetype</i>, <b>--type</b> <i>filetype</i></dt> 
<dd>Use the normalizer for the given file type (ar, gzip, jar, zip). If this option is not specified, the file type is detected automatically based on the file name extension.</dd> 
<dt><b>-T</b> <i>seconds</i>, <b>--timestamp</b> <i>seconds</i></dt> 
<dd>Instead of stripping timestamps from files, set them to the given number of seconds since January 1, 1970.</dd> 
<dt><b>--clamp-timestamp</b></dt> 
<dd>Only replace timestamps if they are later than the time specified to <b>--timestamp</b>. You can use this option to ensure that only timestamps introduced as part of the build process are replaced. NOT YET IMPLEMENTED FOR ALL FILE FORMATS.</dd> 
<dt><b>--normalizers</b> <i>SPEC</i></dt> 
<dd>Enable or disable specific normalizers separated by a comma (eg. <b>+foo,-bar</b>. The magic values <b>+all</b> and <b>-all</b> will enable and disable all normalizers.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display this help message.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print only the version string and then quit.</dd>
</dl> <h2>AUTHORS</h2>
<p>Andrew Ayer Chris Lamb</p> <h2>COPYRIGHT</h2>
<p>strip-nondeterminism is free software. You can redistribute it and/or modify it under the terms of the GNU General Public License, version 3.</p>
