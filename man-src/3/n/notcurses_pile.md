---
title: "notcurses_pile(3)"
name: "notcurses_pile"
section: "3"
letter: "n"
url: "/docs/linux/man/3-notcurses_pile/"
description: "notcurses_pile – operations on Notcurses piles"
---

<p>notcurses_pile – operations on Notcurses piles</p> <h2>SYNOPSIS</h2>
<pre><code>struct ncplane* notcurses_top(struct notcurses* n);
struct ncplane* notcurses_bottom(struct notcurses* n);
struct ncplane* ncpile_top(struct ncplane* n);
struct ncplane* ncpile_bottom(struct ncplane* n);</code></pre><h2>DESCRIPTION</h2>
<p>Notcurses does not export the <b>ncpile</b> type, nor any functionality that uses it directly. Piles are nonetheless an important concept in Notcurses. Functions which operate on piles (e.g. <b>ncpile_render(3)</b> are invoked with any <b>ncplane</b> within that pile.</p>
<p>Piles are collections of <b>ncplane</b>s, independent from one another for purposes of rendering and also thread-safety. While only one pile can be rasterized (written to the display) at a time, arbitrary concurrent actions can be safely performed on distinct piles. Piles do not compose: rasterizing a pile destroys any overlapping material.</p>
<p>A pile is created in one of three ways:</p>
<dl> 
<dt>•</dt> 
<dd><b>ncpile_create(3)</b> is called,</dd> 
<dt>•</dt> 
<dd><b>ncvisual_blit(3)</b> is called with a <b>NULL</b> target plane <b></b><b><i>n</i></b><b></b>, or</dd> 
<dt>•</dt> 
<dd><b>ncplane_reparent(3)</b> is called with <b></b><b><i>n</i></b><b></b> equal to <b></b><b><i>newparent</i></b><b></b>, and <b></b><b><i>n</i></b><b></b> is not already a root plane.</dd>
</dl>
<p>A pile is destroyed whenever its last <b>ncplane</b> is destroyed, or reparented into some other pile.</p>
<p>The planes of a pile are totally ordered along the z-axis. <b>ncpile_top</b> and <b>ncpile_bottom</b> return the topmost and bottommost planes, respectively, of the pile containing their argument. <b>notcurses_top</b> and <b>notcurses_bottom</b> do the same for the standard pile.</p>   <h2>SEE ALSO</h2>
<p><b>notcurses(3)</b>, <b>notcurses_plane(3)</b>, <b>notcurses_render(3)</b>, <b>notcurses_visual(3)</b></p> <h2>AUTHORS</h2>
<p>nick black <a href="mailto:nickblack@linux.com">nickblack@linux.com</a>.</p>
