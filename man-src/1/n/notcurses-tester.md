---
title: "notcurses-tester(1)"
name: "notcurses-tester"
section: "1"
letter: "n"
url: "/docs/linux/man/1-notcurses-tester/"
description: "notcurses-tester – Notcurses unit testing"
---

<p>notcurses-tester – Notcurses unit testing</p> <h2>SYNOPSIS</h2>
<pre><code>notcurses-tester [-p datadir] [-lN]</code></pre><h2>DESCRIPTION</h2>
<p><b>notcurses-tester</b> drives the several hundred unit tests included with Notcurses. It requires several data files installed alongside Notcurses; if these are in an irregular location, supply <b>-p</b>.</p> <h2>OPTIONS</h2>
<p><b>-p</b> <b></b><b><i>path</i></b><b></b>: Look in the specified <b></b><b><i>path</i></b><b></b> for data files.</p>
<p><b>-lN</b>: Enable diagnostics/logging at level <b></b><b><i>N</i></b><b></b>. <b></b><b><i>N</i></b><b></b> must be between -1 and 7.</p> <h2>NOTES</h2>
<p>Valid <b>TERM</b> and <b>LANG</b> environment variables are necessary for <b>notcurses-tester</b>'s correct operation.</p> <h2>SEE ALSO</h2>
<p><b>notcurses(3)</b></p> <h2>AUTHORS</h2>
<p>nick black <a href="mailto:nickblack@linux.com">nickblack@linux.com</a>.</p>
