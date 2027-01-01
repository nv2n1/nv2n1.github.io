---
title: "Font::TTF::AATutils(3)"
name: "font-ttf-aatutils"
section: "3"
letter: "f"
url: "/docs/linux/man/3-font-ttf-aatutils/"
description: "Font::TTF::AATutils – Utility functions for AAT tables"
---

<p>Font::TTF::AATutils – Utility functions for AAT tables</p> <h3>($classes, $states) = AAT_read_subtable($fh, $baseOffset, $subtableStart, $limits)</h3> <h3>$length = AAT_write_state_table($fh, $classes, $states, $numExtraTables, $packEntry)</h3>
<p>$packEntry is a subroutine for packing an entry into binary form, called as</p>
<p>$dat = $packEntry($entry, $entryTable, $numEntries)</p>
<p>where the entry is a comma-separated list of nextStateOffset, flags, actions</p> <h3>($classes, $states, $entries) = AAT_read_state_table($fh, $numActionWords)</h3> <h3>($format, $lookup) = AAT_read_lookup($fh, $valueSize, $length, $default)</h3> <h3>AAT_write_lookup($fh, $format, $lookup, $valueSize, $default)</h3> <h2>AUTHOR</h2>
<p>Jonathan Kew &lt;http://scripts.sil.org/FontUtils&gt;.</p> <h2>LICENSING</h2>
<p>Copyright (c) 1998-2016, SIL International (http://www.sil.org)</p>
<p>This module is released under the terms of the Artistic License 2.0. For details, see the full text of the license in the file LICENSE.</p>
