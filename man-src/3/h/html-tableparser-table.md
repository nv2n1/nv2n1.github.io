---
title: "HTML::TableParser::Table(3)"
name: "html-tableparser-table"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-tableparser-table/"
description: "HTML::TableParser::Table – support class for HTML::TableParser"
---

<p>HTML::TableParser::Table – support class for HTML::TableParser</p> <h2>VERSION</h2>
<p>version 0.43</p> <h2>DESCRIPTION</h2>
<p>This class is used to keep track of information related to a table and to create the information passed back to the user callbacks. It is in charge of marshalling the massaged header and row data to the user callbacks.</p>
<p>An instance is created when the controlling TableParser class finds a &quot;&lt;table&quot; tag. The object is given an id based upon which table it is to work on. Its methods are invoked from the TableParser callbacks when they run across an appropriate tag (&quot;tr&quot;, &quot;th&quot;, &quot;td&quot;). The object is destroyed when the matching &quot;/table&quot; tag is found.</p>
<p>Since tables may be nested, multiple <b>HTML::TableParser::Table</b> objects may exist simultaneously. <b>HTML::TableParser</b> uses two pieces of information held by this class -- ids and process. The first is an array of table ids, one element per level of table nesting. The second is a flag indicating whether this table is being processed (i.e. it matches a requested table) or being ignored. Since <b>HTML::TableParser</b> uses the ids information from an existing table to initialize a new table, it first creates an empty sentinel (place holder) table (by calling the <b>HTML::TableParser::Table</b> constructor with no arguments).</p>
<p>The class handles missing &quot;/tr&quot;, &quot;/td&quot;, and &quot;/th&quot; tags. As such (especially when handling multi-row headers) user callbacks may be slightly delayed (and data cached). It also handles rows with overlapping columns</p> <h2>METHODS</h2> <h3>new</h3> <h3>match_id</h3> <h3>req_match_id</h3> <h3>req_match_cols</h3> <h3>match_hdr</h3> <h3>match_req</h3> <h3>callback</h3> <h3>start_header</h3> <h3>end_header</h3> <h3>start_column</h3> <h3>end_column</h3> <h3>start_row</h3> <h3>end_row</h3> <h3>finish_header</h3> <h3>fix_texts</h3> <h3>text</h3> <h3>id</h3> <h3>ids</h3> <h3>process</h3> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=HTML-TableParser&gt; or by email to bug-HTML-TableParser@rt.cpan.org &lt;mailto:bug-HTML-TableParser@rt.cpan.org&gt;.</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>SOURCE</h2>
<p>The development version is on github at &lt;https://github.com/djerius/html-tableparser&gt; and may be cloned from &lt;git://github.com/djerius/html-tableparser.git&gt;</p> <h2>SEE ALSO</h2>
<p>Please see those modules/websites for more information related to this module.</p>
<dl> 
<dt>•</dt> 
<dd>HTML::TableParser</dd>
</dl> <h2>AUTHOR</h2>
<p>Diab Jerius &lt;djerius@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2018 by Smithsonian Astrophysical Observatory.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
