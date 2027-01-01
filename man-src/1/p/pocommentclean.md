---
title: "pocommentclean(1)"
name: "pocommentclean"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pocommentclean/"
description: "pocommentclean – Remove all translator comments from PO files."
---

<p>pocommentclean – Remove all translator comments from PO files.</p> <h2>SYNOPSIS</h2>
<p>pocommentclean [--backup] po-dir</p><p>where po-dir is a directory of existing PO files that you want to clean.</p><h2>DESCRIPTION</h2>
<p>pocommentclean will remove all translator comments from a directory of PO files.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--backup</b></dt> 
<dd>Create a backup file for each PO file converted, with the <i>.po.bak</i> extension.</dd>
</dl> <h2>OPERATION</h2>
<p>Using sed <b>pocommentclean</b> will delete all lines starting with # but which are not standard Gettext PO format lines. So it won't delete developer comments (#.), obsolete messages (#~), flags (#,) or locations (#:).</p> <h2>BUGS</h2>
<p><b>pocommentclean</b> cannot clean individual PO files, it only cleans directories.</p>
