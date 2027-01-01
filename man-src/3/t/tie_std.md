---
title: "tie_std(3)"
name: "tie_std"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tie_std/"
description: "tie – Array persistence, standard data sources"
---

<p>tie – Array persistence, standard data sources</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require tie::std::log ?1.2?</p><p>package require tie::std::array ?1.2?</p><p>package require tie::std::rarray ?1.2?</p><p>package require tie::std::file ?1.2?</p><p>package require tie::std::growfile ?1.2?</p><p>package require tie::std::dsource ?1.2?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The packages listed as requirements for this document are internal packages providing the standard data sources of package <b>tie</b>, as described in section <i>STANDARD DATA SOURCE TYPES</i> of <b>tie</b>'s documentation.</p>
<p>They are automatically loaded and registered by <b>tie</b> when it itself is requested, and as such there is no need to request them on their own, although it is possible to do so.</p> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>tie</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>array, database, file, metakit, persistence, tie, untie</p> <h2>CATEGORY</h2>
<p>Programming tools</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2008-2021 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
