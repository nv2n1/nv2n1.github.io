---
title: "data_behind(3)"
name: "data_behind"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data_behind/"
description: "data_ahead, data_behind – test for off-screen data in given forms"
---

<p><b>data_ahead</b>, <b>data_behind</b> - test for off-screen data in given forms</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;form.h&gt;
bool data_ahead(const FORM *form);
bool data_behind(const FORM *form);</code></pre><h2>DESCRIPTION</h2>
<p>The function <b>data_ahead</b> tests whether there is off-screen data ahead in the given form. It returns TRUE (1) or FALSE (0).</p>
<p>The function <b>data_behind</b> tests whether there is off-screen data behind in the given form. It returns TRUE (1) or FALSE (0).</p> <h2>PORTABILITY</h2>
<p>These routines emulate the System V forms library. They were not supported on Version 7 or BSD versions.</p> <h2>AUTHORS</h2>
<p>Juergen Pfeifer. Manual pages and adaptation for new curses by Eric S. Raymond.</p> <h2>SEE ALSO</h2>
<p><b>ncurses</b>(3NCURSES), <b>form</b>(3FORM)</p>
