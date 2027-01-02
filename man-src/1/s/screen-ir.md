---
title: "screen-ir(1)"
name: "screen-ir"
section: "1"
letter: "s"
url: "/docs/linux/man/1-screen-ir/"
description: "screen-ir – Interactively Reattach to GNU Screen sessions"
---

<p><code>screen-ir</code> – Interactively Reattach to GNU Screen sessions</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>screen-ir</code></td> <td>[<var>additional screen options</var> …]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>screen-ir</code> uses iselect(1) to interactively reattach to running <code>screen</code> sessions.</p>
<p>Use the <code>screen</code> option <code>-d</code> or <code>-D</code> if you want to reattach to attached screen sessions.</p>
<p>Use the screen option <code>-x</code> if you want to attach to screen sessions without detaching them.</p> <h2>FILES</h2>
<p><code>screen-ir</code> sources ~/.screen-irrc if it exists. It recognizes two variables:</p>
<p>The contents of <code>SCREEN_OPTIONS</code> is given to <a href="/docs/linux/man/1-screen/">screen</a>(1) as command-line options. The default is <code>-r</code>. Use e.g. <code>-rd</code>, if you always want to reattach to already attached screen sessions.</p>
<p>The contents of <code>ISELECT_OPTIONS</code> is given to iselect(1) as command-line options. Default is empty. Use e.g. <code>-f</code> if you always want to see the interactive selection, even if there's only one screen session running, i.e. you have no choice.</p> <h2>AUTHORS</h2>
<p>Axel Beckert ⟨abe@debian.org⟩</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-screen/">screen</a>(1), iselect(1)</p>
