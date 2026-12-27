---
title: "Dpkg::Changelog(3)"
name: "dpkg-changelog"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dpkg-changelog/"
description: "Dpkg::Changelog – base class to implement a changelog parser"
---

<p>Dpkg::Changelog – base class to implement a changelog parser</p> <h2>DESCRIPTION</h2>
<p>Dpkg::Changelog is a class representing a changelog file as an array of changelog entries (Dpkg::Changelog::Entry). By deriving this class and implementing its <b>parse()</b> method, you add the ability to fill this object with changelog entries.</p> <h2>METHODS</h2>
<dl> 
<dt>$c = Dpkg::Changelog-&gt;new(%opts)</dt> 
<dd>Creates a new changelog object. <p>Accepts the same options as $c-&gt;<b>set_options()</b>.</p> </dd> 
<dt>$c-&gt;set_options(%opts)</dt> 
<dd>Change the value of some options. <p>Options:</p> </dd>
</dl> <dl> 
<dt><b>verbose</b></dt> 
<dd>Defines whether parse errors are displayed as warnings by default. <p>Defaults to 1.</p> </dd> 
<dt><b>reportfile</b></dt> 
<dd>A string to use instead of the name of the file parsed, in particular in error messages.</dd> 
<dt><b>range</b></dt> 
<dd>Defines the range of entries that we want to parse, the parser will stop as soon as it has parsed enough data to satisfy $c-&gt;get_range($opts{range}).</dd>
</dl> 
<dl> 
<dt>$count = $c-&gt;parse($fh, $description)</dt> 
<dd>Read the filehandle and parse a changelog in it. The data in the object is reset before parsing new data. <p>Returns the number of changelog entries that have been parsed with success.</p> <p>This method needs to be implemented by one of the specialized changelog format subclasses.</p> </dd> 
<dt>$count = $c-&gt;load($filename)</dt> 
<dd>Parse $filename contents for a changelog. <p>Returns the number of changelog entries that have been parsed with success.</p> </dd> 
<dt>$c-&gt;<b>reset_parse_errors()</b></dt> 
<dd>Can be used to delete all information about errors occurred during previous <b>parse()</b> runs.</dd> 
<dt>$c-&gt;parse_error($file, $line_nr, $error, [$line])</dt> 
<dd>Record a new parse error in $file at line $line_nr. The error message is specified with $error and a copy of the line can be recorded in $line.</dd> 
<dt>$c-&gt;<b>get_parse_errors()</b></dt> 
<dd>Returns all error messages from the last <b>parse()</b> run. If called in scalar context returns a human readable string representation. If called in list context returns an array of arrays. Each of these arrays contains</dd>
</dl> <dl> 
<dt>1.</dt> 
<dd>a string describing the origin of the data (a filename usually). If the reportfile configuration option was given, its value will be used instead.</dd> 
<dt>2.</dt> 
<dd>the line number where the error occurred</dd> 
<dt>3.</dt> 
<dd>an error description</dd> 
<dt>4.</dt> 
<dd>the original line</dd>
</dl> 
<dl> 
<dt>$c-&gt;set_unparsed_tail($tail)</dt> 
<dd>Add a string representing unparsed lines after the changelog entries. Use undef as $tail to remove the unparsed lines currently set.</dd> 
<dt>$c-&gt;<b>get_unparsed_tail()</b></dt> 
<dd>Return a string representing the unparsed lines after the changelog entries. Returns undef if there's no such thing.</dd> 
<dt>@{$c}</dt> 
<dd>Returns all the Dpkg::Changelog::Entry objects contained in this changelog in the order in which they have been parsed.</dd> 
<dt>$c-&gt;get_range($range)</dt> 
<dd>Returns an array (if called in list context) or a reference to an array of Dpkg::Changelog::Entry objects which each represent one entry of the changelog. $range is a hash reference describing the range of entries to return. See section &quot;RANGE SELECTION&quot;.</dd> 
<dt>$c-&gt;<b>abort_early()</b></dt> 
<dd>Returns true if enough data have been parsed to be able to return all entries selected by the range set at creation (or with set_options).</dd> 
<dt>$str = $c-&gt;<b>output()</b></dt> 
 
<dt>&quot;$c&quot;</dt> 
<dd>Returns a string representation of the changelog (it's a concatenation of the string representation of the individual changelog entries).</dd> 
<dt>$c-&gt;output($fh)</dt> 
<dd>Output the changelog to the given filehandle.</dd> 
<dt>$c-&gt;save($filename)</dt> 
<dd>Save the changelog in the given file.</dd> 
<dt>$control = $c-&gt;format_range($format, $range)</dt> 
<dd>Formats the changelog into Dpkg::Control::Changelog objects representing the entries selected by the optional range specifier (see &quot;RANGE SELECTION&quot; for details). In scalar context returns a Dpkg::Index object containing the selected entries, in list context returns an array of Dpkg::Control::Changelog objects. <p>With format <b>dpkg</b> the returned Dpkg::Control::Changelog object is coalesced from the entries in the changelog that are part of the range requested, with the fields described below, but considering that &quot;selected entry&quot; means the first entry of the selected range.</p> <p>With format <b>rfc822</b> each returned Dpkg::Control::Changelog objects represents one entry in the changelog that is part of the range requested, with the fields described below, but considering that &quot;selected entry&quot; means for each entry.</p> <p>The different formats return undef if no entries are matched. The following fields are contained in the object(s) returned:</p> </dd>
</dl> <dl> 
<dt>Source</dt> 
<dd>package name (selected entry)</dd> 
<dt>Version</dt> 
<dd>packages' version (selected entry)</dd> 
<dt>Distribution</dt> 
<dd>target distribution (selected entry)</dd> 
<dt>Urgency</dt> 
<dd>urgency (highest of all entries in range)</dd> 
<dt>Maintainer</dt> 
<dd>person that created the (selected) entry</dd> 
<dt>Date</dt> 
<dd>date of the (selected) entry</dd> 
<dt>Timestamp</dt> 
<dd>date of the (selected) entry as a timestamp in seconds since the epoch</dd> 
<dt>Closes</dt> 
<dd>bugs closed by the (selected) entry/entries, sorted by bug number</dd> 
<dt>Changes</dt> 
<dd>content of the (selected) entry/entries</dd>
</dl>  <h2>RANGE SELECTION</h2>
<p>A range selection is described by a hash reference where the allowed keys and values are described below.</p>
<p>The following options take a version number as value.</p>
<dl> 
<dt>since</dt> 
<dd>Causes changelog information from all versions strictly later than <b>version</b> to be used.</dd> 
<dt>until</dt> 
<dd>Causes changelog information from all versions strictly earlier than <b>version</b> to be used.</dd> 
<dt>from</dt> 
<dd>Similar to &quot;since&quot; but also includes the information for the specified <b>version</b> itself.</dd> 
<dt>to</dt> 
<dd>Similar to &quot;until&quot; but also includes the information for the specified <b>version</b> itself.</dd>
</dl>
<p>The following options don't take version numbers as values:</p>
<dl> 
<dt>all</dt> 
<dd>If set to a true value, all entries of the changelog are returned, this overrides all other options.</dd> 
<dt>count</dt> 
<dd>Expects a signed integer as value. Returns &quot;value&quot; entries from the top of the changelog if set to a positive integer, and abs(value) entries from the tail if set to a negative integer.</dd> 
<dt>offset</dt> 
<dd>Expects a signed integer as value. Changes the starting point for &quot;count&quot;, either counted from the top (positive integer) or from the tail (negative integer). &quot;offset&quot; has no effect if &quot;count&quot; wasn't given as well.</dd>
</dl>
<p>Some examples for the above options. Imagine an example changelog with entries for the versions 1.2, 1.3, 2.0, 2.1, 2.2, 3.0 and 3.1.</p>

<pre>  Range                        Included entries
  -----                        ----------------
  since =&gt; '2.0'               3.1, 3.0, 2.2
  until =&gt; '2.0'               1.3, 1.2
  from  =&gt; '2.0'               3.1, 3.0, 2.2, 2.1, 2.0
  to    =&gt; '2.0'               2.0, 1.3, 1.2
  count =&gt;  2                  3.1, 3.0
  count =&gt; -2                  1.3, 1.2
  count =&gt;  3, offset =&gt; 2     2.2, 2.1, 2.0
  count =&gt;  2, offset =&gt; -3    2.0, 1.3
  count =&gt; -2, offset =&gt; 3     3.0, 2.2
  count =&gt; -2, offset =&gt; -3    2.2, 2.1
</pre>
<p>Any combination of one option of &quot;since&quot; and &quot;from&quot; and one of &quot;until&quot; and &quot;to&quot; returns the intersection of the two results with only one of the options specified.</p> <h2>CHANGES</h2> <h3>Version 2.00 (dpkg 1.20.0)</h3>
<p>Remove methods: $c-&gt;<b>dpkg()</b>, $c-&gt;<b>rfc822()</b>.</p> <h3>Version 1.01 (dpkg 1.18.8)</h3>
<p>New method: $c-&gt;<b>format_range()</b>.</p>
<p>Deprecated methods: $c-&gt;<b>dpkg()</b>, $c-&gt;<b>rfc822()</b>.</p>
<p>New field Timestamp in output formats.</p> <h3>Version 1.00 (dpkg 1.15.6)</h3>
<p>Mark the module as public.</p>
