---
title: "paperwork-cli(1)"
name: "paperwork-cli"
section: "1"
letter: "p"
url: "/docs/linux/man/1-paperwork-cli/"
description: "paperwork-cli – cli interface to paperwork"
---

<p>paperwork-cli - cli interface to paperwork</p> <h2>SYNOPSIS</h2>
<pre><code>paperwork-cli [-h] command</code></pre><h2>DESCRIPTION</h2>
<p>Interactive shell frontend for Paperwork.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-h,<b> --help</b></b></dt> 
<dd>Show help for paperwork-shell</dd>
</dl><dl> 
<dt><b><b>sync</b></b></dt> 
<dd>Synchronize the index(es) with the content of the work directory</dd> 
<dt><b><b>show</b> [<i>--pages</i>]</b></dt> 
<dd>Show the content of a document</dd>
</dl> <dl> 
<dt><b><i>--pages</i></b></dt> 
<dd>Pages to show: 1,4 or 1-10 (default: all)</dd>
</dl>
<dl> 
<dt><b><b>search</b> [<i>--limit</i>]</b></dt> 
<dd>Search keywords in documents</dd>
</dl> <dl> 
<dt><b><i>--limit, -l</i> <i>LIMIT</i></b></dt> 
<dd>Maximum number of results (default: 50)</dd>
</dl>
<dl> 
<dt><b><b>scanner</b> <i>subcommand</i></b></dt> 
<dd>Manage scanner configuration</dd>
</dl> <dl> 
<dt><b><i>list</i></b></dt> 
<dd>List all scanners and their possible settings</dd> 
<dt><b><i>get</i></b></dt> 
<dd>Show the currently selected scanner and its settings</dd> 
<dt><b><i>set</i> [<i>--source</i> SOURCE] [<i>--resolution</i> RESOLUTION] <i>device_id</i></b></dt> 
<dd>Define which scanner and which settings to use</dd>
</dl> <dl> 
<dt><b><i>--source</i> SOURCE</b></dt> 
<dd>Default source on the scanner to use (if not specified, one will be selected randomly)</dd> 
<dt><b><i>--resolution</i> RESOLUTION, <i>-r</i> RESOLUTION</b></dt> 
<dd>Default resolution (dpi ; default=300)</dd>
</dl>
<dl> 
<dt><b><b>scan</b> [<i>--doc_id</i> DOC_ID] <i>source_id`</i></b></dt> 
<dd>Scan pages</dd>
</dl> <dl> 
<dt><b><i>--doc_id</i> DOC_ID, <i>-d</i> DOC_ID</b></dt> 
<dd>Document to which the scanned pages must be added</dd>
</dl>
<dl> 
<dt><b><b>reset</b> [<i>--pages</i> PAGES] doc_id</b></dt> 
<dd>Reset a page to its original content <p><i>--pages</i> PAGES, <i>-p</i> PAGES</p> </dd> 
<dt><b><b>rename</b> <i>source_doc_id</i> <i>dest_doc_id</i></b></dt> 
<dd>Change a document identifier</dd>
</dl> <dl> 
<dt><b><i>source_doc_id</i></b></dt> 
<dd>Document to rename</dd> 
<dt><b><i>dest_doc_id</i></b></dt> 
<dd>New name for the document</dd>
</dl>
<dl> 
<dt><b><b>ocr</b> [<i>--pages</i> PAGES] doc_id</b></dt> 
<dd>OCR document or pages</dd>
</dl> <dl> 
<dt><b><i>--pages</i> PAGES, <i>-p</i> PAGES</b></dt> 
<dd>Pages to OCR (single integer, range or comma-separated list, default: all pages)</dd>
</dl>
<dl> 
<dt><b><b>move</b> <i>source_doc_id</i> <i>source_page</i> <i>dest_doc_id</i> <i>dest_page</i></b></dt> 
<dd>Move a page</dd>
</dl> <dl> 
<dt><b><i>source_doc_id</i></b></dt> 
<dd>Source document</dd> 
<dt><b><i>source_page</i></b></dt> 
<dd>Page to move</dd> 
<dt><b><i>dest_doc_id</i></b></dt> 
<dd>Destination document</dd> 
<dt><b><i>dest_page</i></b></dt> 
<dd>Target page number</dd>
</dl>
<dl> 
<dt><b><b>label</b> <i>subcommand</i></b></dt> 
<dd>Commands to manage labels</dd>
</dl> <dl> 
<dt><b><i>list</i></b></dt> 
<dd>Show labels</dd> 
<dt><b><i>show</i> [<i>doc_ids</i> [<i>doc_ids</i> ...]]</b></dt> 
<dd>Show labels from doc_ids</dd>
</dl> <dl> 
<dt><b><i>doc_ids</i></b></dt> 
<dd>Document(s)</dd>
</dl>
<dl> 
<dt><b><i>add</i> [<i>--color</i> COLOR] <i>doc_id</i> <i>label_name</i></b></dt> 
<dd>Add label <i>label_name</i> to document <i>doc_id</i> with optional color <i>COLOR</i></dd> 
<dt><b><i>remove</i> <i>doc_id</i> <i>label_name</i></b></dt> 
<dd>Remove label <i>label_name</i> from document <i>doc_id</i></dd> 
<dt><b><i>delete</i> <i>label_name</i></b></dt> 
<dd>Delete label <i>label_name</i></dd>
</dl>
<dl> 
<dt><b><b>import</b> [<i>--doc_id</i> DOC_ID] [<i>files</i> [<i>files</i> ...]]</b></dt> 
<dd>Import file(s)</dd>
</dl> <dl> 
<dt><b><i>files</i></b></dt> 
<dd>Files to import</dd> 
<dt><b><i>--doc_id</i>, <i>--doc</i>, <i>-d</i> DOC_ID</b></dt> 
<dd>Target document for import</dd>
</dl>
<dl> 
<dt><b><b>extra_text</b> <i>subcommand</i></b></dt> 
<dd>Manage additional text attached to documents</dd>
</dl> <dl> 
<dt><b><i>get</i></b></dt> 
<dd>Get a document additional text</dd> 
<dt><b><i>set</i></b></dt> 
<dd>Set a document additional text</dd>
</dl>
<dl> 
<dt><b><b>export</b> [<i>--pages</i> PAGES] [<i>--filters</i> FILTERS] [<i>--out</i> OUT] <i>doc_id</i></b></dt> 
<dd>Export a document, a page, or a set of pages.</dd>
</dl> <dl> 
<dt><b><i>doc_id</i></b></dt> 
<dd>Document to export</dd> 
<dt><b><i>--pages</i>, <i>-p</i> PAGES</b></dt> 
<dd>Pages to export (single integer, range or comma-separated list, default: all pages)</dd> 
<dt><b><i>--filters</i>, <i>-f</i> FILTERS</b></dt> 
<dd>Export filters. Specify this option once for each filter to apply (ex: '-f grayscale -f jpeg').</dd> 
<dt><b><i>--out</i>, <i>-o</i> OUT</b></dt> 
<dd>Output file/directory. If not specified, will list the filters that could be chained after those already specified.</dd>
</dl>
<dl> 
<dt><b><b>edit</b> [<i>--modifiers</i> MODIFIERS] [<i>--pages</i> PAGES] doc_id</b></dt> 
<dd>Edit page <p><i>doc_id</i></p> </dd>
</dl> <dl> 
<dt><b><i>--modifiers</i>, <i>-m</i> MODIFIERS</b></dt> 
<dd>List of image modifiers (comma separated, possible values: ['rotate_clockwise', 'rotate_counterclockwise', 'color_equalization'])</dd>
</dl>
<p><i>--pages</i>, <i>-p</i> PAGES</p>
<dl> 
<dt><b><b>delete</b> [<i>--pages</i> PAGES] [<i>doc_ids</i> [<i>doc_ids</i> ...]]</b></dt> 
<dd>Delete a document or a page</dd>
</dl> <dl> 
<dt><b><i>doc_ids</i></b></dt> 
<dd>Target documents</dd> 
<dt><b><i>--pages</i>, <i>-p</i> PAGES</b></dt> 
<dd>Pages to delete (single integer, range or comma-separated list, default: all pages)</dd>
</dl>
<dl> 
<dt><b><b>about</b></b></dt> 
<dd>About Paperwork</dd> 
<dt><b><b>plugins</b> <i>subcommand</i></b></dt> 
<dd>Manage paperwork-cli plugins</dd>
</dl> <dl> 
<dt><b><i>list</i></b></dt> 
<dd>Show plugins enabled for paperwork-cli</dd> 
<dt><b><i>add</i></b></dt> 
<dd>Add plugin in papaerwork-cli</dd> 
<dt><b><i>remove</i></b></dt> 
<dd>Remove plugin from paperwork-cli</dd> 
<dt><b><i>reset</i></b></dt> 
<dd>Clean up your mess by resetting the plugin list to its default value</dd> 
<dt><b><i>show</i></b></dt> 
<dd>Show information regarding a plugin (must be enabled)</dd>
</dl>
<dl> 
<dt><b><b>config</b> <i>subcommand</i></b></dt> 
<dd>Manage Paperwork configuration</dd>
</dl> <dl> 
<dt><b><i>get</i></b></dt> 
<dd>Get a value from Paperwork's configuration</dd> 
<dt><b><i>put</i></b></dt> 
<dd>Set a value in Paperwork's configuration</dd> 
<dt><b><i>show</i></b></dt> 
<dd>Show Paperwork's configuration</dd> 
<dt><b><i>list_types</i></b></dt> 
<dd>Show value types you can use from command line</dd>
</dl>
<h2>EXAMPLE</h2> <dl> 
<dt>•</dt> 
<dd>Export a document: <p><i>paperwork-cli</i> export 20150303_2314_39 -p 2 -f img_boxes -f grayscale -f jpeg -o ~/tmp/pouet.jpg</p> </dd>
</dl><h2>SEE ALSO</h2> <ul> <li>paperwork-json(1), paperwork-gtk(1)</li> <li>The paperwork frontend introduction (&lt;file:///usr/share/doc/paperwork-gtk/intro.pdf&gt;)</li> <li>The paperwork frontend usage manual (&lt;file:///usr/share/doc/paperwork-gtk/usage.pdf&gt;)</li>
</ul><h2>Author</h2>
<p>Thomas Perret, 2019-2020</p> <h2>Copyright</h2>
<p>GPL-3.0+</p>
