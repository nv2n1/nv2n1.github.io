---
title: "spec-beautifier(1)"
name: "spec-beautifier"
section: "1"
letter: "s"
url: "/docs/linux/man/1-spec-beautifier/"
description: "spec-beautifier – program to clean up RPM .spec files"
---

<p>spec-beautifier – program to clean up RPM .spec files</p> <h2>Syntax</h2>
<p><b>spec-beautifier</b> [<b>-d</b>|<b>-r</b>] [<i>file</i>...]</p> <h2>Description</h2>
<p>spec-beautifier checks .spec files, as used for rpmbuild(1), for inconsistencies and corrects them where possible, or emits a warnings to notify the user of required manual intervention.</p> <h2>Options</h2>
<p>Without any options, the files are processed and the result is written to stdout (sort of a dry run).</p>
<dl> 
<dt><b>-d</b></dt> 
<dd>Instead of printing the substituted text, print a diff-like output with &quot;-&quot; and &quot;+&quot; lines, showing the differences applied.</dd> 
<dt><b>-r</b></dt> 
<dd>Not so dry run: Modify files in place.</dd>
</dl> <h2>See also</h2>
<p><b>hxtools</b>(7)</p>
