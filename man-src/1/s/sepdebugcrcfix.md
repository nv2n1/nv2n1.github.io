---
title: "sepdebugcrcfix(1)"
name: "sepdebugcrcfix"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sepdebugcrcfix/"
description: "sepdebugcrcfix – fixes CRC for separate .debug files"
---

<p>sepdebugcrcfix – fixes CRC for separate .debug files</p> <h2>SYNOPSIS</h2>
<pre><code>sepdebugcrcfix DEBUG_DIR FILEs</code></pre><h2>DESCRIPTION</h2>
<p>Fixes CRC in .debug files under DEBUG_DIR for the given FILEs</p>
<p>DEBUG_DIR is usually &quot;usr/lib/debug&quot;. FILEs should have relative paths. The relative paths will be used to find the corresponding .debug files under DEBUGDIR</p>
