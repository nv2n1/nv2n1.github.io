---
title: "obex-folder-listing(1)"
name: "obex-folder-listing"
section: "1"
letter: "o"
url: "/docs/linux/man/1-obex-folder-listing/"
description: "obex-folder-listing – create an obex folder-listing object"
---

<p>obex-folder-listing – create an obex folder-listing object</p> <h2>SYNOPSIS</h2>
<pre><code>obex-folder-listing [-P] [-H] [-t] [-p] [-o] [-g] [-h]</code></pre><h2>DESCRIPTION</h2>
<p>An OBEX folder-listing is a XML formatted description of a directory.</p> <h2>OPTIONS</h2>
<p><b>-P</b></p>
<p>Show parent folder indicator. This should be used on all directories that are not the exported root directory.</p>
<p><b>-H</b></p>
<p>Also list hidden files/directories.</p>
<p><b>-t</b></p>
<p>Show time attributes.</p>
<p><b>-p</b></p>
<p>Show permission attributes.</p>
<p><b>-o</b></p>
<p>Show file owner attribute.</p>
<p><b>-g</b></p>
<p>Show file group attribute.</p>
<p><b>-h</b></p>
<p>Show the help message.</p> <h2>AUTHORS</h2>
<p><b>Hendrik Sattler</b> &lt;post@hendrik-sattler.de&gt;</p>
<p>conversion to docbook, all other changes</p>
<p><b>Eugeniy Meshcheryakov</b> &lt;eugen@debian.org&gt;</p>
<p>texted the first version of the obexpushd manpage</p>
