---
title: "deb-src-files(5)"
name: "deb-src-files"
section: "5"
letter: "d"
url: "/docs/linux/man/5-deb-src-files/"
description: "deb-src-files – Debian distribute files format"
---

<p>deb-src-files – Debian distribute files format</p> <h2>SYNOPSIS</h2>
<pre><code>debian/files</code></pre><h2>DESCRIPTION</h2>
<p>This file contains the list of artifacts that are to be distributed via the <b>.changes</b> control file.</p>
<p>The <i>debian/files</i> file has a simple whitespace-delimited format.</p>

<p><i>filename</i> <i>section</i> <i>priority</i> [ <i>keyword=value...</i> ]</p>
<p><i>filename</i> is the name of the artifact to distribute.</p>
<p><i>section</i> and <i>priority</i> correspond to the respective control fields available in the .deb. The allowed values are specific to each distribution archive.</p>
<p><i>keyword=value...</i> corresponds to an optional whitespace-delimited list of attributes for this entry. The only currently supported keyword is <b>automatic</b> with value <b>yes</b>, to mark automatically generated files.</p> <h2>NOTES</h2>
<p>This file is not intended to be modified directly, please use one of <b>dpkg-gencontrol</b> or <b>dpkg-distaddfile</b> to add entries to it.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dpkg-genchanges/">dpkg-genchanges</a></b>(1), <b><a href="/docs/linux/man/1-dpkg-distaddfile/">dpkg-distaddfile</a></b>(1).</p>
