---
title: "RkInitialize(3)"
name: "rkinitialize"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rkinitialize/"
description: "RkInitialize – initialize the kana-kanji conversion functions"
---

<p><b><i>RkInitialize</i></b> - initialize the kana-kanji conversion functions</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;canna/RK.h&gt;
int RkInitialize(dhdpath)
char *dhdpath;</code></pre><h2>DESCRIPTION</h2>
<p><i>RkInitialize</i> initiates the kana-kanji conversion functions. <i>dhdpath</i> names the dictionary home directory.</p>
<p>Because this library permits multiple kana-kanji conversions to proceed concurrently, it uses the conversion context method of control to manage the kana-kanji conversions. Each context contains internal data needed to perform a kana-kanji conversion.</p>
<p>Users identify the conversion contexts from one another by their context number. A context number is an integer of 0 or greater and is used as the first parameter of the kana-kanji conversion function.</p>
<p>Right after the kana-kanji conversion functions are initialized by <i>RkInitialize</i>, only the standard context with context number 0 exists. Applications using only one context can use the standard context.</p> <h2>RETURN VALUE</h2>
<p>This function returns <b><i>0</i></b> if successful; otherwise, it returns <b><i>-1</i></b>.</p> <h2>SEE ALSO</h2>
<p><b><i>RkFinalize</i></b>(3)</p>
