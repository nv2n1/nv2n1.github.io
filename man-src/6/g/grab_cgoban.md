---
title: "grab_cgoban(6)"
name: "grab_cgoban"
section: "6"
letter: "g"
url: "/docs/linux/man/6-grab_cgoban/"
description: "grab_cgoban – take a snapshot of a cgoban board"
---

<p>grab_cgoban – take a snapshot of a cgoban board</p> <h2>SYNOPSIS</h2>
<pre><code>grab_cgoban [ filename.gif ]</code></pre><h2>DESCRIPTION</h2>
<p>This shell script looks for a cgoban window, grabs the displayed Go board and saves it as a GIF file. It can use imagemagick or pbmplus to convert the image to GIF. If it can't find either, it will save it as an XWD image instead. In that case it will add the extension <b>.xwd</b> to the filename supplied.</p> <h2>AUTHOR</h2>
<p>Anthony Thyssen &lt;anthony@cit.gu.edu.au&gt;.</p>
<p>This manual page was provided by Richard Braakman &lt;dark@xs4all.nl&gt;.</p>
