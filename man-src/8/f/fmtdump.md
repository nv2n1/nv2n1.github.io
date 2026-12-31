---
title: "fmtdump(8)"
name: "fmtdump"
section: "8"
letter: "f"
url: "/docs/linux/man/8-fmtdump/"
description: "fmtdump – decode nmh's mh-format(5) files"
---

<p>fmtdump – decode nmh's <i><a href="/docs/linux/man/5-mh-format/">mh-format</a></i>(5) files</p> <h2>SYNOPSIS</h2>
<pre><code>/usr/lib/mh/fmtdump [-help] [-version] [-form formatfile] [-format string]</code></pre><h2>DESCRIPTION</h2>
<p><b>fmtdump</b> parses an <b>nmh</b> format file and produces a pseudo-language listing of how <b>nmh</b> interprets the file. This is useful when debugging a complicated format file.</p>
<p>The <b>-format</b> <i>string</i> and <b>-form</b> <i>formatfile</i> switches may be used to specify a format string or format file to read. See <i><a href="/docs/linux/man/5-mh-format/">mh-format</a></i>(5) for details.</p> <h2>FILES</h2>
<dl> 
<dt>$HOME/.mh_profile</dt> 
<dd>The user's profile.</dd> 
<dt>/etc/nmh/scan.default</dt> 
<dd>The default format file.</dd>
</dl> <h2>PROFILE COMPONENTS</h2>
<dl> 
<dt>Path:</dt> 
<dd>To determine the user's nmh directory.</dd>
</dl> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-fmttest/">fmttest</a></i>(1), <i><a href="/docs/linux/man/5-mh-format/">mh-format</a></i>(5), <i>mh-sequences</i>(8)</p> <h2>CONTEXT</h2>
<p>None</p>
