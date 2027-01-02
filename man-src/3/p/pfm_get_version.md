---
title: "pfm_get_version(3)"
name: "pfm_get_version"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pfm_get_version/"
description: "pfm_get_version – get library version"
---

<p>pfm_get_version – get library version</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;perfmon/pfmlib.h&gt;
int pfm_get_version(void);</code></pre><h2>DESCRIPTION</h2>
<p>This function can be called at any time to get the revision level of the library. It is not necessary to have invoked <b>pfm_initialize()</b> prior to calling this function.</p>
<p>The revision number is composed of two fields: a major number and a minor number. Both can be extracted using macros provided in the header file:</p>
<dl> 
<dt><b>PFMLIB_MAJ_VERSION(v)</b></dt> 
<dd>returns the major number encoded in v.</dd> 
<dt><b>PFMLIB_MIN_VERSION(v)</b></dt> 
<dd>returns the minor number encoded in v.</dd>
</dl> <h2>RETURN</h2>
<p>The function is always successful, i.e., it always returns the 32-bit version number.</p>  <h2>AUTHOR</h2>
<p>Stephane Eranian &lt;eranian@gmail.com&gt;</p>
