---

title: "xml_merge(1)"
name: "xml_merge"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xml_merge/"
description: "xml_merge – \"xml_merge\" takes several xml files that have been split using \"xml_split\" and recreates a single file."
---

<pre>  xml_merge - merge back XML files split with C&lt;xml_split&gt;
</pre> <h2>DESCRIPTION</h2>
<p>&quot;xml_merge&quot; takes several xml files that have been split using &quot;xml_split&quot; and recreates a single file.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-o &lt;output_file&gt;</dt> 
<dd>unless this option is used the program output goes to STDOUT</dd> 
<dt>-i</dt> 
<dd>the files use XInclude instead of processing instructions (they were created using the &quot;-i&quot; option in &quot;xml_split&quot;)</dd> 
<dt>-v</dt> 
<dd>verbose output</dd> 
<dt>-V</dt> 
<dd>outputs version and exit</dd> 
<dt>-h</dt> 
<dd>short help</dd> 
<dt>-m</dt> 
<dd>man (requires pod2text to be in the path)</dd>
</dl> <h2>EXAMPLES</h2>
<pre>  xml_merge foo-00.xml             # output to stdout
  xml_merge -o foo.xml foo-00.xml  # output to foo.xml
</pre> <h2>SEE ALSO</h2>
<p>XML::Twig, xml_split</p>  <h2>AUTHOR</h2>
<p>Michel Rodriguez &lt;mirod@cpan.org&gt;</p> <h2>LICENSE</h2>
<p>This tool is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
