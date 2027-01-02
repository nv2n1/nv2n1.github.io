---
title: "Gedcom::Record(3)"
name: "gedcom-record"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gedcom-record/"
description: "Gedcom::Record – a module to manipulate Gedcom records"
---

<p>Gedcom::Record – a module to manipulate Gedcom records</p>
<p>Version 1.22 - 15th November 2019</p> <h2>SYNOPSIS</h2>
<pre><code>  use Gedcom::Record;
  my $record  = tag_record("CHIL", 2);
  my @records = tag_record("CHIL");
  my @recs = $record-&gt;record("birth");
  my @recs = $record-&gt;record("birth", "date");
  my $rec  = $record-&gt;record("birth date");
  my $rec  = $record-&gt;record(["birth", 2], "date");
  my @recs = $record-&gt;get_record("birth");
  my $val  = $record-&gt;get_value;
  my @vals = $record-&gt;get_value("date");
  my @vals = $record-&gt;get_value("birth", "date");
  my $val  = $record-&gt;get_value("birth date");
  my $val  = $record-&gt;get_value(["birth", 2], "date");
  my $rec  = $record-&gt;add("birth date", "1 Jan 2000");
  my $rec  = $record-&gt;set("birth date", "2 Jan 2000");
  $self-&gt;parse($record, $grammar);
  $record-&gt;collect_xrefs($callback);
  my $xref = $record-&gt;resolve_xref($record-&gt;{value});
  my @famc = $record-&gt;resolve $record-&gt;get_value("FAMC");
  $record-&gt;resolve_xrefs($callback);
  $record-&gt;unresolve_xrefs($callback);
  return 0 unless $record-&gt;validate_semantics;
  $record-&gt;normalise_dates($format);
  $record-&gt;renumber($args);
  print $record-&gt;summary, "\n";
  $record-&gt;delete_record($sub_record);</code></pre><h2>DESCRIPTION</h2>
<p>A selection of subroutines to handle records in a GEDCOM file.</p>
<p>Derived from Gedcom::Item.</p> <h2>HASH MEMBERS</h2>
<p>Some of the more important hash members are:</p> <h3>$record-&gt;{new_xref}</h3>
<p>Used by <b>renumber()</b>.</p> <h3>$record-&gt;{recursed}</h3>
<p>Used by <b>renumber()</b>.</p> <h2>METHODS</h2> <h3>tag_record</h3>
<pre>  my $record  = tag_record(&quot;CHIL&quot;, 2);
  my @records = tag_record(&quot;CHIL&quot;);
</pre>
<p>Get specific sub-records from the record. This function is identical to <b>Gedcom::Item::get_item()</b>.</p>
<p>The arguments are the name of the tag, and optionally the count, starting from one.</p>
<p>In scalar context, returns the sub-record, or undef if it doesn't exist. In array context, returns all sub-records matching the specified tag.</p> <h3>record</h3>
<pre>  my @recs = $record-&gt;record(&quot;birth&quot;);
  my @recs = $record-&gt;record(&quot;birth&quot;, &quot;date&quot;);
  my $rec  = $record-&gt;record(&quot;birth date&quot;);
  my $rec  = $record-&gt;record([&quot;birth&quot;, 2], &quot;date&quot;);
  my @recs = $record-&gt;get_record(&quot;birth&quot;);
</pre>
<p>Retrieve a record.</p>
<p>The <b>get_record()</b> function is identical to the <b>record()</b> function.</p>
<p>In scalar context, <b>record()</b> returns the specified record, or undef if there is none. In list context, <b>record()</b> returns all the specified records.</p>
<p>Records may be specified by a list of strings. Each string is either a GEDCOM tag or a description. Starting from the first string in the list, specified records are retrieved. Then from those records, records specified by the next string in the list are retrieved. This continues until all strings from the list have been used.</p>
<p>In list context, all specified records are retrieved. In scalar context, only the first record is retrieved. If a record other than the first is wanted, then instead of passing a string, a reference to an array containing the string and a count may be passed.</p>
<p>Instead of specifying a list of strings, it is possible to specify a single space separated string. This can make the interface nicer.</p> <h3>get_value</h3>
<pre>  my $val  = $record-&gt;get_value;
  my @vals = $record-&gt;get_value(&quot;date&quot;);
  my @vals = $record-&gt;get_value(&quot;birth&quot;, &quot;date&quot;);
  my $val  = $record-&gt;get_value(&quot;birth date&quot;);
  my $val  = $record-&gt;get_value([&quot;birth&quot;, 2], &quot;date&quot;);
</pre>
<p>Retrieve a record's value.</p>
<p>If arguments are specified, <b>record()</b> is first called with those arguments, and the values of those records are returned.</p> <h3>add</h3>
<pre>  my $rec  = $record-&gt;add(&quot;birth date&quot;, &quot;1 Jan 2000&quot;);
</pre>
<p>Add a new record.</p>
<p>Add a new record ($rec) as a sub-item of $record. Set its value to the last argument given. The first arguments may be specified as for <b>record()</b>. A new record will always be created for the last argument, and for any arguments for which the count is explicitly set to zero.</p>
<p>If the new record does not take a value then do not supply one. This does mean that you cannot use the function with many arguments if the last one is a scalar, but not a value. In this case either specify the last argument as [&quot;arg&quot;, 0], or add undef as the last argument.</p> <h3>set</h3>
<pre>  my $rec  = $record-&gt;set(&quot;birth date&quot;, &quot;2 Jan 2000&quot;);
</pre>
<p>Set the value of a record.</p>
<p>This is the same as <b>add()</b>, with the exception that a new record is not created for the last argument.</p> <h3>parse</h3>
<pre>  $self-&gt;parse($record, $grammar);
</pre>
<p>Parse a Gedcom record.</p>
<p>Match a Gedcom::Record against a Gedcom::Grammar. Warn of any mismatches, and associate the Gedcom::Grammar with the Gedcom::Record as $record-&gt;{grammar}. Do this recursively.</p> <h3>collect_xrefs</h3>
<pre>  $record-&gt;collect_xrefs($callback);
</pre>
<p>Recursively collect all the xrefs. Called by Gedcom::collect_xrefs. $callback is not used yet.</p> <h3>resolve_xref</h3>
<pre>  my $xref = $record-&gt;resolve_xref($value);
</pre>
<p>See <b>Gedcom::resolve_xrefs()</b></p> <h3>resolve</h3>
<pre>  my @famc = $record-&gt;resolve $record-&gt;tag_value(&quot;FAMC&quot;);
</pre>
<p>For each argument, either return it or, if it an xref, return the referenced record.</p> <h3>resolve_xrefs</h3>
<pre>  $record-&gt;resolve_xrefs($callback);
</pre>
<p>See <b>Gedcom::resolve_xrefs()</b></p> <h3>unresolve_xrefs</h3>
<pre>  $record-&gt;unresolve_xrefs($callback);
</pre>
<p>See <b>Gedcom::unresolve_xrefs()</b></p> <h3>validate_semantics</h3>
<pre>  return 0 unless $record-&gt;validate_semantics;
</pre>
<p>Validate the semantics of the Gedcom::Record. This performs a number of consistency checks, but could do even more.</p>
<p>Returns true iff the Record is valid.</p> <h3>normalise_dates</h3>
<pre>  $record-&gt;normalise_dates($format);
</pre>
<p>Change the format of all dates in the record.</p>
<p>See the documentation for Gedcom::normalise_dates</p> <h3>renumber</h3>
<pre>  $record-&gt;renumber($args);
</pre>
<p>Renumber the record.</p>
<p>See <b>Gedcom::renumber()</b>.</p> <h3>child_value</h3>
<p>NOTE - This function is deprecated - use tag_value instead.</p>

<pre>  my $child = $record-&gt;child_value(&quot;NAME&quot;);
</pre> <h3>child_values</h3>
<p>NOTE - This function is deprecated - use tag_value instead.</p>

<pre>  my @children = $record-&gt;child_values(&quot;CHIL&quot;);
</pre> <h3>summary</h3>
<pre>  print $record-&gt;summary, &quot;\n&quot;;
</pre>
<p>Return a line of text summarising the record.</p> <h3>delete_record</h3>
<pre>  $record-&gt;delete_record($sub_record);
</pre>
<p>Delete the specified sub-record from the record.</p> <h3>Access functions</h3>
<p>All the GEDCOM tag names can be used as function names. Depending on the context in which they are called, the functions return either an array of the specified sub-items, or the first specified sub-item.</p>
<p>The descriptions of the tags, with spaces replaced by underscores, can also be used as function names. The function names can be of either, or mixed case. Unless you use the tag name, in either case, or the description in lower case, the function will not be pre-declared and you will need to qualify it or &quot;use subs&quot;.</p>
