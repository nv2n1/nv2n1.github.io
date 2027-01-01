---
title: "dep3changelog(1)"
name: "dep3changelog"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dep3changelog/"
description: "dep3changelog – generate a changelog entry from a DEP3-style patch header"
---

<p>dep3changelog – generate a changelog entry from a DEP3-style patch header</p> <h2>SYNOPSIS</h2>
<pre><code>dep3changelog patch [patch ...] [options] [-- [dch_options]]</code></pre><h2>DESCRIPTION</h2>
<p><b>dep3changelog</b> extracts the DEP3 patch headers from the given <i>patch</i> files and builds a changelog entry for each patch. If the patch author differs from the one detected from the <b>DEBEMAIL</b>, <b>NAME</b>, <b>DEBEMAIL</b>, or <b>EMAIL</b> environment variables, “Thanks to <i>author</i> &lt;<i>email</i>&gt;” is added to the changelog entry for that patch. Any <b>bug-debian</b> or <b>bug-ubuntu</b> fields are added as “Closes” to the changelog entry. The generated changelog entries are passed to <b>debchange</b> as an argument along with the given <i>dch_options</i>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b>, <b>-h</b></dt> 
<dd>Display a help message and exit successfully.</dd> 
<dt><b>--version</b></dt> 
<dd>Display version and copyright information and exit successfully.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DEBEMAIL</b>, <b>EMAIL</b>, <b>DEBFULLNAME</b>, <b>NAME</b></dt> 
<dd>See the above description of the use of these environment variables.</dd>
</dl> <h2>AUTHOR</h2>
<p>Steve Langasek &lt;vorlon@debian.org&gt;</p> <h2>SEE ALSO</h2>
<p><b>debchange</b>(1)</p>
