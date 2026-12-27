---
title: "Dpkg::Changelog::Entry(3)"
name: "dpkg-changelog-entry"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dpkg-changelog-entry/"
description: "Dpkg::Changelog::Entry – represents a changelog entry"
---

<p>Dpkg::Changelog::Entry – represents a changelog entry</p> <h2>DESCRIPTION</h2>
<p>This class represents a changelog entry. It is composed of a set of lines with specific purpose: a header line, changes lines, a trailer line. Blank lines can be between those kind of lines.</p> <h2>METHODS</h2>
<dl> 
<dt>$entry = Dpkg::Changelog::Entry-&gt;<b>new()</b></dt> 
<dd>Creates a new object. It doesn't represent a real changelog entry until one has been successfully parsed or built from scratch.</dd> 
<dt>$str = $entry-&gt;<b>output()</b></dt> 
 
<dt>&quot;$entry&quot;</dt> 
<dd>Get a string representation of the changelog entry.</dd> 
<dt>$entry-&gt;output($fh)</dt> 
<dd>Print the string representation of the changelog entry to a filehandle.</dd> 
<dt>$entry-&gt;get_part($part)</dt> 
<dd>Return either a string (for a single line) or an array ref (for multiple lines) corresponding to the requested part. $part can be &quot;header, &quot;changes&quot;, &quot;trailer&quot;, &quot;blank_after_header&quot;, &quot;blank_after_changes&quot;, &quot;blank_after_trailer&quot;.</dd> 
<dt>$entry-&gt;set_part($part, $value)</dt> 
<dd>Set the value of the corresponding part. $value can be a string or an array ref.</dd> 
<dt>$entry-&gt;extend_part($part, $value)</dt> 
<dd>Concatenate $value at the end of the part. If the part is already a multi-line value, $value is added as a new line otherwise it's concatenated at the end of the current line.</dd> 
<dt>$is_empty = $entry-&gt;<b>is_empty()</b></dt> 
<dd>Returns 1 if the changelog entry doesn't contain anything at all. Returns 0 as soon as it contains something in any of its non-blank parts.</dd> 
<dt>$entry-&gt;<b>normalize()</b></dt> 
<dd>Normalize the content. Strip whitespaces at end of lines, use a single empty line to separate each part.</dd> 
<dt>$src = $entry-&gt;<b>get_source()</b></dt> 
<dd>Return the name of the source package associated to the changelog entry.</dd> 
<dt>$ver = $entry-&gt;<b>get_version()</b></dt> 
<dd>Return the version associated to the changelog entry.</dd> 
<dt>@dists = $entry-&gt;<b>get_distributions()</b></dt> 
<dd>Return a list of target distributions for this version.</dd> 
<dt>$ctrl = $entry-&gt;<b>get_optional_fields()</b></dt> 
<dd>Return a set of optional fields exposed by the changelog entry. It always returns a Dpkg::Control object (possibly empty though).</dd> 
<dt>$urgency = $entry-&gt;<b>get_urgency()</b></dt> 
<dd>Return the urgency of the associated upload.</dd> 
<dt>$maint = $entry-&gt;<b>get_maintainer()</b></dt> 
<dd>Return the string identifying the person who signed this changelog entry.</dd> 
<dt>$time = $entry-&gt;<b>get_timestamp()</b></dt> 
<dd>Return the timestamp of the changelog entry.</dd> 
<dt>$time = $entry-&gt;<b>get_timepiece()</b></dt> 
<dd>Return the timestamp of the changelog entry as a Time::Piece object. <p>This function might return undef if there was no timestamp.</p> </dd> 
<dt>$str = $entry-&gt;<b>get_dpkg_changes()</b></dt> 
<dd>Returns a string that is suitable for usage in a &quot;Changes&quot; field in the output format of &quot;dpkg-parsechangelog&quot;.</dd>
</dl> <h2>CHANGES</h2> <h3>Version 1.01 (dpkg 1.18.8)</h3>
<p>New method: $entry-&gt;<b>get_timepiece()</b>.</p> <h3>Version 1.00 (dpkg 1.15.6)</h3>
<p>Mark the module as public.</p>
