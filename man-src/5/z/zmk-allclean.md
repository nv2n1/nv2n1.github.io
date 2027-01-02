---
title: "zmk.AllClean(5)"
name: "zmk-allclean"
section: "5"
letter: "z"
url: "/docs/linux/man/5-zmk-allclean/"
description: "AllClean – template for files that can built and cleaned"
---

<p><code>AllClean</code> – template for files that can built and cleaned</p> <h2>SYNOPSIS</h2>
<pre><code>include z.mk
$(eval $(call ZMK.Expand,AllClean,instanceName))</code></pre><h2>DESCRIPTION</h2>
<p>The <code>AllClean</code> template once <i>expanded</i> with a target <i>instance name</i> makes <code>all</code> depend on <code>$(instanceName)</code>, and makes <code>clean</code> remove <code>$(instanceName)</code>. It can be used to avoid duplicating the same two rules across many buildable entities. It is used internally by other templates.</p>
<p>Actual rules for building <code>$(instanceName)</code> need to be provided separately.</p> <h2>TARGETS</h2>
<p>This module provides the following targets.</p> <h3>all</h3>
<p>This <i>phony</i> target depends on <code>$(instanceName)</code>.</p> <h3>clean</h3>
<p>This <i>phony</i> target removes <code>$(instanceName)</code>.</p> <h2>VARIABLES</h2>
<p>This module does not provide any variables.</p> <h2>HISTORY</h2>
<p>The <code>AllClean</code> template first appeared in zmk 0.3</p> <h2>AUTHORS</h2>
<p>Zygmunt Krynicki &lt;<a href="mailto:me@zygoon.pl">me@zygoon.pl</a>&gt;</p>
