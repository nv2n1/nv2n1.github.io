---
title: "tickit_version(7)"
name: "tickit_version"
section: "7"
letter: "t"
url: "/docs/linux/man/7-tickit_version/"
description: "tickit_version_* – libtickit version queries"
---

<p>tickit_version_* – <i>libtickit</i> version queries</p> <h2>SYNOPSIS</h2>
<pre><code>#define TICKIT_VERSION_MAJOR
#define TICKIT_VERSION_MINOR
#define TICKIT_VERSION_PATCH
int tickit_version_major(void);
int tickit_version_minor(void);
int tickit_version_patch(void);</code></pre><h2>DESCRIPTION</h2>
<p>These three macros provide the version numbers of the development header at compiletime. The related functions return the version numbers from the running library. Between them they can be used to check at program startup that the library version is suitable to support the running program.</p> <h2>RETURN VALUE</h2>
<p>Each <b>tickit_version_*</b>() function returns a version integer.</p> <h2>SEE ALSO</h2>
<p><b>tickit</b>(7)</p>
