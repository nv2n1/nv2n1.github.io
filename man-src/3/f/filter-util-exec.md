---
title: "Filter::Util::Exec(3)"
name: "filter-util-exec"
section: "3"
letter: "f"
url: "/docs/linux/man/3-filter-util-exec/"
description: "Filter::Util::Exec – exec source filter"
---

<p>Filter::Util::Exec – exec source filter</p> <h2>SYNOPSIS</h2>
<pre><code>    use Filter::Util::Exec;</code></pre><h2>DESCRIPTION</h2>
<p>This module is provides the interface to allow the creation of <i>Source</i> <i>Filters</i> which use a Unix coprocess.</p>
<p>See Filter::exec, Filter::cpp and Filter::sh for examples of the use of this module.</p>
<p>Note that the size of the buffers is limited to 32-bit.</p> <h3><b>filter_add()</b></h3>
<p>The function, &quot;filter_add&quot; installs a filter. It takes one parameter which should be a reference. The kind of reference used will dictate which of the two filter types will be used.</p>
<p>If a CODE reference is used then a <i>closure filter</i> will be assumed.</p>
<p>If a CODE reference is not used, a <i>method filter</i> will be assumed. In a <i>method filter</i>, the reference can be used to store context information. The reference will be <i>blessed</i> into the package by &quot;filter_add&quot;.</p>
<p>See Filter::Util::Call for examples of using context information using both <i>method filters</i> and <i>closure filters</i>.</p> <h2>AUTHOR</h2>
<p>Paul Marquess</p> <h2>DATE</h2>
<p>11th December 1995.</p>
