---
title: "Data::Printer::Filter::DateTime(3)"
name: "data-printer-filter-datetime"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-printer-filter-datetime/"
description: "Data::Printer::Filter::DateTime – pretty-printing date and time objects (not just DateTime!)"
---

<p>Data::Printer::Filter::DateTime – pretty-printing date and time objects (not just DateTime!)</p> <h2>SYNOPSIS</h2>
<p>In your ".dataprinter" file:</p><pre><code>    filters = DateTime</code></pre><p>You may also customize the look and feel with the following options (defaults shown):</p><pre><code>    filter_datetime.show_class_name = 1
    filter_datetime.show_timezone   = 0
    # you can even customize your themes:
    colors.datetime = #cc7a23</code></pre><p>That's it!</p><h2>DESCRIPTION</h2>
<p>This is a filter plugin for Data::Printer. It filters through several date and time manipulation classes and displays the time (or time duration) as a string.</p> <h3>Parsed Modules</h3>
<ul> <li>Time::Piece, Time::Seconds</li> <li>Time::Moment</li> <li>DateTime, DateTime::Duration, DateTime::Incomplete, DateTime::TimeZone</li> <li>DateTime::Tiny</li> <li>Date</li> <li>Date::Tiny</li> <li>Date::Calc::Object</li> <li>Date::Handler, Date::Handler::Delta</li> <li>Date::Simple</li> <li>Mojo::Date</li> <li>Class::Date, Class::Date::Rel</li> <li>Date::Manip</li>
</ul>
<p>If you have any suggestions for more modules or better output, please let us know.</p> <h2>SEE ALSO</h2>
<p>Data::Printer</p>
