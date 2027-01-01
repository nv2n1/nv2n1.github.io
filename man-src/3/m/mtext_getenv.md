---
title: "mtext_getenv(3)"
name: "mtext_getenv"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mtext_getenv/"
description: "mtext_getenv –"
---

<p>mtext_getenv –</p>

 <h2>SYNOPSIS</h2>
<pre><code>MText* mtext_getenv (const char * name)</code></pre><h2>DESCRIPTION</h2>
<p>Get an environment variable. The <b>mtext_getenv()</b> function searches the environment variable list for a string that matches the string pointed to by <b>name</b>.</p>
<p>If there is a match, the function decodes the value according to the current locale (LC_CTYPE) into an M-text, and return that M-text.</p>
<p>If there is no match, the function returns NULL.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
