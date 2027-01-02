---
title: "jome-ctl(1)"
name: "jome-ctl"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jome-ctl/"
description: "jome-ctl – control a jome server"
---

<p>jome-ctl – control a jome server</p> <h2>SYNOPSIS</h2>
<pre><code>jome-ctl SERVER-NAME [pick | quit]</code></pre><h2>DESCRIPTION</h2>
<p><b>jome-ctl</b> controls the <b>jome</b>(1) server named <i>SERVER-NAME</i>.</p>
<p>See the “Server mode” section and <b>-s</b> option of <b>jome</b>(1) to learn more.</p>
<p>On Unix, <b>jome-ctl</b> reads from and writes to the socket file <b>/tmp/</b><i>SERVER-NAME</i>.</p>
<p>The two available commands are:</p>
<p><b>pick</b> (default)</p>
<p>Show the window of the jome server <i>SERVER-NAME</i> to pick an emoji.</p><p>If you accept an emoji, then jome closes its window and sends what it prints to the standard output to <b>jome-ctl</b> which prints it as is and exits with status 0.</p>
<p>If you cancel (press <b>Escape</b> or <b>Ctrl</b>+<b>C</b>, or close the window), then <b>jome-ctl</b> doesn’t print anything and exits with status 1.</p> <p><b>quit</b></p>
<p>Terminate the jome server <i>SERVER-NAME</i>, also removing the associated socket file.</p> <h2>EXIT STATUS</h2>
<p><b>0</b> when the jome server accepts an emoji or <b>1</b> otherwise.</p> <h2>ABOUT</h2>
<p><b>jome</b> was originally written by and is maintained by, as of jome 1.5.0, Philippe Proulx (<b>eepp</b>).</p>
<p>GitHub project: ⟨https://github.com/eepp/jome⟩.</p> <h2>SEE ALSO</h2>
<p><b>jome</b>(1)</p>
