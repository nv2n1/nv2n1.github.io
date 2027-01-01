---
title: "empty_string(3)"
name: "empty_string"
section: "3"
letter: "e"
url: "/docs/linux/man/3-empty_string/"
description: "empty_string – Universal string NULL terminator. Allegro game programming library."
---

<p>empty_string – Universal string NULL terminator. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
extern char empty_string[];</code></pre><h2>DESCRIPTION</h2>
<p>You can't just rely on &quot;&quot; to be a valid empty string in any encoding format. This global buffer contains a number of consecutive zeros, so it will be a valid empty string no matter whether the program is running in ASCII, Unicode, or UTF-8 mode.</p>
