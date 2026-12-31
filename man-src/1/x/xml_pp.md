---

title: "xml_pp(1)"
name: "xml_pp"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xml_pp/"
description: "xml_pp – xml pretty-printer"
---

<p>xml_pp – xml pretty-printer</p> <h2>SYNOPSYS</h2>
<p>xml_pp [options] [&lt;files&gt;]</p> <h2>DESCRIPTION</h2>
<p>XML pretty printer using XML::Twig</p> <h2>OPTIONS</h2>
<dl> 
<dt>-i[&lt;extension&gt;]</dt> 
<dd>edits the file(s) in place, if an extension is provided (no space between &quot;-i&quot; and the extension) then the original file is backed-up with that extension <p>The rules for the extension are the same as Perl's (see perldoc perlrun): if the extension includes no &quot;*&quot; then it is appended to the original file name, If the extension does contain one or more &quot;*&quot; characters, then each &quot;*&quot; is replaced with the current filename.</p> </dd> 
<dt>-s &lt;style&gt;</dt> 
<dd>the style to use for pretty printing: none, nsgmls, nice, indented, record, or record_c (see XML::Twig docs for the exact description of those styles), 'indented' by default</dd> 
<dt>-p &lt;tag(s)&gt;</dt> 
<dd>preserves white spaces in tags. You can use several &quot;-p&quot; options or quote the tags if you need more than one</dd> 
<dt>-e &lt;encoding&gt;</dt> 
<dd>use XML::Twig output_encoding (based on Text::Iconv or Unicode::Map8 and Unicode::String) to set the output encoding. By default the original encoding is preserved. <p>If this option is used the XML declaration is updated (and created if there was none).</p> <p>Make sure that the encoding is supported by the parser you use if you want to be able to process the pretty_printed file (XML::Parser does not support 'latin1' for example, you have to use 'iso-8859-1')</p> </dd> 
<dt>-l</dt> 
<dd>loads the documents in memory instead of outputting them as they are being parsed. <p>This prevents a bug (see BUGS) but uses more memory</p> </dd> 
<dt>-f &lt;file&gt;</dt> 
<dd>read the list of files to process from &lt;file&gt;, one per line</dd> 
<dt>-v</dt> 
<dd>verbose (list the current file being processed)</dd> 
<dt>--</dt> 
<dd>stop argument processing (to process files that start with -)</dd> 
<dt>-h</dt> 
<dd>display help</dd>
</dl> <h2>EXAMPLES</h2>
<pre>  xml_pp foo.xml &gt; foo_pp.xml           # pretty print foo.xml 
  xml_pp &lt; foo.xml &gt; foo_pp.xml         # pretty print from standard input
  xml_pp -v -i.bak *.xml                # pretty print .xml files, with backups
  xml_pp -v -i'orig_*' *.xml            # backups are named orig_&lt;filename&gt;
  xml_pp -i -p pre foo.xhtml            # preserve spaces in pre tags
  
  xml_pp -i.bak -p 'pre code' foo.xml   # preserve spaces in pre and code tags
  xml_pp -i.bak -p pre -p code foo.xml  # same
  xml_pp -i -s record mydb_export.xml   # pretty print using the record style
  xml_pp -e utf8 -i foo.xml             # output will be in utf8
  xml_pp -e iso-8859-1 -i foo.xml       # output will be in iso-8859-1
  xml_pp -v -i.bak -f lof               # pretty print in place files from lof
  
  xml_pp -- -i.xml                      # pretty print the -i.xml file
  xml_pp -l foo.xml                     # loads the entire file in memory 
                                        # before pretty printing it
  xml_pp -h                             # display help
</pre> <h2>BUGS</h2>
<p>Elements with mixed content that start with an embedded element get an extra \n</p>

<pre>  &lt;elt&gt;&lt;b&gt;b&lt;/b&gt;toto&lt;b&gt;bold&lt;/b&gt;&lt;/elt&gt;
</pre>
<p>will be output as</p>

<pre>  &lt;elt&gt;
    &lt;b&gt;b&lt;/b&gt;toto&lt;b&gt;bold&lt;/b&gt;&lt;/elt&gt;
</pre>
<p>Using the &quot;-l&quot; option solves this bug (but uses more memory)</p> <h2>TODO</h2>
<p>update XML::Twig to use Encode with perl 5.8.0</p> <h2>AUTHOR</h2>
<p>Michel Rodriguez &lt;mirod@xmltwig.com&gt;</p>
