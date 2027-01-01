---
title: "rezip(1)"
name: "rezip"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rezip/"
description: "rezip – recompress everything recursively"
---

<p>rezip – recompress everything recursively</p> <h2>Syntax</h2>
<p><b>rezip</b> <i>{ziparchive|directory}</i>...</p> <h2>Description</h2>
<p>rezip recompresses ZIP archives (including those disguised as JAR, and OpenDocuments), PNG and JPEG images with maximum lossless compression settings. It is used to improve on files which have originally only compressed with default settings, which are usually lower than maximum.</p> <h2>Options</h2>
<p>rezip takes directory names or ZIP archives as input. Passing a file object that is not ZIP is not supported and will leave that file unprocessed.</p> <h2>See also</h2>
<p><b>hxtools</b>(7)</p>
