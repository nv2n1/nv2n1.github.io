---
title: "DateTime::TimeZone(3)"
name: "datetime-timezone"
section: "3"
letter: "d"
url: "/docs/linux/man/3-datetime-timezone/"
description: "DateTime::TimeZone – Time zone object base class and factory"
---

<p>DateTime::TimeZone – Time zone object base class and factory</p> <h2>VERSION</h2>
<p>version 2.69</p> <h2>SYNOPSIS</h2>
<pre><code>  use DateTime;
  use DateTime::TimeZone;
  my $tz = DateTime::TimeZone-&gt;new( name =&gt; 'America/Chicago' );
  my $dt = DateTime-&gt;now();
  my $offset = $tz-&gt;offset_for_datetime($dt);</code></pre><h2>DESCRIPTION</h2>
<p>This class is the base class for all time zone objects. A time zone is represented internally as a set of observances, each of which describes the offset from GMT for a given time period.</p>
<p>Note that without the DateTime module, this module does not do much. It's primary interface is through a DateTime object, and most users will not need to directly use &quot;DateTime::TimeZone&quot; methods.</p> <h3>Special Case Platforms</h3>
<p>If you are on the Win32 platform, you will want to also install DateTime::TimeZone::Local::Win32. This will enable you to specify a time zone of 'local' when creating a DateTime object.</p>
<p>If you are on HPUX, install DateTime::TimeZone::HPUX. This provides support for HPUX style time zones like 'MET-1METDST'.</p> <h2>USAGE</h2>
<p>This class has the following methods:</p> <h3>DateTime::TimeZone-&gt;new( name =&gt; $tz_name )</h3>
<p>Given a valid time zone name, this method returns a new time zone blessed into the appropriate subclass. Subclasses are named for the given time zone, so that the time zone &quot;America/Chicago&quot; is the DateTime::TimeZone::America::Chicago class.</p>
<p>If the name given is a &quot;link&quot; name in the Olson database, the object created may have a different name. For example, there is a link from the old &quot;EST5EDT&quot; name to &quot;America/New_York&quot;.</p>
<p>When loading a time zone from the Olson database, the constructor checks the version of the loaded class to make sure it matches the version of the current DateTime::TimeZone installation. If they do not match it will issue a warning. This is useful because time zone names may fall out of use, but you may have an old module file installed for that time zone.</p>
<p>There are also several special values that can be given as names.</p>
<p>If the &quot;name&quot; parameter is &quot;floating&quot;, then a &quot;DateTime::TimeZone::Floating&quot; object is returned. A floating time zone does not have <i>any</i> offset, and is always the same time. This is useful for calendaring applications, which may need to specify that a given event happens at the same <i>local</i> time, regardless of where it occurs. See RFC 2445 &lt;https://www.ietf.org/rfc/rfc2445.txt&gt; for more details.</p>
<p>If the &quot;name&quot; parameter is &quot;UTC&quot;, then a &quot;DateTime::TimeZone::UTC&quot; object is returned.</p>
<p>If the &quot;name&quot; is an offset string, it is converted to a number, and a &quot;DateTime::TimeZone::OffsetOnly&quot; object is returned.</p>
<p><i>The &quot;local&quot; time zone</i></p>
<p>If the &quot;name&quot; parameter is &quot;local&quot;, then the module attempts to determine the local time zone for the system.</p>
<p>The method for finding the local zone varies by operating system. See the appropriate module for details of how we check for the local time zone.</p>
<ul> <li>DateTime::TimeZone::Local::Unix</li> <li>DateTime::TimeZone::Local::Android</li> <li>DateTime::TimeZone::Local::hpux</li> <li>DateTime::TimeZone::Local::Win32</li> <li>DateTime::TimeZone::Local::VMS</li>
</ul>
<p>If a local time zone is not found, then an exception will be thrown. This exception will always stringify to something containing the text &quot;Cannot determine local time zone&quot;.</p>
<p>If you are writing code for users to run on systems you do not control, you should try to account for the possibility that this exception may be thrown. Falling back to UTC might be a reasonable alternative.</p>
<p>When writing tests for your modules that might be run on others' systems, you are strongly encouraged to either not use &quot;local&quot; when creating DateTime objects or to set $ENV{TZ} to a known value in your test code. All of the per-OS classes check this environment variable.</p> <h3>$tz-&gt;offset_for_datetime( $dt )</h3>
<p>Given a &quot;DateTime&quot; object, this method returns the offset in seconds for the given datetime. This takes into account historical time zone information, as well as Daylight Saving Time. The offset is determined by looking at the object's UTC Rata Die days and seconds.</p> <h3>$tz-&gt;offset_for_local_datetime( $dt )</h3>
<p>Given a &quot;DateTime&quot; object, this method returns the offset in seconds for the given datetime. Unlike the previous method, this method uses the local time's Rata Die days and seconds. This should only be done when the corresponding UTC time is not yet known, because local times can be ambiguous due to Daylight Saving Time rules.</p> <h3>$tz-&gt;is_dst_for_datetime( $dt )</h3>
<p>Given a &quot;DateTime&quot; object, this method returns true if the DateTime is currently in Daylight Saving Time.</p> <h3>$tz-&gt;name</h3>
<p>Returns the name of the time zone.</p> <h3>$tz-&gt;short_name_for_datetime( $dt )</h3>
<p>Given a &quot;DateTime&quot; object, this method returns the &quot;short name&quot; for the current observance and rule this datetime is in. These are names like &quot;EST&quot;, &quot;GMT&quot;, etc.</p>
<p>It is <b>strongly</b> recommended that you do not rely on these names for anything other than display. These names are not official, and many of them are simply the invention of the Olson database maintainers. Moreover, these names are not unique. For example, there is an &quot;EST&quot; at both -0500 and +1000/+1100.</p> <h3>$tz-&gt;is_floating</h3>
<p>Returns a boolean indicating whether or not this object represents a floating time zone, as defined by RFC 2445 &lt;https://www.ietf.org/rfc/rfc2445.txt&gt;.</p> <h3>$tz-&gt;is_utc</h3>
<p>Indicates whether or not this object represents the UTC (GMT) time zone.</p> <h3>$tz-&gt;has_dst_changes</h3>
<p>Indicates whether or not this zone has <i>ever</i> had a change to and from DST, either in the past or future.</p> <h3>$tz-&gt;is_olson</h3>
<p>Returns true if the time zone is a named time zone from the Olson database.</p> <h3>$tz-&gt;category</h3>
<p>Returns the part of the time zone name before the first slash. For example, the &quot;America/Chicago&quot; time zone would return &quot;America&quot;.</p> <h3>DateTime::TimeZone-&gt;is_valid_name($name)</h3>
<p>Given a string, this method returns a boolean value indicating whether or not the string is a valid time zone name. If you are using &quot;DateTime::TimeZone::Alias&quot;, any aliases you've created will be valid.</p> <h3>DateTime::TimeZone-&gt;all_names</h3>
<p>This returns a pre-sorted list of all the time zone names. This list does not include link names. In scalar context, it returns an array reference, while in list context it returns an array.</p> <h3>DateTime::TimeZone-&gt;categories</h3>
<p>This returns a list of all time zone categories. In scalar context, it returns an array reference, while in list context it returns an array.</p> <h3>DateTime::TimeZone-&gt;links</h3>
<p>This returns a hash of all time zone links, where the keys are the old, deprecated names, and the values are the new names. In scalar context, it returns a hash reference, while in list context it returns a hash.</p> <h3>DateTime::TimeZone-&gt;names_in_category( $category )</h3>
<p>Given a valid category, this method returns a list of the names in that category, without the category portion. So the list for the &quot;America&quot; category would include the strings &quot;Chicago&quot;, &quot;Kentucky/Monticello&quot;, and &quot;New_York&quot;. In scalar context, it returns an array reference, while in list context it returns an array.</p> <h3>DateTime::TimeZone-&gt;<b>countries()</b></h3>
<p>Returns a sorted list of all the valid country codes (in lower-case) which can be passed to names_in_country(). In scalar context, it returns an array reference, while in list context it returns an array.</p>
<p>If you need to convert country codes to names or vice versa you can use &quot;Locale::Country&quot; to do so. Note that one of the codes returned is &quot;uk&quot;, which is an alias for the country code &quot;gb&quot;, and is not a valid ISO country code.</p> <h3>DateTime::TimeZone-&gt;names_in_country( $country_code )</h3>
<p>Given a two-letter ISO3166 country code, this method returns a list of time zones used in that country. The country code may be of any case. In scalar context, it returns an array reference, while in list context it returns an array.</p>
<p>This list is returned in an order vaguely based on geography and population. In general, the least used zones come last, but there are not guarantees of a specific order from one release to the next. This order is probably the best option for presenting zones names to end users.</p> <h3>DateTime::TimeZone-&gt;offset_as_seconds( $offset )</h3>
<p>Given an offset as a string, this returns the number of seconds represented by the offset as a positive or negative number. Returns &quot;undef&quot; if $offset is not in the range &quot;-99:59:59&quot; to &quot;+99:59:59&quot;.</p>
<p>The offset is expected to match either &quot;/^([\+\-])?(\d\d?):(\d\d)(?::(\d\d))?$/&quot; or &quot;/^([\+\-])?(\d\d)(\d\d)(\d\d)?$/&quot;. If it doesn't match either of these, &quot;undef&quot; will be returned.</p>
<p>This means that if you want to specify hours as a single digit, then each element of the offset must be separated by a colon (:).</p> <h3>DateTime::TimeZone-&gt;offset_as_string( $offset, $sep )</h3>
<p>Given an offset as a number, this returns the offset as a string. Returns &quot;undef&quot; if $offset is not in the range -359999 to 359999.</p>
<p>You can also provide an optional separator which will go between the hours, minutes, and seconds (if applicable) portions of the offset.</p> <h3>Storable Hooks</h3>
<p>This module provides freeze and thaw hooks for &quot;Storable&quot; so that the huge data structures for Olson time zones are not actually stored in the serialized structure.</p>
<p>If you subclass &quot;DateTime::TimeZone&quot;, you will inherit its hooks, which may not work for your module, so please test the interaction of your module with Storable.</p> <h2>LOADING TIME ZONES IN A PRE-FORKING SYSTEM</h2>
<p>If you are running an application that does pre-forking (for example with Starman), then you should try to load all the time zones that you'll need in the parent process. Time zones are loaded on-demand, so loading them once in each child will waste memory that could otherwise be shared.</p> <h2>CREDITS</h2>
<p>This module was inspired by Jesse Vincent's work on Date::ICal::Timezone, and written with much help from the datetime@perl.org list.</p> <h2>SEE ALSO</h2>
<p>datetime@perl.org mailing list</p>
<p>The tools directory of the DateTime::TimeZone distribution includes two scripts that may be of interest to some people. They are parse_olson and tests_from_zdump. Please run them with the --help flag to see what they can be used for.</p> <h2>SUPPORT</h2>
<p>Support for this module is provided via the datetime@perl.org email list.</p>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/DateTime-TimeZone/issues&gt;.</p> <h2>SOURCE</h2>
<p>The source code repository for DateTime-TimeZone can be found at &lt;https://github.com/houseabsolute/DateTime-TimeZone&gt;.</p> <h2>DONATIONS</h2>
<p>If you'd like to thank me for the work I've done on this module, please consider making a &quot;donation&quot; to me via PayPal. I spend a lot of free time creating free software, and would appreciate any support you'd care to offer.</p>
<p>Please note that <b>I am not suggesting that you must do this</b> in order for me to continue working on this particular software. I will continue to do so, inasmuch as I have in the past, for as long as it interests me.</p>
<p>Similarly, a donation made in this way will probably not make me work on this software much more, unless I get so many donations that I can consider working on free software full time (let's all have a chuckle at that together).</p>
<p>To donate, log into PayPal and send money to autarch@urth.org, or use the button at &lt;https://houseabsolute.com/foss-donations/&gt;.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Alexey Molchanov &lt;alexey.molchanov@gmail.com&gt;</li> <li>Alfie John &lt;alfiej@fastmail.fm&gt;</li> <li>Andrew Paprocki &lt;apaprocki@bloomberg.net&gt;</li> <li>Brian Fraser &lt;brian.fraser@booking.com&gt;</li> <li>Bron Gondwana &lt;brong@fastmail.fm&gt;</li> <li>Daisuke Maki &lt;dmaki@cpan.org&gt;</li> <li>David Pinkowitz &lt;dave@pinkowitz.com&gt;</li> <li>guillermo.galindo &lt;guillermo.galindo@meteologica.com&gt;</li> <li>Iain Truskett &lt;deceased&gt;</li> <li>Jakub Wilk &lt;jwilk@jwilk.net&gt;</li> <li>James E Keenan &lt;jkeenan@cpan.org&gt;</li> <li>Joshua Hoblitt &lt;jhoblitt@cpan.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>karupanerura &lt;karupa@cpan.org&gt;</li> <li>kclaggett &lt;kclaggett@proofpoint.com&gt;</li> <li>Matthew Horsfall &lt;wolfsage@gmail.com&gt;</li> <li>Mohammad S Anwar &lt;mohammad.anwar@yahoo.com&gt;</li> <li>Olaf Alders &lt;olaf@wundersolutions.com&gt;</li> <li>Peter Rabbitson &lt;ribasushi@cpan.org&gt;</li> <li>Tom Wyant &lt;wyant@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Dave Rolsky.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
