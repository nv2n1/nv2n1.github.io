---
title: "DateTime::Locale(3)"
name: "datetime-locale"
section: "3"
letter: "d"
url: "/docs/linux/man/3-datetime-locale/"
description: "DateTime::Locale – Localization support for DateTime.pm"
---

<p>DateTime::Locale – Localization support for DateTime.pm</p> <h2>VERSION</h2>
<p>version 1.45</p> <h2>SYNOPSIS</h2>
<pre><code>  use DateTime::Locale;
  my $loc = DateTime::Locale-&gt;load('en-GB');
  print $loc-&gt;native_name, "\n", $loc-&gt;datetime_format_long, "\n";
  # but mostly just things like ...
  my $dt = DateTime-&gt;now( locale =&gt; 'fr' );
  print "Aujourd'hui le mois est " . $dt-&gt;month_name, "\n";</code></pre><h2>DESCRIPTION</h2>
<p>DateTime::Locale is primarily a factory for the various locale subclasses. It also provides some functions for getting information on all the available locales.</p>
<p>If you want to know what methods are available for locale objects, then please read the DateTime::Locale::FromData documentation.</p> <h2>USAGE</h2>
<p>This module provides the following class methods:</p> <h3>DateTime::Locale-&gt;load( $locale_code | $locale_name )</h3>
<p>Returns the locale object for the specified locale code or name - see the DateTime::Locale::Catalog documentation for the list of available codes and names. The name provided may be either the English or native name.</p>
<p>If the requested locale is not found, a fallback search takes place to find a suitable replacement.</p>
<p>The fallback search order is:</p>

<pre>  {language}-{script}-{territory}
  {language}-{script}
  {language}-{territory}-{variant}
  {language}-{territory}
  {language}
</pre>
<p>Eg. For the locale code &quot;es-XX-UNKNOWN&quot; the fallback search would be:</p>

<pre>  es-XX-UNKNOWN   # Fails - no such locale
  es-XX           # Fails - no such locale
  es              # Found - the es locale is returned as the
                  # closest match to the requested id
</pre>
<p>Eg. For the locale code &quot;es-Latn-XX&quot; the fallback search would be:</p>

<pre>  es-Latn-XX      # Fails - no such locale
  es-Latn         # Fails - no such locale
  es-XX           # Fails - no such locale
  es              # Found - the es locale is returned as the
                  # closest match to the requested id
</pre>
<p>If no suitable replacement is found, then an exception is thrown.</p>
<p>The loaded locale is cached, so that <b>locale objects may be singletons</b>. Calling &quot;DateTime::Locale-&gt;register_from_data&quot;, &quot;DateTime::Locale-&gt;add_aliases&quot;, or &quot;DateTime::Locale-&gt;remove_alias&quot; clears the cache.</p> <h3>DateTime::Locale-&gt;codes</h3>
<pre>  my @codes = DateTime::Locale-&gt;codes;
  my $codes = DateTime::Locale-&gt;codes;
</pre>
<p>Returns an unsorted list of the available locale codes, or an array reference if called in a scalar context. This list does not include aliases.</p> <h3>DateTime::Locale-&gt;names</h3>
<pre>  my @names = DateTime::Locale-&gt;names;
  my $names = DateTime::Locale-&gt;names;
</pre>
<p>Returns an unsorted list of the available locale names in English, or an array reference if called in a scalar context.</p> <h3>DateTime::Locale-&gt;native_names</h3>
<pre>  my @names = DateTime::Locale-&gt;native_names;
  my $names = DateTime::Locale-&gt;native_names;
</pre>
<p>Returns an unsorted list of the available locale names in their native language, or an array reference if called in a scalar context. All native names use UTF-8 as appropriate.</p> <h3>DateTime::Locale-&gt;register_from_data( $locale_data )</h3>
<p>This method allows you to register a custom locale. The data for the locale is specified as a hash (or hashref) where the keys match the method names given in DateTime::Locale::FromData.</p>
<p>If you just want to make some small changes on top of an existing locale you can get that locale's data by calling &quot;$locale-&gt;locale_data&quot;.</p>
<p>Here is an example of making a custom locale based off of &quot;en-US&quot;:</p>

<pre>  my $locale = DateTime::Locale-&gt;load('en-US');
  my %data   = $locale-&gt;locale_data;
  $data{code}               = 'en-US-CUSTOM';
  $data{time_format_medium} = 'HH:mm:ss';
  DateTime::Locale-&gt;register_from_data(%data);
  # Prints 18:24:38
  say DateTime-&gt;now( locale =&gt; 'en-US-CUSTOM' )-&gt;strftime('%X');
  # Prints 6:24:38 PM
  say DateTime-&gt;now( locale =&gt; 'en-US' )-&gt;strftime('%X');
</pre>
<p>The keys that should be present in the hash are the same as the accessor methods provided by DateTime::Locale::FromData, except for the following:</p>
<dl> 
<dt>The *_code methods</dt> 
<dd>While you should provide a &quot;code&quot; key, the other methods like &quot;language_code&quot; and &quot;script_code&quot; are determined by parsing the code.</dd> 
<dt>All &quot;id&quot; returning methods</dt> 
<dd>These are aliases for the corresponding *code methods.</dd> 
<dt>&quot;prefers_24_hour_time&quot;</dt> 
<dd>This is determined by looking at the short time format to see how it formats hours,</dd> 
<dt>&quot;date_format_default&quot; and &quot;time_format_default&quot;</dt> 
<dd>These are the corresponding medium formats.</dd> 
<dt>&quot;datetime_format&quot; and &quot;datetime_format_default&quot;</dt> 
<dd>This is the same as the medium format.</dd> 
<dt>&quot;date_formats&quot; and &quot;time_formats&quot;</dt> 
<dd>These are calculated as needed.</dd> 
<dt>&quot;available_formats&quot;</dt> 
<dd>This should be provided as a hashref where the keys are things like &quot;Gy&quot; or &quot;MMMEd&quot; and the values are an actual format like &quot;y G&quot; or &quot;E, MMM d&quot;.</dd> 
<dt>&quot;locale_data&quot;</dt> 
<dd>This is everything you pass in.</dd>
</dl> <h2>LOADING LOCALES IN A PRE-FORKING SYSTEM</h2>
<p>If you are running an application that does pre-forking (for example with Starman), then you should try to load all the locales that you'll need in the parent process. Locales are loaded on-demand, so loading them once in each child will waste memory that could otherwise be shared.</p> <h2>CLDR DATA BUGS</h2>
<p>Please be aware that all locale data has been generated from the CLDR (Common Locale Data Repository) project locales data). The data is incomplete, and may contain errors in some locales.</p>
<p>When reporting errors in data, please check the primary data sources first, then where necessary report errors directly to the primary source via the CLDR bug report system. See &lt;http://unicode.org/cldr/filing_bug_reports.html&gt; for details.</p>
<p>Once these errors have been confirmed, please forward the error report and corrections to the DateTime mailing list, datetime@perl.org.</p> <h2>AUTHOR EMERITUS</h2>
<p>Richard Evans wrote the first version of DateTime::Locale, including the tools to extract the CLDR data.</p> <h2>SEE ALSO</h2>
<p>datetime@perl.org mailing list</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/DateTime-Locale/issues&gt;.</p>
<p>There is a mailing list available for users of this distribution, &lt;mailto:datetime@perl.org&gt;.</p> <h2>SOURCE</h2>
<p>The source code repository for DateTime-Locale can be found at &lt;https://github.com/houseabsolute/DateTime-Locale&gt;.</p> <h2>DONATIONS</h2>
<p>If you'd like to thank me for the work I've done on this module, please consider making a &quot;donation&quot; to me via PayPal. I spend a lot of free time creating free software, and would appreciate any support you'd care to offer.</p>
<p>Please note that <b>I am not suggesting that you must do this</b> in order for me to continue working on this particular software. I will continue to do so, inasmuch as I have in the past, for as long as it interests me.</p>
<p>Similarly, a donation made in this way will probably not make me work on this software much more, unless I get so many donations that I can consider working on free software full time (let's all have a chuckle at that together).</p>
<p>To donate, log into PayPal and send money to autarch@urth.org, or use the button at &lt;https://houseabsolute.com/foss-donations/&gt;.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Alexander Pankoff &lt;ccntrq@screenri.de&gt;</li> <li>Jacques Deguest &lt;jack@deguest.jp&gt;</li> <li>James Raspass &lt;jraspass@gmail.com&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Mohammad S Anwar &lt;mohammad.anwar@yahoo.com&gt;</li> <li>Ryley Breiddal &lt;rbreiddal@presinet.com&gt;</li> <li>Sergey Leschenko &lt;Sergey.Leschenko@portaone.com&gt;</li> <li>yasu47b &lt;nakayamayasuhiro1986@gmail.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2003 - 2025 by Dave Rolsky.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
