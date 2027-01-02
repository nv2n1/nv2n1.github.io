---
title: "Data::ICal::Property(3)"
name: "data-ical-property"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-ical-property/"
description: "Data::ICal::Property – Represents a property on an entry in an iCalendar file"
---

<p>Data::ICal::Property – Represents a property on an entry in an iCalendar file</p> <h2>DESCRIPTION</h2>
<p>A Data::ICal::Property object represents a single property on an entry in an iCalendar file. Properties have parameters in addition to their value.</p>
<p>You shouldn't need to create Data::ICal::Property values directly -- just use &quot;add_property&quot; in Data::ICal::Entry.</p>
<p>The &quot;encoding&quot; parameter value is only interpreted by Data::ICal in the &quot;decoded_value&quot; and &quot;encode&quot; methods: all other methods access the encoded version directly (if there is an encoding).</p>
<p>Currently, the only supported encoding is &quot;QUOTED-PRINTABLE&quot;.</p> <h2>METHODS</h2> <h3>new $key, $value, [$parameter_hash]</h3>
<p>Creates a new Data::ICal::Property with key $key and value $value.</p>
<p>If $parameter_hash is provided, sets the property's parameters to it. The parameter hash should have keys equal to the names of the parameters (case insensitive; parameter hashes should not contain two different keys which are the same when converted to upper case); the values should either be a string if the parameter has a single value or an array reference of strings if the parameter has multiple values.</p> <h3>key [$key]</h3>
<p>Gets or sets the key name of this property.</p> <h3>value [$value]</h3>
<p>Gets or sets the value of this property.</p> <h3>parameters [$param_hash]</h3>
<p>Gets or sets the parameter hash reference of this property. Parameter keys are converted to upper case.</p> <h3>vcal10 [$bool]</h3>
<p>Gets or sets a boolean saying whether this should be interpreted as vCalendar 1.0 (as opposed to iCalendar 2.0). Generally, you can just set this on your main Data::ICal object when you construct it; &quot;add_entry&quot; automatically makes sure that sub-entries end up with the same value as their parents, and &quot;add_property&quot; makes sure that properties end up with the same value as their entry.</p> <h3>decoded_value</h3>
<p>Gets the value of this property, converted from the encoding specified in its encoding parameter. (That is, &quot;value&quot; will return the encoded version; this will apply the encoding.) If the encoding is not specified or recognized, just returns the raw value.</p> <h3>encode $encoding</h3>
<p>Calls &quot;decoded_value&quot; to get the current decoded value, then encodes it in $encoding, sets the value to that, and sets the encoding parameter to $encoding. ($encoding is first converted to upper case.)</p>
<p>If $encoding is undef, deletes the encoding parameter and sets the value to the decoded value. Does nothing if the encoding is not recognized.</p> <h3>as_string ARGS</h3>
<p>Returns the property formatted as a string (including trailing newline).</p>
<p>Takes named arguments:</p>
<dl> 
<dt>fold</dt> 
<dd>Defaults to true. pass in a false value if you need to generate non-rfc-compliant calendars.</dd> 
<dt>crlf</dt> 
<dd>Defaults to &quot;\x0d\x0a&quot;, per RFC 2445 spec. This option is primarily for backwards compatibility with version of this module prior to 0.16, which used &quot;\x0a&quot;.</dd>
</dl> <h2>AUTHOR</h2>
<p>Best Practical Solutions, LLC &lt;modules@bestpractical.com&gt;</p> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright (c) 2005 - 2020, Best Practical Solutions, LLC. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p>
