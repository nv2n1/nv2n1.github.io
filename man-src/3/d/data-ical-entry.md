---
title: "Data::ICal::Entry(3)"
name: "data-ical-entry"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-ical-entry/"
description: "Data::ICal::Entry – Represents an entry in an iCalendar file"
---

<p>Data::ICal::Entry – Represents an entry in an iCalendar file</p> <h2>SYNOPSIS</h2>
<pre><code>    my $vtodo = Data::ICal::Entry::Todo-&gt;new();
    $vtodo-&gt;add_property(
    # ... see Data::ICal::Entry::Todo documentation
    );
    $vtodo-&gt;add_properties( ... );
    $calendar-&gt;add_entry($vtodo);
    $event-&gt;add_entry($alarm);
    $event-&gt;add_entries($alarm1, ...);
    # or all in one go
    my $vtodo = Data::ICal::Entry::Todo-&gt;new( \%props, \@entries );</code></pre><h2>DESCRIPTION</h2>
<p>A Data::ICal::Entry object represents a single entry in an iCalendar file. (Note that the iCalendar RFC refers to entries as &quot;components&quot;.) iCalendar defines several types of entries, such as events and to-do lists; each of these corresponds to a subclass of Data::ICal::Entry (though only to-do lists and events are currently implemented). Data::ICal::Entry should be treated as an abstract base class -- all objects created should be of its subclasses. The entire calendar itself (the Data::ICal object) is also represented as a Data::ICal::Entry object.</p>
<p>Each entry has an entry type (such as &quot;VCALENDAR&quot; or &quot;VEVENT&quot;), a series of &quot;properties&quot;, and possibly some sub-entries. (Only the root Data::ICal object can have sub-entries, except for alarm entries contained in events and to-dos (not yet implemented).)</p> <h2>METHODS</h2> <h3>new</h3>
<p>Creates a new entry object with no properties or sub-entries.</p> <h3>as_string [ crlf =&gt; &quot;CRLF&quot; ]</h3>
<p>Returns the entry as an appropriately formatted string (with trailing newline).</p>
<p>Properties are returned in alphabetical order, with multiple properties of the same name returned in the order added. (Property order is unimportant in iCalendar, and this makes testing easier.)</p>
<p>If any mandatory property is missing, issues a warning.</p>
<p>The string to use as a newline can optionally be specified by giving the a &quot;crlf&quot; argument, which defaults to &quot;\x0d\x0a&quot;, per RFC 2445 spec; this option is primarily for backwards compatibility with versions of this module before 0.16.</p> <h3>add_entry $entry</h3>
<p>Adds an entry to this entry. (According to the standard, this should only be called on either a to-do or event entry with an alarm entry, or on a calendar entry (Data::ICal) with a to-do, event, journal, timezone, or free/busy entry.)</p>
<p>Returns true if the entry was successfully added, and false otherwise (perhaps because you tried to add an entry of an invalid type, but this check hasn't been implemented yet).</p> <h3>add_entries $entry1, [$entry2, ...]</h3>
<p>Convenience function to call &quot;add_entry&quot; several times with a list of entries.</p> <h3>entries</h3>
<p>Returns a reference to the array of subentries of this entry.</p> <h3>properties</h3>
<p>Returns a reference to the hash of properties of this entry. The keys are property names and the values are array references containing Data::ICal::Property objects.</p> <h3>property</h3>
<p>Given a property name returns a reference to the array of Data::ICal::Property objects.</p> <h3>add_property $propname =&gt; $propval</h3>
<p>Creates a new Data::ICal::Property object with name $propname and value $propval and adds it to the event.</p>
<p>If the property is not known to exist for that object type and does not begin with &quot;X-&quot;, issues a warning.</p>
<p>If the property is known to be unique, replaces the original property.</p>
<p>To specify parameters for the property, let $propval be a two-element array reference where the first element is the property value and the second element is a hash reference. The keys of the hash are parameter names; the values should be either strings or array references of strings, depending on whether the parameter should have one or multiple (to be comma-separated) values.</p>
<p>Examples of setting parameters:</p>

<pre> # Add a property with a parameter of VALUE set to 'DATE'
 $event-&gt;add_property( rdate =&gt; [ $date, { VALUE =&gt; 'DATE' } ] );
</pre> <h3>add_properties $propname1 =&gt; $propval1, [$propname2 =&gt; $propname2, ...]</h3>
<p>Convenience function to call &quot;add_property&quot; several times with a list of properties.</p>
<p>This method is guaranteed to call add &quot;add_property&quot; on them in the order given, so that unique properties given later in the call will take precedence over those given earlier. (This is unrelated to the order of properties when the entry is rendered as a string, though.)</p>
<p>Parameters for the properties are specified in the same way as in &quot;add_property&quot;.</p> <h3>mandatory_unique_properties</h3>
<p>Subclasses should override this method (which returns an empty list by default) to provide a list of lower case strings identifying the properties which must appear exactly once in the subclass's entry type.</p> <h3>mandatory_repeatable_properties</h3>
<p>Subclasses should override this method (which returns an empty list by default) to provide a list of lower case strings identifying the properties which must appear at least once in the subclass's entry type.</p> <h3>optional_unique_properties</h3>
<p>Subclasses should override this method (which returns an empty list by default) to provide a list of lower case strings identifying the properties which must appear at most once in the subclass's entry type.</p> <h3>optional_repeatable_properties</h3>
<p>Subclasses should override this method (which returns an empty list by default) to provide a list of lower case strings identifying the properties which may appear zero, one, or more times in the subclass's entry type.</p> <h3>is_property $name</h3>
<p>Returns a boolean value indicating whether or not the property $name is known to the class (that is, if it's listed in &quot;(mandatory/optional)_(unique/repeatable)_properties&quot;).</p> <h3>is_mandatory $name</h3>
<p>Returns a boolean value indicating whether or not the property $name is known to the class as mandatory (that is, if it's listed in &quot;mandatory_(unique/repeatable)_properties&quot;).</p> <h3>is_optional $name</h3>
<p>Returns a boolean value indicating whether or not the property $name is known to the class as optional (that is, if it's listed in &quot;optional_(unique/repeatable)_properties&quot;).</p> <h3>is_unique $name</h3>
<p>Returns a boolean value indicating whether or not the property $name is known to the class as unique (that is, if it's listed in &quot;(mandatory/optional)_unique_properties&quot;).</p> <h3>is_repeatable $name</h3>
<p>Returns a boolean value indicating whether or not the property $name is known to the class as repeatable (that is, if it's listed in &quot;(mandatory/optional)_repeatable_properties&quot;).</p> <h3>ical_entry_type</h3>
<p>Subclasses should override this method to provide the identifying type name of the entry (such as &quot;VCALENDAR&quot; or &quot;VTODO&quot;).</p> <h3>vcal10 [$bool]</h3>
<p>Gets or sets a boolean saying whether this entry should be interpreted as vCalendar 1.0 (as opposed to iCalendar 2.0). Generally, you can just set this on your main Data::ICal object when you construct it; &quot;add_entry&quot; automatically makes sure that sub-entries end up with the same value as their parents.</p> <h3>rfc_strict [$bool]</h3>
<p>Gets or sets a boolean saying whether this entry will complain about missing UIDs as per RFC2446. Defaults to false, for backwards compatibility. Generally, you can just set this on your main Data::ICal object when you construct it; &quot;add_entry&quot; automatically makes sure that sub-entries end up with the same value as their parents.</p> <h3>auto_uid [$bool]</h3>
<p>Gets or sets a boolean saying whether this entry should automatically generate its own persistently unique UIDs. Defaults to false. Generally, you can just set this on your main Data::ICal object when you construct it; &quot;add_entry&quot; automatically makes sure that sub-entries end up with the same value as their parents.</p> <h3>header</h3>
<p>Returns the header line for the entry (including trailing newline).</p> <h3>footer</h3>
<p>Returns the footer line for the entry (including trailing newline).</p> <h3>parse_object</h3>
<p>Translate a Text::vFile::asData sub object into the appropriate Data::iCal::Event subtype.</p> <h2>AUTHOR</h2>
<p>Best Practical Solutions, LLC &lt;modules@bestpractical.com&gt;</p> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright (c) 2005 - 2020, Best Practical Solutions, LLC. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p>
