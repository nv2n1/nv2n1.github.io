---
title: "Net::Z3950::GRS1(3)"
name: "net-z3950-grs1"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-z3950-grs1/"
description: "Net::Z3950::Record::GRS1 – Perl package used to encode GRS-1 records."
---

<p>Net::Z3950::Record::GRS1 – Perl package used to encode GRS-1 records.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Net::Z3950::GRS1;
  my $a_grs1_record = new Net::Z3950::Record::GRS1;
  my $another_grs1_record = new Net::Z3950::Record::GRS1;
  $a_grs1_record-&gt;AddElement($type, $value, $content);
  $a_grs1_record-&gt;Render();</code></pre><h2>DESCRIPTION</h2>
<p>This Perl module helps you to create and manipulate GRS-1 records (generic record syntax). So far, you have only access to three methods:</p> <h3>new</h3>
<p>Creates a new GRS-1 object,</p>

<pre>  my $grs1 = new Net::Z3950::GRS1;
</pre> <h3>AddElement</h3>
<p>Lets you add entries to a GRS-1 object. The method should be called this way,</p>

<pre>  $grs1-&gt;AddElement($type, $value, $which, $content);
</pre>
<p>where $type should be an integer, and $value is free text. The $which argument should contain one of the constants listed in Appendix A. Finally, $content contains the &quot;thing&quot; that should be stored in this entry. The structure of $content should match the chosen element data type. For</p>

<pre>  $which == Net::Z3950::GRS1::ElementData::String;
</pre>
<p>$content should be some kind of scalar. If on the other hand,</p>

<pre>  $which == Net::Z3950::GRS1::ElementData::Subtree;
</pre>
<p>$content should be a GRS1 object.</p> <h3>Render</h3>
<p>This method digs through the GRS-1 data structure and renders the record. You call it this way,</p>

<pre>  $grs1-&gt;Render();
</pre>
<p>If you want to access the rendered record through a variable, you can do it like this,</p>

<pre>  my $record_as_string;
  $grs1-&gt;Render(POOL =&gt; \$record_as_string);
</pre>
<p>If you want it stored in a file, Render should be called this way,</p>

<pre>  $grs1-&gt;Render(FILE =&gt; 'record.grs1');
</pre>
<p>When no file name is specified, you can choose to stream the rendered record, for instance,</p>

<pre>  $grs1-&gt;Render(HANDLE =&gt; *STDOUT);             ## or
  $grs1-&gt;Render(HANDLE =&gt; *STDERR);             ## or
  $grs1-&gt;Render(HANDLE =&gt; *MY_HANDLE);
</pre> <h3>Hash2grs</h3>
<p>This method converts a hash into a GRS-1 object. Scalar entries within the hash are converted into GRS-1 string elements. A hash entry can itself be a reference to another hash. In this case, the new referenced hash will be converted into a GRS-1 subtree. The method is called this way,</p>

<pre>  $grs1-&gt;Hash2grs($href, $mapping);
</pre>
<p>where $href is the hash to be converted and $mapping is referenced hash specifying the mapping between keys in $href and (type, value) pairs in the $grs1 object. The $mapping hash could for instance look like this,</p>

<pre>  my $mapping = {
                        title   =&gt;      [2, 1],
                        author  =&gt;      [1, 1],
                        issn    =&gt;      [3, 1]
                };
</pre>
<p>If the $grs1 object contains data prior to the invocation of Hash2grs, the new data represented by the hash is simply added.</p> <h2>APPENDIX A</h2>
<p>These element data types are specified in the Z39.50 protocol:</p>

<pre>  Net::Z3950::GRS1::ElementData::Octets
  Net::Z3950::GRS1::ElementData::Numeric
  Net::Z3950::GRS1::ElementData::Date
  Net::Z3950::GRS1::ElementData::Ext
  Net::Z3950::GRS1::ElementData::String                 &lt;---
  Net::Z3950::GRS1::ElementData::TrueOrFalse
  Net::Z3950::GRS1::ElementData::OID
  Net::Z3950::GRS1::ElementData::IntUnit
  Net::Z3950::GRS1::ElementData::ElementNotThere
  Net::Z3950::GRS1::ElementData::ElementEmpty
  Net::Z3950::GRS1::ElementData::NoDataRequested
  Net::Z3950::GRS1::ElementData::Diagnostic
  Net::Z3950::GRS1::ElementData::Subtree                &lt;---
</pre>
<p>Only the '&lt;---' marked types are so far supported in this package.</p> <h2>AUTHOR</h2>
<p>Anders Sønderberg Mortensen &lt;sondberg@indexdata.dk&gt; Index Data ApS, Copenhagen, Denmark. 2001/03/09</p> <h2>SEE ALSO</h2>
<p>Specification of the GRS-1 standard, for instance in the Z39.50 protocol specification.</p>
