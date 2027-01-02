---
title: "Data::ICal(3)"
name: "data-ical"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-ical/"
description: "Data::ICal – Generates iCalendar (RFC 2445) calendar files"
---

<p>Data::ICal – Generates iCalendar (RFC 2445) calendar files</p> <h2>SYNOPSIS</h2>
<pre><code>    use Data::ICal;
    my $calendar = Data::ICal-&gt;new();
    my $vtodo = Data::ICal::Entry::Todo-&gt;new();
    $vtodo-&gt;add_properties(
        # ... see Data::ICal::Entry::Todo documentation
    );
    # ... or
    $calendar = Data::ICal-&gt;new(filename =&gt; 'foo.ics'); # parse existing file
    $calendar = Data::ICal-&gt;new(data =&gt; 'BEGIN:VCALENDAR...'); # parse from scalar
    $calendar-&gt;add_entry($vtodo);
    print $calendar-&gt;as_string;</code></pre><h2>DESCRIPTION</h2>
<p>A Data::ICal object represents a &quot;VCALENDAR&quot; object as defined in the iCalendar protocol (RFC 2445, MIME type &quot;text/calendar&quot;), as implemented in many popular calendaring programs such as Apple's iCal.</p>
<p>Each Data::ICal object is a collection of &quot;entries&quot;, which are objects of a subclass of Data::ICal::Entry. The types of entries defined by iCalendar (which refers to them as &quot;components&quot;) include events, to-do items, journal entries, free/busy time indicators, and time zone descriptors; in addition, events and to-do items can contain alarm entries. (Currently, Data::ICal only implements to-do items and events.)</p>
<p>Data::ICal is a subclass of Data::ICal::Entry; see its manpage for more methods applicable to Data::ICal.</p> <h2>METHODS</h2> <h3>new [ data =&gt; $data, ] [ filename =&gt; $file ], [ calname =&gt; $string ], [ vcal10 =&gt; $bool ], [ rfc_strict =&gt; $bool ], [ auto_uid =&gt; $bool ]</h3>
<p>Creates a new Data::ICal object.</p>
<p>If it is given a filename or data argument is passed, then this parses the content of the file or string into the object. If the &quot;vcal10&quot; flag is passed, parses it according to vCalendar 1.0, not iCalendar 2.0; this in particular impacts the parsing of continuation lines in quoted-printable sections.</p>
<p>If a calname is passed, sets x-wr-calname to the given string. Although not specified in RFC2445, most calendar software respects x-wr-calname as the displayed name of the calendar.</p>
<p>If the &quot;rfc_strict&quot; flag is set to true, will require Data::ICal to include UIDs, as per RFC2445:</p>

<pre>    4.8.4.7 Unique Identifier
    ... The property MUST be specified in the &quot;VEVENT&quot;, &quot;VTODO&quot;,
    &quot;VJOURNAL&quot; or &quot;VFREEBUSY&quot; calendar components&quot;
</pre>
<p>If the &quot;auto_uid&quot; flag is set to true, will automatically generate a default UID for each type which requires it, based on the RFC-suggested algorithm. Explicitly-set UID attributes will override this auto-generated value.</p>
<p>If a filename or data argument is not passed, this just sets the object's &quot;VERSION&quot; and &quot;PRODID&quot; properties to &quot;2.0&quot; (or &quot;1.0&quot; if the &quot;vcal10&quot; flag is passed) and the value of the &quot;product_id&quot; method respectively.</p>
<p>Returns a false value upon failure to open or parse the file or data; this false value is a Class::ReturnValue object and can be queried as to its &quot;error_message&quot;.</p> <h3>parse [ data =&gt; $data, ] [ filename =&gt; $file, ]</h3>
<p>Parse a &quot;.ics&quot; file or string containing one, and populate $self with its contents.</p>
<p>Should only be called once on a given object, and will be automatically called by &quot;new&quot; if you provide arguments to &quot;new&quot;.</p>
<p>Returns $self on success. Returns a false value upon failure to open or parse the file or data; this false value is a Class::ReturnValue object and can be queried as to its &quot;error_message&quot;.</p> <h3>ical_entry_type</h3>
<p>Returns &quot;VCALENDAR&quot;, its iCalendar entry name.</p> <h3>product_id</h3>
<p>Returns the product ID used in the calendar's &quot;PRODID&quot; property; you may wish to override this in a subclass for your own application.</p> <h3>mandatory_unique_properties</h3>
<p>According to the iCalendar standard, the following properties must be specified exactly one time for a calendar:</p>

<pre>      prodid version
</pre> <h3>optional_unique_properties</h3>
<p>According to the iCalendar standard, the following properties may be specified at most one time for a calendar:</p>

<pre>      calscale method
</pre> <h2>DEPENDENCIES</h2>
<p>Data::ICal requires Class::Accessor, Text::vFile::asData, MIME::QuotedPrint, and Class::ReturnValue.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>Data::ICal does not support time zone daylight or standard entries, so time zone components are basically useless.</p>
<p>While Data::ICal tries to check which properties are required and repeatable, this only works in simple cases; it does not check for properties that must either both exist or both not exist, or for mutually exclusive properties.</p>
<p>Data::ICal does not check to see if property parameter names are known in general or allowed on the particular property.</p>
<p>Data::ICal does not check to see if nested entries are nested properly (alarms in todos and events only, everything else in calendars only).</p>
<p>The only property encoding supported by Data::ICal is quoted printable.</p>
<p>Please report any bugs or feature requests to &quot;bug-data-ical@rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org&gt;.</p> <h2>AUTHOR</h2>
<p>Best Practical Solutions, LLC &lt;modules@bestpractical.com&gt;</p> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright (c) 2005 - 2020, Best Practical Solutions, LLC. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p>
