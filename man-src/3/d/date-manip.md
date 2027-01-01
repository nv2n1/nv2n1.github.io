---
title: "Date::Manip(3)"
name: "date-manip"
section: "3"
letter: "d"
url: "/docs/linux/man/3-date-manip/"
description: "Date::Manip – Date manipulation routines"
---

<p>Date::Manip – Date manipulation routines</p> <h2>DESCRIPTION</h2>
<p>Date::Manip is a series of modules designed to make any common date/time operation easy to do. Operations such as comparing two times, determining a date a given amount of time from another, or parsing international times are all easily done. It deals with time as it is used in the Gregorian calendar (the one currently in use) with full support for time changes due to daylight saving time.</p>
<p>From the very beginning, the main focus of Date::Manip has been to be able to do ANY desired date/time operation easily. Many other modules exist which may do a subset of these operations quicker or more efficiently, but no other module can do all of the operations available in Date::Manip.</p>
<p>Date::Manip has functionality to work with several fundamental types of data.</p>
<dl> 
<dt><b>dates</b></dt> 
<dd>The word date is used extensively here and is somewhat misleading. In Date::Manip, a date consists of three pieces of information: a calendar date (year, month, day), a time of day (hour, minute, second), and time zone information. Calendar dates and times are fully handled. Time zones are handled as well, but depending on how you use Date::Manip, there may be some limitations as discussed below.</dd> 
<dt><b>delta</b></dt> 
<dd>A delta is an amount of time (i.e. the amount of time between two different dates). Think of it as the duration of an event or the amount of time between two dates. <p>A delta refers only to an amount of time. It includes no information about a starting or ending date/time. Most people will think of a delta as an amount of time, but the term 'time' is already used so much in this module that I didn't want to use it here in order to avoid confusion.</p> </dd> 
<dt><b>recurrence</b></dt> 
<dd>A recurring event is something which occurs on a regular recurring basis.</dd> 
<dt><b>holidays</b> and <b>events</b></dt> 
<dd>Holidays and events are basically named dates or recurrences.</dd>
</dl>
<p>Among other things, Date::Manip allow you to:</p>
<dl> 
<dt><b>*</b></dt> 
<dd>Enter a date in practically any format you choose.</dd> 
<dt><b>*</b></dt> 
<dd>Compare two dates, entered in widely different formats to determine which is earlier.</dd> 
<dt><b>*</b></dt> 
<dd>Extract any information you want from a date using a format string similar to the Unix date command.</dd> 
<dt><b>*</b></dt> 
<dd>Determine the amount of time between two dates, or add an amount of time (a delta) to a date to get a second date.</dd> 
<dt><b>*</b></dt> 
<dd>Work with dates using international formats (foreign month names, 12/10/95 referring to October rather than December, etc.).</dd> 
<dt><b>*</b></dt> 
<dd>Convert dates from one timezone to another.</dd> 
<dt><b>*</b></dt> 
<dd>To find a list of dates where a recurring event happens.</dd>
</dl>
<p>Each of these tasks is trivial (one or two lines at most) with this package.</p> <h2>HOW TO USE DATE::MANIP</h2>
<p>There are three different ways to use Date::Manip . There are three interfaces (version 5 functional interface, version 6 functional, and version 6 object-oriented). A complete description of each is included in the Date::Manip::Interfaces document. The recommended (and the only one with access to the full functionality of the module) is using the Object-Oriented interface.</p> <h2>SEE ALSO</h2>
<p>Because Date::Manip performs so many operations, the documentation is extensive. It includes the following documents:</p> <h3>Information about the different interfaces</h3>
<p>Read this for a detailed description of each of the interfaces, including information on how to choose and use the interface best suited to your situation.</p>
<dl> 
<dt>Date::Manip::Interfaces</dt> 
<dd>A complete description of the functional interfaces available. NOTE: it is recommended that you use the OO interface wherever possible as the functional interfaces have some limitations.</dd>
</dl> <h3>A description of the functional interfaces:</h3>
<dl> 
<dt>Date::Manip::DM5</dt> 
<dd>The version 5 functional interface</dd> 
<dt>Date::Manip::DM6</dt> 
<dd>The version 6 functional interface</dd>
</dl> <h3>Objects and configuration</h3>
<p>An introduction to the Date::Manip classes used by the object-oriented interface and how to configure them:</p>
<dl> 
<dt>Date::Manip::Objects</dt> 
<dd>An overview of the various Date::Manip modules, and how to use them.</dd> 
<dt>Date::Manip::Config</dt> 
<dd>Information for configuring Date::Manip</dd>
</dl> <h3>Date::Manip object-oriented modules</h3>
<p>These are the modules for using the object-oriented interface.</p>
<dl> 
<dt>Date::Manip::Obj</dt> 
<dd>This is the base class. All other classes listed here inherit the methods defined in this class.</dd> 
<dt>Date::Manip::Base</dt> 
<dd>A module for doing low-level date operations.</dd> 
<dt>Date::Manip::TZ</dt> 
<dd>A module for working with time zones.</dd> 
<dt>Date::Manip::Date</dt> 
<dd>The module for working with dates.</dd> 
<dt>Date::Manip::Delta</dt> 
<dd>The module for working with deltas (amount of time).</dd> 
<dt>Date::Manip::Recur</dt> 
<dd>The module for working with recurrences (recurring dates).</dd>
</dl> <h3>Timezone information</h3>
<dl> 
<dt>Date::Manip::DM5abbrevs</dt> 
<dd>Time zone abbreviations used in the version 5 interface.</dd> 
<dt>Date::Manip::Zones</dt> 
<dd>Time zone data included in Date::Manip used in the version 6 interfaces.</dd>
</dl> <h3>Miscellaneous information:</h3>
<dl> 
<dt>Date::Manip::Calc</dt> 
<dd>Detailed information on how date calculations are done.</dd> 
<dt>Date::Manip::Holidays</dt> 
<dd>Information on defining and using holidays and events.</dd> 
<dt>Date::Manip::ConfigFile</dt> 
<dd>A sample config file.</dd> 
<dt>Date::Manip::Lang</dt> 
<dd>Information about the languages supported by Date::Manip and how to add a new language.</dd> 
<dt>Date::Manip::Lang::english</dt> 
 
<dt>Date::Manip::Lang::catalan</dt> 
 
<dt>Date::Manip::Lang::danish</dt> 
 
<dt>Date::Manip::Lang::dutch</dt> 
 
<dt>Date::Manip::Lang::finnish</dt> 
 
<dt>Date::Manip::Lang::french</dt> 
 
<dt>Date::Manip::Lang::german</dt> 
 
<dt>Date::Manip::Lang::italian</dt> 
 
<dt>Date::Manip::Lang::norwegian</dt> 
 
<dt>Date::Manip::Lang::polish</dt> 
 
<dt>Date::Manip::Lang::portugue</dt> 
 
<dt>Date::Manip::Lang::romanian</dt> 
 
<dt>Date::Manip::Lang::russian</dt> 
 
<dt>Date::Manip::Lang::spanish</dt> 
 
<dt>Date::Manip::Lang::swedish</dt> 
 
<dt>Date::Manip::Lang::turkish</dt> 
<dd>A description of the parseable words in each language currently supported by Date::Manip.</dd>
</dl> <h3>Information about the module and administrative things:</h3>
<dl> 
<dt>Date::Manip::Migration5to6</dt> 
<dd>Information on changes necessary to scripts when upgrading from 5.xx to 6.xx.</dd> 
<dt>Date::Manip::Changes5</dt> 
<dd>Change log for Date::Manip 5.xx</dd> 
<dt>Date::Manip::Changes5to6</dt> 
<dd>Differences between version 5.xx and 6.00 (including information on upgrading); this contains more details than the Migration5to6 document.</dd> 
<dt>Date::Manip::Changes6</dt> 
<dd>Change log for Date::Manip 6.xx</dd> 
<dt>Date::Manip::Misc</dt> 
<dd>Miscellaneous information about Date::Manip (who should use it; acknowledgments). <p>Since many other date/time modules exist, some of which may do the specific operation(s) you need faster, be sure to read &quot;SHOULD I USE DATE::MANIP&quot; in Date::Manip::Misc before deciding which of the Date and Time modules from CPAN is for you. However, if you want one module to do it all, Date::Manip is the one to use.</p> </dd> 
<dt>Date::Manip::History</dt> 
<dd>Musings on the history of Date::Manip written around it's 20th birthday.</dd> 
<dt>Date::Manip::Problems</dt> 
<dd>Common problems and instructions for reporting bugs.</dd> 
<dt>Date::Manip::Examples</dt> 
<dd>Examples of how to use Date::Manip.</dd>
</dl> <h2>LICENSE</h2>
<p>This script is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Sullivan Beck (sbeck@cpan.org)</p>
