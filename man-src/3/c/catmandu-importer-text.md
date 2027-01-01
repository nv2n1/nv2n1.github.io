---
title: "Catmandu::Importer::Text(3)"
name: "catmandu-importer-text"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-importer-text/"
description: "Catmandu::Importer::Text – Package that imports textual data"
---

<p>Catmandu::Importer::Text – Package that imports textual data</p> <h2>SYNOPSIS</h2>
<pre><code>    # From the command line
    # separate fields by whitespace sequences just like awk
    catmandu convert Text --split '\s+'
    # import all lines starting with '#', omitting this character
    catmandu convert Text --pattern '^#(.*)'
    # In a Perl script
    use Catmandu;
    my $importer = Catmandu-&gt;importer('Text' , file =&gt; "/foo/bar.txt" );
    # print all lines with line number
    $importer-&gt;each(sub {
        my $item = $_[0];
        printf "%d: %s" , $item-&gt;{_id} , $item-&gt;{text};
    });</code></pre><h2>DESCRIPTION</h2>
<p>This package reads textual input line by line. Each line is imported as item with line number in field &quot;_id&quot; and text content in field &quot;text&quot;. Line separators are not included. Lines can further be split by character or pattern and a regular expression can be specified to only import selected lines and to translate pattern groups to fields.</p> <h2>CONFIGURATION</h2>
<dl> 
<dt>file</dt> 
<dd>Read input from a local file given by its path. Alternatively a scalar reference can be passed to read from a string.</dd> 
<dt>fh</dt> 
<dd>Read input from an IO::Handle. If not specified, Catmandu::Util::io is used to create the input stream from the &quot;file&quot; argument or by using STDIN.</dd> 
<dt>encoding</dt> 
<dd>Binmode of the input stream &quot;fh&quot;. Set to &quot;:utf8&quot; by default.</dd> 
<dt>fix</dt> 
<dd>An ARRAY of one or more fixes or file scripts to be applied to imported items.</dd> 
<dt>split</dt> 
<dd>Single Character or regular expression (as string with a least two characters), to split each line. Resulting parts are imported in field &quot;text&quot; as array.</dd> 
<dt>pattern</dt> 
<dd>Regular expression, given as string, to only import matching lines. Whitespaces in patterns are ignored or must be escaped if patterns consists of multiple lines. If the pattern contains capturing groups, captured values are imported in field &quot;match&quot; instead of &quot;text&quot;. <p>For instance dates in &quot;YYYY-MM-DD&quot; format can be imported as named fields with</p>  <pre>   (?&lt;year&gt;\d\d\d\d)-(?&lt;month&gt;\d\d)-(?&lt;day&gt;\d\d)
    </pre> <p>or as array with</p>  <pre>   (\d\d\d\d)-  # year
   (\d\d)-      # month
   (\d\d)       # day
    </pre> </dd>
</dl> <h2>METHODS</h2>
<p>Every Catmandu::Importer is a Catmandu::Iterable with all its methods inherited.</p> <h2>SEE ALSO</h2>
<p>Catmandu::Exporter::Text</p>
<p>Catmandu::Fix::parse_text</p>
<p>Unix tools awk &lt;https://en.wikipedia.org/wiki/AWK&gt; and sed &lt;https://en.wikipedia.org/wiki/Sed&gt;</p>
