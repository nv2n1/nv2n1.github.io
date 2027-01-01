---
title: "DateTime::Locale::FromData(3)"
name: "datetime-locale-fromdata"
section: "3"
letter: "d"
url: "/docs/linux/man/3-datetime-locale-fromdata/"
description: "DateTime::Locale::FromData – Class for locale objects instantiated from pre-defined data"
---

<p>DateTime::Locale::FromData – Class for locale objects instantiated from pre-defined data</p> <h2>VERSION</h2>
<p>version 1.45</p> <h2>SYNOPSIS</h2>
<pre><code>  my $locale = DateTime::Locale::FromData-&gt;new(%lots_of_data)</code></pre><h2>DESCRIPTION</h2>
<p>This class is used to represent locales instantiated from the data in the DateTime::Locale::Data module.</p> <h2>METHODS</h2>
<p>This class provides the following methods:</p> <h3>$locale-&gt;code</h3>
<p>The complete locale id, something like &quot;en-US&quot;.</p> <h3>$locale-&gt;language_code</h3>
<p>The language portion of the code, like &quot;en&quot;.</p> <h3>$locale-&gt;script_code</h3>
<p>The script portion of the code, like &quot;Hant&quot;.</p> <h3>$locale-&gt;territory_code</h3>
<p>The territory portion of the code, like &quot;US&quot;.</p> <h3>$locale-&gt;variant_code</h3>
<p>The variant portion of the code, like &quot;POSIX&quot;.</p> <h3>$locale-&gt;name</h3>
<p>The locale's complete name, which always includes at least a language component, plus optional territory and variant components. Something like &quot;English United States&quot;. The value returned will always be in English.</p> <h3>$locale-&gt;language</h3> <h3>$locale-&gt;script</h3> <h3>$locale-&gt;territory</h3> <h3>$locale-&gt;variant</h3>
<p>The relevant component from the locale's complete name, like &quot;English&quot; or &quot;United States&quot;.</p> <h3>$locale-&gt;native_name</h3>
<p>The locale's complete name in localized form as a UTF-8 string.</p> <h3>$locale-&gt;native_language</h3> <h3>$locale-&gt;native_script</h3> <h3>$locale-&gt;native_territory</h3> <h3>$locale-&gt;native_variant</h3>
<p>The relevant component from the locale's complete native name as a UTF-8 string.</p> <h3>$locale-&gt;month_format_wide</h3> <h3>$locale-&gt;month_format_abbreviated</h3> <h3>$locale-&gt;month_format_narrow</h3> <h3>$locale-&gt;month_stand_alone_wide</h3> <h3>$locale-&gt;month_stand_alone_abbreviated</h3> <h3>$locale-&gt;month_stand_alone_narrow</h3> <h3>$locale-&gt;day_format_wide</h3> <h3>$locale-&gt;day_format_abbreviated</h3> <h3>$locale-&gt;day_format_narrow</h3> <h3>$locale-&gt;day_stand_alone_wide</h3> <h3>$locale-&gt;day_stand_alone_abbreviated</h3> <h3>$locale-&gt;day_stand_alone_narrow</h3> <h3>$locale-&gt;quarter_format_wide</h3> <h3>$locale-&gt;quarter_format_abbreviated</h3> <h3>$locale-&gt;quarter_format_narrow</h3> <h3>$locale-&gt;quarter_stand_alone_wide</h3> <h3>$locale-&gt;quarter_stand_alone_abbreviated</h3> <h3>$locale-&gt;quarter_stand_alone_narrow</h3> <h3>$locale-&gt;am_pm_abbreviated</h3> <h3>$locale-&gt;era_wide</h3> <h3>$locale-&gt;era_abbreviated</h3> <h3>$locale-&gt;era_narrow</h3>
<p>These methods all return an array reference containing the specified data.</p>
<p>The methods with &quot;format&quot; in the name should return strings that can be used a part of a string, like &quot;the month of July&quot;. The stand alone values are for use in things like calendars as opposed to a sentence.</p>
<p>The narrow forms may not be unique (for example, in the day column heading for a calendar it's okay to have &quot;T&quot; for both Tuesday and Thursday).</p>
<p>The wide name should always be the full name of thing in question. The narrow name should be just one or two characters.</p>
<p><b>These methods return a reference to the data stored in the locale object. If</b> <b>you change this reference's contents, this will affect the data in the locale</b> <b>object! You should clone the data first if you want to modify it.</b></p> <h3>$locale-&gt;date_format_full</h3> <h3>$locale-&gt;date_format_long</h3> <h3>$locale-&gt;date_format_medium</h3> <h3>$locale-&gt;date_format_short</h3> <h3>$locale-&gt;time_format_full</h3> <h3>$locale-&gt;time_format_long</h3> <h3>$locale-&gt;time_format_medium</h3> <h3>$locale-&gt;time_format_short</h3> <h3>$locale-&gt;datetime_format_full</h3> <h3>$locale-&gt;datetime_format_long</h3> <h3>$locale-&gt;datetime_format_medium</h3> <h3>$locale-&gt;datetime_format_short</h3>
<p>These methods return strings appropriate for the &quot;DateTime-&gt;format_cldr&quot; method.</p> <h3>$locale-&gt;format_for($name)</h3>
<p>These are accessed by passing a name to &quot;$locale-&gt;format_for(...)&quot;, where the name is a CLDR-style format specifier.</p>
<p>The return value is a string suitable for passing to &quot;$dt-&gt;format_cldr&quot;, so you can do something like this:</p>

<pre>  print $dt-&gt;format_cldr( $dt-&gt;locale-&gt;format_for('MMMdd') )
</pre>
<p>which for the &quot;en&quot; locale would print out something like &quot;08 Jul&quot;.</p>
<p>Note that the localization may also include additional text specific to the locale. For example, the &quot;MMMMd&quot; format for the &quot;zh&quot; locale includes the Chinese characters for &quot;day&quot; (日) and month (月), so you get something like &quot;8月23日&quot;.</p> <h3>$locale-&gt;available_formats</h3>
<p>This should return a list of all the format names that could be passed to &quot;$locale-&gt;format_for&quot;.</p>
<p>See the documentation for individual locales for details and examples of these formats. The format names that are available vary by locale.</p> <h3>$locale-&gt;glibc_datetime_format</h3> <h3>$locale-&gt;glibc_date_format</h3> <h3>$locale-&gt;glibc_date_1_format</h3> <h3>$locale-&gt;glibc_time_format</h3> <h3>$locale-&gt;glibc_time_12_format</h3>
<p>These methods return strings appropriate for the &quot;DateTime-&gt;strftime&quot; method. However, you are strongly encouraged to use the other format methods, which use the CLDR format data. They are primarily included for the benefit for DateTime::Format::Strptime.</p> <h3>$locale-&gt;version</h3>
<p>The CLDR version from which this locale was generated.</p> <h3>$locale-&gt;prefers_24_hour_time</h3>
<p>Returns a boolean indicating whether or not the locale prefers 24-hour time.</p> <h3>$locale-&gt;first_day_of_week</h3>
<p>Returns a number from 1 to 7 indicating the <i>local</i> first day of the week, with Monday being 1 and Sunday being 7.</p> <h3>$locale-&gt;locale_data</h3>
<p>Returns a clone of the original data used to create this locale as a hash. This is here to facilitate creating custom locales via &quot;DateTime::Locale-&quot;register_data_locale&gt;.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/DateTime-Locale/issues&gt;.</p>
<p>There is a mailing list available for users of this distribution, &lt;mailto:datetime@perl.org&gt;.</p> <h2>SOURCE</h2>
<p>The source code repository for DateTime-Locale can be found at &lt;https://github.com/houseabsolute/DateTime-Locale&gt;.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2003 - 2025 by Dave Rolsky.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
