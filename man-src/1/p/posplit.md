---
title: "posplit(1)"
name: "posplit"
section: "1"
letter: "p"
url: "/docs/linux/man/1-posplit/"
description: "posplit – Split a PO file into a translated, fuzzy, and untranslated PO file."
---

<p>posplit – Split a PO file into a translated, fuzzy, and untranslated PO file.</p> <h2>SYNOPSIS</h2>
<p>posplit ./file.po</p><p>Where file.po is an existing PO file or PO compendium.</p><h2>DESCRIPTION</h2>
<p>Takes an existing PO file and splits it into three components: translated, untranslated and fuzzy. This is useful for reviewing translations or for extracting good translations from a compendium file.</p> <h2>BUGS</h2>
<p>Some relative path bugs thus the need for ./ before file.po</p>
