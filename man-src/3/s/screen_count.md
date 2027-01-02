---
title: "screen_count(3)"
name: "screen_count"
section: "3"
letter: "s"
url: "/docs/linux/man/3-screen_count/"
description: "screen_count – gives number of back-end screens"
---

<p>screen_count – gives number of back-end screens</p> <h2>SYNOPSIS</h2>
<pre><code>int screen_count(xosd * osd)</code></pre><h2>DESCRIPTION</h2>
<p>screen_count gives an integer representing the number of screens on the X11 connection</p> <h2>ARGUMENTS</h2>
<p>Takes xosd * osd as an argument, representing the X11 connection</p> <h2>RETURN VALUE</h2>
<p>Returns nscreens, which is the number of back-end screens i.e. physical monitors or analogues</p> <h2>AUTHOR</h2>
<p>libXosd team at Western Washington University</p>
