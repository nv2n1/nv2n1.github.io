---
title: "XML::Compile::Schema::BuiltInTypes(3)"
name: "xml-compile-schema-builtintypes"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-compile-schema-builtintypes/"
description: "XML::Compile::Schema::BuiltInTypes – Define handling of built-in data-types"
---

<p>XML::Compile::Schema::BuiltInTypes – Define handling of built-in data-types</p> <h2>INHERITANCE</h2>
<pre> XML::Compile::Schema::BuiltInTypes
   is an Exporter
</pre> <h2>SYNOPSIS</h2>
<pre><code> # Not for end-users
 use XML::Compile::Schema::BuiltInTypes qw/%builtin_types/;</code></pre><h2>DESCRIPTION</h2>
<p>Different schema specifications specify different available types, but there is a lot over overlap. The XML::Compile::Schema::Specs module defines the availability, but here the types are implemented.</p>
<p>This implementation certainly does not try to be minimal in size: following the letter of the restriction rules and inheritance structure defined by the W3C schema specification would be too slow.</p> <h2>FUNCTIONS</h2> <h3>Real functions</h3>
<dl> 
<dt><b>builtin_type_info</b>($type)</dt> 
<dd>Returns the configuration for $type, which is a HASH. Be aware that the information in this HASH will change over time without too much notice. Implement regression-tests in this if you use it!</dd>
</dl> <h3>The Types</h3>
<p>The functions named in this section are all used at compile-time by the translator. At that moment, they will be placed in the kind-of opcode tree which will process the data at run-time. You <b>cannot call</b> these functions yourself.</p>
<p>XML::Compile will automatically format the value for you. For instance, a float supplied to a field defined as type Integer will be converted to an integer. Data supplied to a field of type base64Binary will be encoded as Base64 for you: you shouldn't do the conversion yourself, you'll get double encoding!</p>
<p><i>Any</i></p>
<dl> 
<dt><b>anyAtomicType</b>()</dt> 
 
<dt><b>anySimpleType</b>()</dt> 
 
<dt><b>anyType</b>()</dt> 
<dd>Both any*Type built-ins can contain any kind of data. Perl decides how to represent the passed values.</dd> 
<dt><b>error</b>()</dt> 

</dl>
<p><i>Ungrouped types</i></p>
<dl> 
<dt><b>boolean</b>()</dt> 
<dd>Contains &quot;true&quot;, &quot;false&quot;, 1 (is true), or 0 (is false). When the writer sees a value equal to 'true' or 'false', those are used. Otherwise, the trueth value is evaluated into '0' or '1'. <p>The reader will return '0' (also when the XML contains the string 'false', to simplify the Perl code) or '1'.</p> </dd> 
<dt><b>pattern</b>()</dt> 

</dl>
<p><i>Big Integers</i></p>
<p>Schema's define integer types which are derived from the &quot;decimal&quot; type. These values can grow enormously large, and therefore can only be handled correctly using Math::BigInt. When the translator is built with the &quot;sloppy_integers&quot; option, this will simplify (speed-up) the produced code considerably: all integers then shall be between -2G and +2G.</p>
<dl> 
<dt><b>integer</b>()</dt> 
<dd>An integer with an undertermined (but possibly large) number of digits.</dd> 
<dt><b>long</b>()</dt> 
<dd>A little bit shorter than an integer, but still up-to 19 digits.</dd> 
<dt><b>negativeInteger</b>()</dt> 
 
<dt><b>nonNegativeInteger</b>()</dt> 
 
<dt><b>nonPositiveInteger</b>()</dt> 
 
<dt><b>positiveInteger</b>()</dt> 
 
<dt><b>unsignedInt</b>()</dt> 
<dd>Just too long to fit in Perl's ints.</dd> 
<dt><b>unsignedLong</b>()</dt> 
<dd>Value up-to 20 digits.</dd>
</dl>
<p><i>Integers</i></p>
<dl> 
<dt><b>byte</b>()</dt> 
<dd>Signed 8-bits value.</dd> 
<dt><b>int</b>()</dt> 
 
<dt><b>short</b>()</dt> 
<dd>Signed 16-bits value.</dd> 
<dt><b>unsignedByte</b>()</dt> 
<dd>Unsigned 8-bits value.</dd> 
<dt><b>unsignedShort</b>()</dt> 
<dd>unsigned 16-bits value.</dd>
</dl>
<p><i>Floating-point</i></p>
<dl> 
<dt><b>decimal</b>()</dt> 
<dd>Decimals are painful: they can be very large, much larger than Perl's internal floats. Therefore, we need to use Math::BigFloat which are slow but nearly seamlessly invisible in the application.</dd> 
<dt><b>double</b>()</dt> 
<dd>A floating-point value &quot;m x 2**e&quot;, where m is an integer whose absolute value is less than 253, and e is an integer between −1074 and 971, inclusive. <p>The implementation does not limited the double in size, but maps it onto an precisionDecimal (Math::BigFloat) unless &quot;sloppy_float&quot; is set.</p> </dd> 
<dt><b>float</b>()</dt> 
<dd>A small floating-point value &quot;m x 2**e&quot; where m is an integer whose absolute value is less than 224, and e is an integer between −149 and 104, inclusive. <p>The implementation does not limited the float in size, but maps it onto an precisionDecimal (Math::BigFloat) unless &quot;sloppy_float&quot; is set.</p> </dd> 
<dt><b>precisionDecimal</b>()</dt> 
<dd>Floating point value that closely corresponds to the floating-point decimal datatypes described by IEEE/ANSI-754.</dd>
</dl>
<p><i>Encoding</i></p>
<dl> 
<dt><b>base64Binary</b>()</dt> 
<dd>In the hash, it will be kept as binary data. In XML, it will be base64 encoded.</dd> 
<dt><b>hexBinary</b>()</dt> 
<dd>In the hash, it will be kept as binary data. In XML, it will be hex encoded, two hex digits per byte.</dd>
</dl>
<p><i>Dates</i></p>
<dl> 
<dt><b>date</b>()</dt> 
<dd>A day, represented in localtime as &quot;YYYY-MM-DD&quot; or &quot;YYYY-MM-DD[-+]HH:mm&quot;. When a decimal value is passed, it is interpreted as &quot;time&quot; value in UTC, and will be formatted as required. When reading, the date string will not be parsed.</dd> 
<dt><b>dateTime</b>()</dt> 
<dd>A moment, represented as &quot;date T time tz?&quot;, where date is &quot;YYYY-MM-DD&quot;, time is &quot;HH:MM:SS&quot;, and the time-zone tz is either &quot;-HH:mm&quot;, &quot;+HH:mm&quot;, or &quot;Z&quot; for UTC. The time-zone is optional, but can better be used because the default is not defined in the standard. For that reason, the &quot;dateTimeStamp&quot; got introduced, which requires the timezone. <p>When a decimal value is passed, it is interpreted as &quot;time&quot; value in UTC, and will be formatted as required. This will not work when the dateTime extended type has facet &quot;explicitTimeZome=&quot;prohibited&quot;&quot;.</p> <p>When reading, the date string will not be parsed. Parsing timestamps is quite expensive, therefore not preformed automatically. You may try Time::Local in combination with Date::Parse, or Time::Piece::ISO. Be very careful with the timezone settings in your program, which effects &quot;mktime&quot; which is used by these implementations. Best to run your application in GMT/UTC/UCT/Z.</p> </dd> 
<dt><b>dateTimeStamp</b>()</dt> 
<dd>Like &quot;dateTime&quot;, but with required timezone which means that it is better defined. All other handling is the same.</dd> 
<dt><b>gDay</b>()</dt> 
<dd>Format &quot;---12&quot; or &quot;---12+09:00&quot; (12 days, optional time-zone)</dd> 
<dt><b>gMonth</b>()</dt> 
<dd>Format &quot;--09&quot; or &quot;--09+07:00&quot; (9 months, optional time-zone)</dd> 
<dt><b>gMonthDay</b>()</dt> 
<dd>Format &quot;--09-12&quot; or &quot;--09-12+07:00&quot; (9 months 12 days, optional time-zone)</dd> 
<dt><b>gYear</b>()</dt> 
<dd>Format 2006 or &quot;2006+07:00&quot; (year 2006, optional time-zone)</dd> 
<dt><b>gYearMonth</b>()</dt> 
<dd>Format &quot;2006-11&quot; or &quot;2006-11+07:00&quot; (november 2006, optional time-zone)</dd> 
<dt><b>time</b>()</dt> 
<dd>An moment in time, as can happen every day.</dd>
</dl>
<p><i>Duration</i></p>
<p>See <b>XML::Compile::Util::duration2secs()</b> to convert duration stamps into seconds.</p>
<dl> 
<dt><b>dayTimeDuration</b>()</dt> 
<dd>Format &quot;-PnDTnHnMnS&quot;, where optional starting &quot;-&quot; means negative. The &quot;P&quot; is obligatory, and the &quot;T&quot; indicates start of a time part. All other &quot;n[DHMS]&quot; are optional.</dd> 
<dt><b>duration</b>()</dt> 
<dd>Format &quot;-PnYnMnDTnHnMnS&quot;, where optional starting &quot;-&quot; means negative. The &quot;P&quot; is obligatory, and the &quot;T&quot; indicates start of a time part. All other &quot;n[YMDHMS]&quot; are optional.</dd> 
<dt><b>yearMonthDuration</b>()</dt> 
<dd>Format &quot;-PnYnMn&quot;, where optional starting &quot;-&quot; means negative. The &quot;P&quot; is obligatory, the &quot;n[YM]&quot; are optional.</dd>
</dl>
<p><i>Strings</i></p>
<dl> 
<dt><b>ID</b>(, IDREF, IDREFS)</dt> 
<dd>A label, reference to a label, or set of references. <p>PARTIAL IMPLEMENTATION: the validity of used characters is not checked.</p> </dd> 
<dt><b>NCName</b>(, ENTITY, ENTITIES)</dt> 
<dd>A name which contains no colons (a non-colonized name).</dd> 
<dt><b>Name</b>()</dt> 
 
<dt><b>language</b>()</dt> 
<dd>An RFC3066 language indicator.</dd> 
<dt><b>normalizedString</b>()</dt> 
<dd>String where all sequence of white-spaces (including new-lines) are interpreted as one blank. Blanks at beginning and the end of the string are ignored.</dd> 
<dt><b>string</b>()</dt> 
<dd>(Usually utf8) string.</dd> 
<dt><b>token</b>(, NMTOKEN, NMTOKENS)</dt> 

</dl>
<p><i>URI</i></p>
<dl> 
<dt><b>NOTATION</b>()</dt> 
<dd>NOT IMPLEMENTED, so treated as string.</dd> 
<dt><b>QName</b>()</dt> 
<dd>A qualified type name: a type name with optional prefix. The prefix notation &quot;prefix:type&quot; will be translated into the &quot;{$ns}type&quot; notation. <p>For writers, this translation can only happen when the $ns is also in use on some other place in the message: the name-space declaration can not be added at run-time. In other cases, you will get a run-time error. Play with XML::Compile::Schema::compile(prefixes), predefining evenything what may be used, setting the &quot;used&quot; count to 1.</p> </dd> 
<dt><b>anyURI</b>()</dt> 
<dd>You may pass a string or, for instance, an URI object which will be stringified into an URI. When read, the data will not automatically be translated into an URI object: it may not be used that way.</dd>
</dl>
<p><i>only in 1999 and 2000/10 schemas</i></p>
<dl> 
<dt><b>binary</b>()</dt> 
<dd>Perl strings can contain any byte, also nul-strings, so can contain any sequence of bits. Limited to byte length.</dd> 
<dt><b>timeDuration</b>()</dt> 
<dd>'Old' name for <b>duration()</b>.</dd> 
<dt><b>uriReference</b>()</dt> 
<dd>Probably the same rules as <b>anyURI()</b>.</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of XML-Compile distribution version 1.64, built on October 21, 2024. Website: <i>http://perl.overmeer.net/xml-compile/</i></p> <h2>LICENSE</h2>
<p>Copyrights 2006-2024 by [Mark Overmeer &lt;markov@cpan.org&gt;]. For other contributors see ChangeLog.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See <i>http://dev.perl.org/licenses/</i></p>
