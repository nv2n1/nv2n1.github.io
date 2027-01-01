---
title: "pocount(1)"
name: "pocount"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pocount/"
description: "pocount – Produces word counts and other statistics from a PO file."
---

<p>pocount – Produces word counts and other statistics from a PO file.</p> <h2>SYNOPSIS</h2>
<pre><code>pocount [--csv] [directory|file(s)]</code></pre><h2>DESCRIPTION</h2>
<p><b>pocount</b> will count the number of strings and words in a PO file.</p>
<p>If no files or directories argument are provided, <b>pocount</b> will recurse through all files from the current directory. Otherwise, it will recurse and count all files in the specified directory or in the specified PO files.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--csv</b></dt> 
<dd>changes the output format to CSV (Comma Separated Values) for import into a spreadsheet.</dd>
</dl> <h2>OUTPUT</h2>
<p>In normal mode the following output is given:</p>
<p> <br/> avmedia/source/viewer.po <br/> type strings words (source) words (translation) <br/> translated: 1 3 3 <br/> fuzzy: 0 0 n/a <br/> untranslated: 4 22 n/a <br/> Total: 5 25 3 <br/> review 1 3 n/a</p>
<p>In CSV mode the following output is shown:</p>
<p> <br/> Filename, Translated Messages, Translated Source Words, Translated Target Words, Fuzzy Messages, Fuzzy Source Words, Untranslated Messages, Untranslated Source Words, Review Messages, Review Source Words <br/> avmedia/source/viewer.po, 1, 3, 3, 0, 0, 4, 22, 1, 3</p>
<p>Totals are not provided in CSV mode. In normal mode a grand total and file count is provided if the number of files is greater than one.</p> <h2>BUGS</h2>
<p>There are some miscounts related to word breaks.</p>
