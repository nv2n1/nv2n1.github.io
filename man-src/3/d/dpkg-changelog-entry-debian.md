---
title: "Dpkg::Changelog::Entry::Debian(3)"
name: "dpkg-changelog-entry-debian"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dpkg-changelog-entry-debian/"
description: "Dpkg::Changelog::Entry::Debian – represents a Debian changelog entry"
---

<p>Dpkg::Changelog::Entry::Debian – represents a Debian changelog entry</p> <h2>DESCRIPTION</h2>
<p>This class represents a Debian changelog entry. It implements the generic interface Dpkg::Changelog::Entry. Only functions specific to this implementation are described below, the rest are inherited.</p> <h2>METHODS</h2>
<dl> 
<dt>@items = $entry-&gt;<b>get_change_items()</b></dt> 
<dd>Return a list of change items. Each item contains at least one line. A change line starting with an asterisk denotes the start of a new item. Any change line like &quot;&quot;[ Raphaël Hertzog ]&quot;&quot; is treated like an item of its own even if it starts a set of items attributed to this person (the following line necessarily starts a new item).</dd> 
<dt>@errors = $entry-&gt;<b>parse_header()</b></dt> 
 
<dt>@errors = $entry-&gt;<b>parse_trailer()</b></dt> 
<dd>Return a list of errors. Each item in the list is an error message describing the problem. If the empty list is returned, no errors have been found.</dd> 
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
</dl> <h2>UTILITY FUNCTIONS</h2>
<dl> 
<dt>$bool = match_header($line)</dt> 
<dd>Checks if the line matches a valid changelog header line.</dd> 
<dt>$bool = match_trailer($line)</dt> 
<dd>Checks if the line matches a valid changelog trailing line.</dd> 
<dt>@closed_bugs = find_closes($changes)</dt> 
<dd>Takes one string as argument and finds &quot;Closes: #123456, #654321&quot; statements as supported by the Debian Archive software in it. Returns all closed bug numbers in an array.</dd>
</dl> <h2>CHANGES</h2> <h3>Version 2.00 (dpkg 1.20.0)</h3>
<p>Remove methods: $entry-&gt;<b>check_header()</b>, $entry-&gt;<b>check_trailer()</b>.</p>
<p>Hide variables: $regex_header, $regex_trailer.</p> <h3>Version 1.03 (dpkg 1.18.8)</h3>
<p>New methods: $entry-&gt;<b>get_timepiece()</b>.</p> <h3>Version 1.02 (dpkg 1.18.5)</h3>
<p>New methods: $entry-&gt;<b>parse_header()</b>, $entry-&gt;<b>parse_trailer()</b>.</p>
<p>Deprecated methods: $entry-&gt;<b>check_header()</b>, $entry-&gt;<b>check_trailer()</b>.</p> <h3>Version 1.01 (dpkg 1.17.2)</h3>
<p>New functions: <b>match_header()</b>, <b>match_trailer()</b></p>
<p>Deprecated variables: $regex_header, $regex_trailer</p> <h3>Version 1.00 (dpkg 1.15.6)</h3>
<p>Mark the module as public.</p>
