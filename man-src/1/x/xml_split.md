---

title: "xml_split(1)"
name: "xml_split"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xml_split/"
description: "xml_split – \"xml_split\" takes a (presumably big) XML file and split it in several smaller files."
---

<pre>  xml_split - cut a big XML file into smaller chunks
</pre> <h2>DESCRIPTION</h2>
<p>&quot;xml_split&quot; takes a (presumably big) XML file and split it in several smaller files. The memory used is the memory needed for the biggest chunk (ie memory is reused for each new chunk).</p>
<p>It can split at a given level in the tree (the default, splits children of the root), or on a condition (using the subset of XPath understood by XML::Twig, so &quot;section&quot; or &quot;/doc/section&quot;).</p>
<p>Each generated file is replaced by a processing instruction that will allow &quot;xml_merge&quot; to rebuild the original document. The processing instruction format is &quot;&lt;?merge subdocs=[01] :&lt;filename&gt; ?&gt;&quot;</p>
<p>File names are &lt;file&gt;-&lt;nb&gt;.xml, with &lt;file&gt;-00.xml holding the main document.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-l &lt;level&gt;</dt> 
<dd>level to cut at: 1 generates a file for each child of the root, 2 for each grand child <p>defaults to 1</p> </dd> 
<dt>-c &lt;condition&gt;</dt> 
<dd>generate a file for each element that passes the condition <p>xml_split -c &lt;section&gt; will put each &quot;section&quot; element in its own file (nested sections are handled too)</p> <p>Note that at the moment this option is a lot slower than using &quot;-l&quot;</p> </dd> 
<dt>-s &lt;size&gt;</dt> 
<dd>generates files of (approximately) &lt;size&gt;. The content of each file is enclosed in a new element (&quot;xml_split::root&quot;), so it's well-formed XML. The size can be given in bytes, Kb, Mb or Gb.</dd> 
<dt>-g &lt;nb&gt;</dt> 
<dd>groups &lt;nb&gt; elements in a single file. The content of each file is enclosed in a new element (&quot;xml_split::root&quot;), so it's well-formed XML.</dd> 
<dt>-b &lt;name&gt;</dt> 
<dd>base name for the output, files will be named &lt;base&gt;-&lt;nb&gt;&lt;.ext&gt; <p>&lt;nb&gt; is a sequence number, see below &quot;--nb_digits&quot; &lt;ext&gt; is an extension, see below &quot;--extension&quot;</p> <p>defaults to the original file name (if available) or &quot;out&quot; (if input comes from the standard input)</p> </dd> 
<dt>-n &lt;nb&gt;</dt> 
<dd>number of digits in the sequence number for each file <p>if more digits than &lt;nb&gt; are needed, then they are used: if &quot;--nb_digits 2&quot; is used and 112 files are generated they will be named &quot;&lt;file&gt;-01.xml&quot; to &quot;&lt;file&gt;-112.xml&quot;</p> <p>defaults to 2</p> </dd> 
<dt>-e &lt;ext&gt;</dt> 
<dd>extension to use for generated files <p>defaults to the original file extension or &quot;.xml&quot;</p> </dd> 
<dt>-i</dt> 
<dd>use XInclude elements instead of Processing Instructions to mark where sub files need to be included</dd> 
<dt>-v</dt> 
<dd>verbose output <p>Note that this option can slow down processing considerably (by an order of magnitude) when generating lots of small documents</p> </dd> 
<dt>-V</dt> 
<dd>outputs version and exit</dd> 
<dt>-h</dt> 
<dd>short help</dd> 
<dt>-m</dt> 
<dd>man (requires pod2text to be in the path)</dd>
</dl> <h2>EXAMPLES</h2>
<pre>  xml_split foo.xml             # split at level 1
  xml_split -l 2 foo.xml        # split at level 2
  xml_split -c section foo.xml  # a file is generated for each section element
                                # nested sections are split properly
</pre> <h2>SEE ALSO</h2>
<p>XML::Twig, xml_merge</p> <h2>TODO</h2>
<dl> 
<dt>optimize the code</dt> 
<dd>any idea welcome! I have already implemented most of what I thought would improve performances.</dd> 
<dt>provide other methods that PIs to keep merge information</dt> 
<dd>XInclude is a good candidate (alpha support added in 0.04). <p>using entities, which would seem the natural way to do it, doesn't work, as they make it impossible to have both the main document and the sub docs to be well-formed if the sub docs include sub-sub docs (you can't have entity declarations in an entity)</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Michel Rodriguez &lt;mirod@cpan.org&gt;</p> <h2>LICENSE</h2>
<p>This tool is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
