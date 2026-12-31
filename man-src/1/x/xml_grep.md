---

title: "xml_grep(1)"
name: "xml_grep"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xml_grep/"
description: "xml_grep – grep XML files looking for specific elements"
---

<p>xml_grep – grep XML files looking for specific elements</p> <h2>SYNOPSYS</h2>
<pre>  xml_grep [options] &lt;file list&gt;
</pre>
<p>or</p>

<pre>  xml_grep &lt;xpath expression&gt; &lt;file list&gt;
</pre>
<p>By default you can just give &quot;xml_grep&quot; an XPath expression and a list of files, and get an XML file with the result.</p>
<p>This is equivalent to writing</p>

<pre>  xml_grep --group_by_file file --pretty_print indented --cond &lt;file list&gt;
</pre> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>brief help message</dd> 
<dt><b>--man</b></dt> 
<dd>full documentation</dd> 
<dt><b>--Version</b></dt> 
<dd>display the tool version</dd> 
<dt><b>--root</b> &lt;cond&gt;</dt> 
<dd>look for and return xml chunks matching &lt;cond&gt; <p>if neither &quot;--root&quot; nor &quot;--file&quot; are used then the element(s) that trigger the &quot;--cond&quot; option is (are) used. If &quot;--cond&quot; is not used then all elements matching the &lt;cond&gt; are returned</p> <p>several &quot;--root&quot; can be provided</p> </dd> 
<dt><b>--cond</b> &lt;cond&gt;</dt> 
<dd>return the chunks (or file names) only if they contain elements matching &lt;cond&gt; <p>several &quot;--cond&quot; can be provided (in which case they are OR'ed)</p> </dd> 
<dt><b>--files</b></dt> 
<dd>return only file names (do not generate an XML output) <p>usage of this option precludes using any of the options that define the XML output: &quot;--roots&quot;, &quot;--encoding&quot;, &quot;--wrap&quot;, &quot;--group_by_file&quot; or &quot;--pretty_print&quot;</p> </dd> 
<dt><b>--count</b></dt> 
<dd>return only the number of matches in each file <p>usage of this option precludes using any of the options that define the XML output: &quot;--roots&quot;, &quot;--encoding&quot;, &quot;--wrap&quot;, &quot;--group_by_file&quot; or &quot;--pretty_print&quot;</p> </dd> 
<dt><b>--strict</b></dt> 
<dd>without this option parsing errors are reported to STDOUT and the file skipped</dd> 
<dt><b>--date</b></dt> 
<dd>when on (by default) the wrapping element get a &quot;date&quot; attribute that gives the date the tool was run. <p>with &quot;--nodate&quot; this attribute is not added, which can be useful if you need to compare 2 runs.</p> </dd> 
<dt><b>--encoding</b> &lt;enc&gt;</dt> 
<dd>encoding of the xml output (utf-8 by default)</dd> 
<dt><b>--nb_results</b> &lt;nb&gt;</dt> 
<dd>output only &lt;nb&gt; results</dd> 
<dt><b>--by_file</b></dt> 
<dd>output only &lt;nb&gt; results by file</dd> 
<dt><b>--wrap</b> &lt;tag&gt;</dt> 
<dd>wrap the xml result in the provided tag (defaults to 'xml_grep') <p>If wrap is set to an empty string (&quot;--wrap ''&quot;) then the xml result is not wrapped at all.</p> </dd> 
<dt><b>--nowrap</b></dt> 
<dd>same as using &quot;--wrap ''&quot;: the xml result is not wrapped.</dd> 
<dt><b>--descr</b> &lt;string&gt;</dt> 
<dd>attributes of the wrap tag (defaults to &quot;version=&quot;&lt;VERSION&gt;&quot; date=&quot;&lt;date&gt;&quot;&quot;)</dd> 
<dt><b>--group_by_file</b> &lt;optional_tag&gt;</dt> 
<dd>wrap results for each files into a separate element. By default that element is named &quot;file&quot;. It has an attribute named &quot;filename&quot; that gives the name of the file. <p>the short version of this option is <b>-g</b></p> </dd> 
<dt><b>--exclude</b> &lt;condition&gt;</dt> 
<dd>same as using &quot;-v&quot; in grep: the elements that match the condition are excluded from the result, the input file(s) is (are) otherwise unchanged <p>the short form of this option is <b>-v</b></p> </dd> 
<dt><b>--pretty_print</b> &lt;optional_style&gt;</dt> 
<dd>pretty print the output using XML::Twig styles ('&quot;indented&quot;', '&quot;record&quot;' or '&quot;record_c&quot;' are probably what you are looking for) <p>if the option is used but no style is given then '&quot;indented&quot;' is used</p> <p>short form for this argument is <b>-s</b></p> </dd> 
<dt><b>--text_only</b></dt> 
<dd>Displays the text of the results, one by line.</dd> 
<dt><b>--html</b></dt> 
<dd>Allow HTML input, files are converted using HTML::TreeBuilder</dd> 
<dt><b>--Tidy</b></dt> 
<dd>Allow HTML input, files are converted using HTML::Tidy</dd>
</dl> <h3>Condition Syntax</h3>
<p>&lt;cond&gt; is an XPath-like expression as allowed by XML::Twig to trigger handlers.</p>
<p>examples: <br/> 'para' <br/> 'para[@compact=&quot;compact&quot;]' <br/> '*[@urgent]' <br/> '*[@urgent=&quot;1&quot;]' <br/> 'para[<b>string()</b>=&quot;WARNING&quot;]'</p>
<p>see XML::Twig for a more complete description of the &lt;cond&gt; syntax</p>
<p>options are processed by Getopt::Long so they can start with '-' or '--' and can be abbreviated (&quot;-r&quot; instead of &quot;--root&quot; for example)</p> <h2>DESCRIPTION</h2>
<p><b>xml_grep</b> does a grep on XML files. Instead of using regular expressions it uses XPath expressions (in fact the subset of XPath supported by XML::Twig)</p>
<p>the results can be the names of the files or XML elements containing matching elements.</p> <h2>SEE ALSO</h2>
<p>XML::Twig Getopt::Long</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Michel Rodriguez &lt;mirod@xmltwig.com&gt;</p>
