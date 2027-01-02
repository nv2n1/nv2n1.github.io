---
title: "dascrubber(1)"
name: "dascrubber"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dascrubber/"
description: "dascrubber – alignment-based scrubbing pipeline for DNA sequencing reads"
---

<p>dascrubber – alignment-based scrubbing pipeline for DNA sequencing reads</p> <h2>DESCRIPTION</h2>
<p>The Dazzler Scrubbing Suite produces a set of edited reads that are guaranteed to (a) be continuous stretches of the underlying genome (i.e. no unremoved adapters and not chimers) and (b) have no very low quality stretches (i.e. the error rate never exceeds some reasonable maximum, 20% or so in the case of Pacbio data). Its secondary goal is to do so with the minimum removal of data and splitting of reads.</p> <h2>OPTIONS</h2>
<p>For a complete description of available commands and their options, see the README file in /usr/share/doc/dascrubber/</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-daligner/">daligner</a></b>(1), <b><a href="/docs/linux/man/1-dazzdb/">dazzdb</a></b>(1).</p>
