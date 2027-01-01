---
title: "Date::Manip::Changes5(3)"
name: "date-manip-changes5"
section: "3"
letter: "d"
url: "/docs/linux/man/3-date-manip-changes5/"
description: "Date::Manip::Changes5 – changes in Date::Manip 5.xx"
---

<p>Date::Manip::Changes5 – changes in Date::Manip 5.xx</p> <h2>SYNOPSIS</h2>
<p>This describes the changes made to the Date::Manip module up to the time that 6.00 was released. Because 6.00 required a newer version of perl (5.10 or higher), the old version was maintained.</p><p>When Date::Manip 6.10 was released, both versions were bundled together (though how it was bundled changed when 6.14 was released).</p><p>This document describes all changes made to the old version of Date::Manip.</p><p>For the most part, Date::Manip has remained backward compatible at every release, but occasionally, a change is made which is backward incompatible. These are marked with an exclamation mark (!).</p><h2>VERSION 5.66 (Released with 6.51)</h2>
<dl> 
<dt>Fixed a bug in Date_ConvTZ</dt> 
<dd>Applied a patch supplied by Zhenyi Zhou which fixes a bug in Date_ConvTZ where passing in an empty string did not work.</dd>
</dl> <h2>VERSION 5.65 (Released with 6.37)</h2>
<p>As of December 2012, Version 5 of Date::Manip will no longer be modified. The 5.xx version was updated to 5.65 (but no changes were made), and this version is expected to be the final release in the 5.xx series.</p>
<p>The one exception is that if someone submits a patch that applies cleanly and causes zero failures in the test suite, I will consider adding it on a case-by-cast bases.</p>
<p>Please use Date::Manip 6.xx instead.</p> <h2>VERSION 5.64 (Released with 6.32)</h2>
<dl> 
<dt>Better handling of '0000' timezone</dt> 
<dd>Applied a patch supplied by Ed Avis that improves handling of the '0000' timezone..</dd>
</dl> <h2>VERSION 5.63 (Released with 6.26)</h2>
<dl> 
<dt>Fixed business mode calculation</dt> 
<dd>Applied a patch that I received some time ago to fix a business mode calculation. Steve Tempest</dd>
</dl> <h2>VERSION 5.62 (Released with 6.21)</h2>
<p>No changes</p> <h2>VERSION 5.61 (Released with 6.20)</h2>
<p>No changes</p> <h2>VERSION 5.60 (Released with 6.14)</h2>
<dl> 
<dt><b>Fully integrated with 6.xx</b></dt> 
<dd>As of Date::Manip 6.14, the 5.xx release is fully integrated into the distribution. Both will be installed automatically and you can switch between them (if you have a recent version of perl). This simplifies the package management process considerably. The downside is that Date::Manip 6.xx will be installed, even if you do not have a recent version of perl and cannot use it.</dd>
</dl> <h2>VERSION 5.59 (Released with 6.12)</h2>
<dl> 
<dt>Test fixes</dt> 
<dd>Fix tests to work better on windows.</dd>
</dl> <h2>VERSION 5.58 (Released with 6.11)</h2>
<dl> 
<dt>Test fixes</dt> 
<dd>Fixed a bug in some of the tests that were causing two tests to fail. JD <p>Explicitly set TZ in all tests to avoid some failures (it got left out of a few when it was bundled with 6.10).</p> </dd>
</dl> <h2>VERSION 5.57 (Released with 6.10)</h2>
<dl> 
<dt><b>(*) Combined 5.xx and 6.xx</b></dt> 
<dd>As of 6.10, Date-Manip-6.xx will contain both the Date::Manip 5.xx and 6.xx modules. If perl 5.10 or higher is available, the 6.xx version will be installed. For older versions of perl, the 5.xx version will be installed. <p>This will allow all of the automatic module tools to work correctly.</p> </dd> 
<dt>Bug fixes</dt> 
<dd>Fixed a bug where years earlier than 1000 AD failed in calculations. John</dd> 
<dt>Time zone fixes</dt> 
<dd>Improved time zone detection. Stepan Kasal</dd> 
<dt>Documentation fixes</dt> 
<dd>Minor improvements. Josef Kreulich</dd>
</dl> <h2>VERSION 5.56 (2010-02-24)</h2>
<dl> 
<dt>Bug fixes</dt> 
<dd>Date_PrevWorkDay and documentation fix. RT #17005 <p>I accidentally included a require 5.10 which made Date::Manip not work with earlier versions of perl. Nicholas Riley</p> </dd>
</dl> <h2>VERSION 5.55 (2010-02-22)</h2>
<dl> 
<dt><b>(*) Added time zone abbreviations</b></dt> 
<dd>Date::Manip 5.xx now includes all of the time zone abbreviations from version 6.xx (i.e. all of the abbreviations from the Olsen database).</dd> 
<dt>Documentation fixes</dt> 
<dd>Typo fix. ddascalescu</dd>
</dl> <h2>VERSION 5.54 (2008-05-09)</h2>
<dl> 
<dt>Released</dt> 

</dl> <h2>VERSION 5.53 (DEVELOPMENT)</h2>
<dl> 
<dt>Bug fixes</dt> 
<dd>Fix so it won't fail with &quot;Too early to specify a build action&quot;</dd> 
<dt>CPANTS changes</dt> 
<dd>Final changes to meet requirements on http://cpants.perl.org/</dd>
</dl> <h2>VERSION 5.52 (2008-05-08)</h2>
<dl> 
<dt>Released</dt> 

</dl> <h2>VERSION 5.51 (DEVELOPMENT)</h2>
<dl> 
<dt>Bug fixes</dt> 
<dd>Fixed bug where the wrong version was in Build.PL</dd> 
<dt>CPANTS changes</dt> 
<dd>Additional changes to meet requirements on http://cpants.perl.org/</dd>
</dl> <h2>VERSION 5.50 (2008-05-05)</h2>
<dl> 
<dt>Released</dt> 

</dl> <h2>VERSION 5.49 (DEVELOPMENT)</h2>
<dl> 
<dt>New features</dt> 
<dd>Added &quot;ereyesterday&quot;. Ed Avis</dd> 
<dt>Time zone fixes</dt> 
<dd>Added time zones. Damyan Ivanov, Ernesto Hernandez-Novich, Gregor Herrmann, Nicholas Riley, Enrique Verdes, Alexander Litvinov</dd> 
<dt>Documentation fixes</dt> 
<dd>Corrected typo in %G and %L format descriptions. Troy A. Bollinger</dd> 
<dt>CPANTS changes</dt> 
<dd>Added Build.PL and several other things to meet requirements on http://cpants.perl.org/</dd>
</dl> <h2>VERSION 5.48 (2007-11-27)</h2>
<dl> 
<dt>Released</dt> 

</dl> <h2>VERSION 5.47 (DEVELOPMENT)</h2>
<dl> 
<dt>Bug fixes</dt> 
<dd>Fixed the version number. John R. Daily <p>Fixed a warning when the date command not present. Daniel Hahler</p> <p>Fixed a bug where recurrences of the form 0:1*, 0:0:1*, etc., incorrectly required a base date. Gerry Lawrence</p> <p>Fixed a bug where &quot;substring&quot; was used instead of &quot;substr&quot;.</p> </dd> 
<dt>Time zone fixes</dt> 
<dd>Fixed a problem in the WEST time zone. Cristina Nunes <p>Added time zone. Kimmo R. M. Hovi</p> </dd> 
<dt>Documentation fixes</dt> 
<dd>Revised some of the documentation about Y2K (given that it's in the past) and the 2007 US daylight saving time rule changes.</dd>
</dl> <h2>VERSION 5.46 (2007-02-21)</h2>
<dl> 
<dt>Released</dt> 

</dl> <h2>VERSION 5.45 (DEVELOPMENT)</h2>
<dl> 
<dt>New features</dt> 
<dd>Added &quot;overmorrow&quot;. Ed Avis</dd> 
<dt>Bug fixes</dt> 
<dd>Fixed bug in parsing ISO 8601 dates. Paul Schinder <p>Fixed a bug in UnixDate for years before 1000 AD. Joaquin Ferrero</p> <p>Fixed a bug where &quot;today&quot; wasn't case insensitive. Pedro Rodrigues</p> <p>Fixed a bug where business/approximate mode wasn't correctly used in DateCalc. Mark T. Kennedy</p> <p>Bug in DateCalc where you couldn't pass undef as the errref. Alex Howansky</p> <p>Bug where cygwin wasn't using the date command. Rafael Kitover</p> </dd> 
<dt>Time zone fixes</dt> 
<dd>New time zones. Khairil Yusof, Andy Spiegel, Ernesto Rapetti <p>New time zones. Robin Norwood</p> <p>Fixed Russian time zones. Yuri Kovalenko</p> </dd> 
<dt>Language fixes</dt> 
<dd>Language fix for Danish. Claus Rasmussen <p>Language fix for German. Andreas Dembach</p> </dd> 
<dt>Documentation fixes</dt> 
<dd>Minor documentation improvement. Caminati Carlo <p>Lots of spelling fixes. Asaf Bartov</p> </dd>
</dl> <h2>VERSION 5.44 (2005-06-02)</h2>
<dl> 
<dt>Released</dt> 

</dl> <h2>VERSION 5.43 (DEVELOPMENT)</h2>
<dl> 
<dt><b>(!) (*) Recurrences revisited</b></dt> 
<dd>The behavior of some elements of recurrences changed. These included making the week element (N) refer to the Nth occurrence of a day of the week in the week, month, or year. It is now possible to look at the 3rd Friday of every month for example. <p>Y-0-WOY-DOW now refers to the WOY'th occurrence of DOW instead of the ISO 8601 date Y-W(WOY)-DOY. Also, changed Y-0-WOY-0 to refer to the WOY'th occurrence of FirstDay, and got rid of the MW and MD flags. Many other similar changes.</p> </dd> 
<dt><b>(!) Changed </b><b>%x</b><b> format in UnixDate</b></dt> 
<dd>The %x format used to be equivalent to %D (%m/%d/%y), but it has been modified to use the DateFormat config variable, so it may return %d/%m/%y if a non-US DateFormat is specified.</dd> 
<dt>New features</dt> 
<dd>Added TodayIsMidnight. Reuben Thomas <p>Added &quot;approx&quot; mode to Delta_Format and reversed change to default Delta_Format behavior to the one from version 5.40. Based on discussion with Adam Spiers.</p> <p>Added %O UnixDate format. Martin Thurn</p> </dd> 
<dt>Bug fixes</dt> 
<dd>Fixed a bug is ParseRecur where values passed in were no overriding old values in the recurrence. Scott Barker (reported to the Debian bugs list). <p>Fix for a potential problem in the &quot;0000&quot; time zone. Ed Avis</p> <p>Changed taint check to be the one in <b><a href="/docs/linux/man/1-perlsec/">perlsec</a></b>(1). Max Kalika</p> <p>Minor fix so DateInit(&quot;VAR=&quot;) will work. Thomas Bohme</p> <p>Fixed a bug where business mode was kept operative even after the calculation was over. Emiliano Bruni</p> <p>Minor change to run under cygwin. Niel Markwick</p> <p>Minor VMS fix. Martin P.J. Zinser</p> <p>Small fix to taint checking. David Worenklein</p> <p>Fixed a problem where deltas were getting misinterpreted as dates. <br/> Harry Zhu</p> <p>Fixed a bug in ParseRecur where &quot;last day of every March&quot; couldn't be done. Andras Karacsony</p> <p>Fixed a bug in business mode calculations. Tracy L Sanders</p> <p>Sorted all events and dates returned by Events_List. This fixes problems with tests on some versions of perl. Tulan</p> <p>Modified %x UnixDate format to use DateFormat config variable. Matt Lyons</p> </dd> 
<dt>Time zone fixes</dt> 
<dd>Fixed a problem with single character military time zones (T and W) conflicting with ISO 8601 T and W dates. Hugo Cornelis <p>Small correction to Brazil time zones. John McDonald</p> <p>Added time zones. Michael Wood-Vasey, Don Robertson, Michael D. Setzer II, Andres Tarallo</p> </dd> 
<dt>Language fixes</dt> 
<dd>Fixed German translations. Oliver Scheit <p>Minor corrections to Italian. Nicola Pedrozzi</p> <p>Added the language Catalan. Xavi Drudis</p> </dd> 
<dt>Documentation fixes</dt> 
<dd>Minor doc fixes Reuben Thomas, Ed Avis, Thomas Winzig <p>Clarified documentation on %W/%G/%U/%L formats. Joel Savignon</p> </dd>
</dl> <h2>VERSION 5.42a 2003-07-03</h2>
<dl> 
<dt>Test fixes</dt> 
<dd>A quick fix to replace a faulty test.</dd>
</dl> <h2>VERSION 5.42 (2003-07-02)</h2>
<dl> 
<dt>Released</dt> 
<dd>Number changed to distinguish between the development release (5.41) and the official release.</dd>
</dl> <h2>VERSION 5.41 (DEVELOPMENT)</h2>
<p>As of 5.41, odd numbered releases are development (and appear only on my page). Even number releases are official releases submitted to CPAN.</p>
<dl> 
<dt><b>(!) Changed path separator for VMS</b></dt> 
<dd>Since &quot;:&quot; is used in some VMS paths, it should not have been used as the path separator. It has been changed to a newline (&quot;\n&quot;) character.</dd> 
<dt><b>(!) Delta_Format behavior changed</b></dt> 
<dd>The entire delta is exact if no month component is present (previously, no year or month component could be present). Due to discussion with Tim Turner.</dd> 
<dt>Bug fixes</dt> 
<dd>Small patch for OpenVMS. Martin P.J. Zinser <p>Minor enhancement to ParseRecur. Randy Harmon</p> <p>Fixed a bug involving business deltas with negative hours. Ludovic Dubost</p> <p>Added some support for NetWare. Chris Shields</p> <p>Applied some robustness patches. Ed Avis</p> <p>Fixed a bug with years &lt;1000. Jonathan Callahan</p> <p>Patch to make Manip.pm -Mstrict clean and better VMS support. Peter Prymmer</p> <p>Fixed a bug in &quot;1st Saturday of 2005&quot; format. Maurice Aubrey</p> <p>Taint check insecure $ENV{PATH} fix. Ed Avis</p> <p>Patch to allow deltas of the form &quot;+ -1 day&quot; to work. Ed Avis</p> <p>Removed ampersands from function calls in documentation to fit new perl coding standards. Bill Pollock</p> <p>Fixed a bug where spaces in a date caused problems in German (due to the number 1st, 2nd, etc. being 1., 2., etc.). Erik Roderwald</p> </dd> 
<dt>Time zone fixes</dt> 
<dd>Minor bug fix where /etc/time zone not correctly read. Jacek Nowacki <p>Made the UnixDate %Z format work with numeric time zones. Michael Isard</p> <p>Fixed bug where -HH:MM and +HH:MM were not being accepted as valid time zones. Hank Barta</p> <p>Fixed a bug where time zones -HH:MM weren't handled in ISO 8601 dates. Ed Avis</p> <p>Added some help for VMS time zones. Don Slutz</p> <p>Added some checking to the time zone determination. Ed Avis</p> <p>Added time zones. David Coppit, Daniel Serodio, Fabian Mandelbaum, Raul Dias, Pedro Melo CUNHA, Roman Y Malakhov, David Whiting, Khaled Mostaguir, Jason King</p> </dd> 
<dt>Language fixes</dt> 
<dd><b>(*) Replaced all non-ASCII characters with hex representations to avoid</b> <b>the malformed UTF-8 character warnings. Ed Avis</b> <p>Added Russian translation. Dapi</p> <p>Additions to Dutch translation. Willem</p> <p>Patch to French support. Patrick Turmel</p> <p>Added Tues/Thur abbreviations. Martin Thurn</p> <p>Added Turkish. Giray</p> <p>Added Danish. Jesper Dalberg <br/> A patch for Danish was send by Jorgen Norgaard previously, and <br/> I somehow overlooked it. I apologize for that.</p> </dd> 
<dt>Test fixes</dt> 
<dd>Added runtests.bat contributed by Lon Amick</dd> 
<dt>Documentation fixes</dt> 
<dd>Minor doc fix. Jeremy Tietsort <p>Fixed spelling of Veteran's day. Dirk Eddelbuettel</p> <p>Documentation improvements. James Olsen</p> </dd>
</dl> <h2>VERSION 5.40 (2001-06-07)</h2>
<dl> 
<dt>New features</dt> 
<dd>Added support for negative values is &quot;epoch SECS&quot; type dates. Larry Warner <p>Added NWD/PWD/DWD flags to ParseRecur. Peter Wyngaard</p> </dd> 
<dt>Bug fixes</dt> 
<dd>Fixed a warning. Edward Avis <p>Fixed a bug where the date wasn't rolling over when parsing dates containing only times. James L. Gordon</p> <p>Fixed a bug where some times were defaulting to the current time instead of 00:00:00. Edward Avis</p> <p>Fixed a bug in Date_NthDayOfYear with decimal days. Olga Polyakov</p> <p>Fixed a bug where ParseDateDelta returned a delta if nothing was passed in. Jim Hranicky</p> <p>Fixed a bug where noon was case sensitive. Bion Pohl</p> <p>Fixed a bug where dateTtime wasn't parsed. Jeremy Brinkley</p> <p>Fixed a bug in holiday parsing involving recurrences. Jerry Wilcox</p> <p>Fixed a bug where an invalid date passed to Date_IsWorkDay produced an error message. Mark Rejhon</p> <p>Fixed a bug where EraseHolidays wasn't taking affect correctly. Chateauvieux Martial</p> <p>Fixed a bug where the list produced by Date_Init couldn't be passed back in to Date_Init. James Elson</p> </dd> 
<dt>Time zone fixes</dt> 
<dd>Added `date +%Z` support in Date_TimeZone. Mike Bristow <p>Fixed a warning if the time zone is supplied as a +HHMM format. Viola Mauro</p> <p>Fixed South African time zone. David Sieborger</p> </dd> 
<dt>Documentation fixes</dt> 
<dd>Added an example. Philip Jones</dd>
</dl> <h2>VERSION 5.39 (2000-06-27)</h2>
<dl> 
<dt>Bug fixes</dt> 
<dd>`date` uses the user's path unless taint checking is on. <p>@::DatePath used instead of @Date::Manip::DatePath incorrectly. Fixed by John Labovitz.</p> <p>Fixed a bug where times such as &quot;5 seconds ago&quot; were not changing over time. Matthew R. Sheahan</p> </dd> 
<dt>Time zone fixes</dt> 
<dd>Added /etc/time zone support to &amp;Date_TimeZone. Dirk Eddelbuettel <p>Added time zones. Dirk Eddelbuettel, Eli Selinger</p> </dd>
</dl> <h2>VERSION 5.38 (2000-05-23)</h2>
<dl> 
<dt><b>(*) Added Events</b></dt> 
<dd>Added Events section to config file and Events_List routine. Prompted by Greg Schiedler and paid for by Alan Cezar.</dd> 
<dt><b>(!) Removed Date_DaysSince999</b></dt> 
<dd>The Date_DaysSince999 function (deprecated in 5.35) has been removed.</dd> 
<dt>New features</dt> 
<dd>Added support for ISO8601 dates of the format dateTtime. Jason Pierce <p>Got rid of the &quot;use Cwd&quot; and ENV{PATH} lines which means no more taint problems.</p> </dd> 
<dt>Bug fixes</dt> 
<dd>Fixed &quot;dofw&quot; format to return the day of the current week as documented instead of next week. Dennis Ingram <p>Fixed a bug where dates in years 1900, 1800, etc. (but not 2000 or other 400th years) were off by one day in DayOfWeek. Noble Thomas</p> <p>Fixed a bug in ParseRecur (2-digit years not treated correctly). Brian Rectanus</p> </dd> 
<dt>Time zone fixes</dt> 
<dd>Added time zones. Nelson Ferreira, David Harper</dd> 
<dt>Documentation fixes</dt> 
<dd>Fixed some typos. Thanks to Alex Kapranoff <p>Typo fixed. Jim Hranicky</p> </dd>
</dl> <h2>VERSION 5.37 (2000-02-14)</h2>
<dl> 
<dt>Bug fixes</dt> 
<dd>Set ENV{PATH} to help with taint checking. Joe Lipson <p>Fixed a serious bug where HH:24:00 was broken due to support from 24:00:00. Scott Egashira</p> </dd> 
<dt>Time zone fixes</dt> 
<dd>Fixed the sign on the military time zones. John Scott</dd>
</dl> <h2>VERSION 5.36 (2000-01-21)</h2>
<dl> 
<dt>New features</dt> 
<dd>Added support for 24:00:00 to ParseDate. William H Asquith</dd> 
<dt>Bug fixes</dt> 
<dd>Fixed a bug in ParseRecur. Lewis Tsao <p>Fixed a bug is UnixDate (%l format). Jon Hedley</p> <p>Fixed a bug in Date_GetNext/Prev. Christoph Haas</p> <p>Fixed a bug in Date_IsHoliday. Report and patch by Rolf Beutner</p> <p>Fixed a bug in UnixDate. Patch by Kurtis D. Rader</p> <p>Rewrote IsInt routine based on discussion with Sean Hunter (approximately 30% faster on a SPARC).</p> </dd> 
<dt>Time zone fixes</dt> 
<dd>Added time zone. Paul Arzul</dd> 
<dt>Documentation fixes</dt> 
<dd>Fixed a documentation problem with Date_ConvTZ. Diab Jerius</dd>
</dl> <h2>VERSION 5.35 (1999-07-06)</h2>
<dl> 
<dt><b>(!) Deprecated Date_DaysSince999</b></dt> 
<dd>In fixing support for the years 0001-0999, I rewrote Date_DaysSince999 to be Date_DaysSince1BC. The Date_DaysSince999 function will be removed.</dd> 
<dt><b>(*) (!) Added PathSep variable</b></dt> 
<dd>In order to better support Win32 platforms, I added the PathSep config variable. This will allow the use of paths such as &quot;c:\date&quot; on Win32 platforms. Old config files on Win32 platforms (which were not working correctly in many cases) may not work if they contain path information to the personal config file.</dd> 
<dt><b>(*) Recurrences now support flags</b></dt> 
<dd>Flags for modifying recurrence dates are now supported.</dd> 
<dt><b>(*) Improved holiday support considerably</b></dt> 
<dd>Added support for recurrences and one-year-only holidays (the latter requested first by Vishal Bhatia.</dd> 
<dt><b>(*) Date_Init improved</b></dt> 
<dd>Date_Init can now return a list of config variables if called in array context. Based on a suggestion by Matt Tuttle.</dd> 
<dt>New features</dt> 
<dd>Modified Date_GetPrev/Date_GetNext to take $curr=2. <p>Now parses the Apache log file format &quot;dd/mmm/yyyy:hh:mm:ss (time zone)&quot;. Mark Ferguson</p> <p>Added OS/2 support. Michael B. Babakov</p> <p>Added Date_IsHoliday routine. Joe Pepin</p> <p>Added recurrence support for Easter (first suggested by Abigail).</p> </dd> 
<dt>Bug fixes</dt> 
<dd>Made &quot;epoch&quot; not case sensitive and fixed a bug where it would fail in some languages. Caught because of Iosif's thorough Romanian test file. <p>Fixed a problem where &quot;in 5 days/weeks/months&quot; sometimes wouldn't get correctly parsed in other languages. Caught because of Iosif's thorough Romanian test file.</p> <p>Fixed a weakness in ParseDateDelta brought out by the Romanian delta test file.</p> <p>Fixed a bug causing warnings in the beta version of perl. Patch by Paul Johnson.</p> <p>Fixed support for years 0000-0999. Requested by Chris Vaughan</p> <p>Several recurrence bug fixes.</p> <p>Put all the my'ed global variables in a couple hashes to clean up the namespace and to make a few future enhancements easier to do.</p> <p>Fixed a bug where business weeks weren't being used correctly. Qian Miao</p> <p>Fixed a serious typo in the DaysSince1BC routine. Qian Miao</p> <p>Fixed Veteran's day, added Good Friday (off by default). Peter Chen</p> <p>Cleaned up holiday variables and re-did holiday routines.</p> </dd> 
<dt>Time zone fixes</dt> 
<dd>Added time zones. Oded Cohen</dd> 
<dt>Language fixes</dt> 
<dd>Added Romanian support (including 2 test files). Iosif Fettich <p>Corrected Swedish translations. Danne Solli</p> <p>Some fixes to German translations. Peter Ehrenberg</p> <p>Added Italian. Nicola Pedrozzi</p> </dd> 
<dt>Test fixes</dt> 
<dd>Added recurrence test suite</dd> 
<dt>Documentation fixes</dt> 
<dd>Several documentation updates. <p>New recurrence documentation.</p> </dd>
</dl> <h2>VERSION 5.34 (1999-04-13)</h2>
<dl> 
<dt><b>(!) (*) All Date::Manip variables are no longer accessible</b></dt> 
<dd>Previously, Date::Manip variables were declared using a full package name. Now, they are declared with the <b>my()</b> function. This means that internal variables are no longer accessible outside of the module. Based on suggestion by Tom Christiansen</dd> 
<dt><b>(!) Week interpretation in business mode deltas</b></dt> 
<dd>A business mode delta containing a week value used to be treated as 7 days. A much more likely interpretation of a week is Monday to Monday, regardless of holidays, so this is now the behavior.</dd> 
<dt><b>(!) </b><b>%z</b><b> UnixDate format</b></dt> 
<dd>The %z UnixDate format used to return the time zone abbreviation. It now returns it as a GMT offset (i.e. -0500). %Z still returns the time zone abbreviation. Suggested by Tuc.</dd> 
<dt><b>(!) Formats &quot;22nd Sunday&quot; returns the intuitive value</b></dt> 
<dd>The date &quot;22nd Sunday&quot; used to return the Sunday of the 22nd week of the year (which could be the 21st, 22nd, or 23rd Sunday of the year depending on how weeks were defined). Now, it returns the 22nd Sunday of the year regardless.</dd> 
<dt><b>(!) Separator in DD/YYmmm and mmmDD/YY formats no longer optional</b></dt> 
<dd>Previously, the date &quot;Dec1065&quot; would return Dec 10, 1965. After adding the YYYYmmm and mmmYYYY formats, this was no longer possible. The separator between DD and YY is no longer optional, so  <pre>   Dec1065     returns December 1, 1065
   Dec10/65    returns December 10, 1965
    </pre> </dd> 
<dt><b>(*) Date_Cmp added</b></dt> 
<dd>In one of the next versions of Date::Manip, the internal format of the date will change to include time zone information. All date comparisons should be made using Date_Cmp (which currently does nothing more than call the Perl &quot;cmp&quot; command, but which will important when comparing dates that include the time zone). <p>Added now in response to a question by Al Sorrell (I should have added it earlier).</p> </dd> 
<dt>New features</dt> 
<dd>Added exact business mode. Ian Duplisse <p>Added &quot;mmmYYYY&quot; and &quot;YYYYmmm&quot; formats. As a result, &quot;DDYYmmm&quot; and &quot;mmmDDYY&quot; formats changed to &quot;DD/YYmmm&quot; and &quot;mmmDD/YY&quot; as described above. David Twomey</p> </dd> 
<dt>Bug fixes</dt> 
<dd>Fixed a bug where a date passed in as an array wasn't getting the date removed from the array. Rick Wise <p>Added tests for MPE/iX OS. John Testa</p> <p>Fixed a bug where WorkDayBeg=8:00 went into an infinite loop. Mark Martinec</p> <p>Changed a business week to be the same as an exact week. Abigail</p> <p>Fixed a bug where &quot;Sunday week 0&quot; didn't work (only affected week 0) Gerald Rinske</p> <p>Minor bug (my variable declared twice). Paul J. Schinder</p> <p>Fixed a bug where &quot;epoch SECONDS&quot; was getting parsed wrong (for SECONDS which could be interpreted as an ISO-8601 date). N. Thomas</p> <p>Fixed a problem where init files were not being read. Mike Reetz</p> </dd> 
<dt>Time zone fixes</dt> 
<dd>At the request of the UN, I added the SAT time zone. :-) Howard Hendler <p>Fixed a bug where time zones were converted multiple times if ConvTZ was set and DateCalc called. Steven Hartland</p> </dd> 
<dt>Language fixes</dt> 
<dd>Added Portuguese. Rui Pedro da Silva Leite Pereira</dd> 
<dt>Documentation fixes</dt> 
<dd>A number of typos fixed. Ron Pero</dd>
</dl> <h2>VERSION 5.33 (1998-08-20)</h2>
<dl> 
<dt>Bug fixes</dt> 
<dd>Fixed a bug where &quot;1 month ago&quot; was no longer working (and added it to the test cases). This broke when I fixed the &quot;-1second&quot; bug in the previous version. A result of this is that a number of &quot;deltas&quot; can be parsed as dates (i.e. &amp;ParseDate(&quot;1 hour 20 minutes ago&quot;) is equivalent to &amp;DateCalc(&quot;now&quot;,&quot;1 hour 20 minutes ago&quot;)). Only text deltas can be used in this way (i.e. &amp;ParseDate(&quot;-0:0:0:0:1:20:0&quot;) will not work).</dd> 
<dt>Language fixes</dt> 
<dd>Added Spanish support. Bautista Jasso Javier</dd>
</dl> <h2>VERSION 5.32 (1998-08-17)</h2>
<dl> 
<dt><b>(!) Date_Init arguments</b></dt> 
<dd>The old style Date_Init arguments that were deprecated in version 5.07 have been removed.</dd> 
<dt><b>(!) (*) DateManip.cnf change</b></dt> 
<dd>Changed .DateManip.cnf to Manip.cnf (to get rid of problems on OS's that insist on 8.3 filenames) for all non-Unix platforms (Windows, VMS, Mac). For all Unix platforms, it's still .DateManip.cnf . It will only look in the user's home directory on VMS and Unix.</dd> 
<dt>New features</dt> 
<dd>Added &quot;in N days&quot; and &quot;N days ago&quot; formats. Tony Bowden. <p>Added cYYYY format to YYtoYYYY variable. Mark Rejhon.</p> <p>Added 2 days/weeks/months later in both ParseDate and ParseDelta (for Dutch support). Abigail.</p> <p>Added &quot;Y:M:0*-DOM:0:0:0&quot; to ParseRecur. Jeff Yoak.</p> </dd> 
<dt>Bug fixes</dt> 
<dd>Fixed a bug where the deltas could be off by up to a couple minutes in some rare cases. Herman Horsten. <p>Fixed an &quot;uninitialized symbol&quot; warning. Mark D. Anderson.</p> <p>Fixed a bug where holidays weren't erased. Jonathan Wright.</p> <p>Applied a bug fix from Joe Chapman where the %W/%U UnixDate formats were frequently wrong.</p> <p>Several minor fixes and improvements. Abigail.</p> <p>Added some VMS support. Charles Lane.</p> <p>Fixed a bug which caused a test to fail on some systems. Charles Lane.</p> <p>Fixed a bug where &quot;-1second&quot; was treated as a date rather than a delta in DateCalc. Kenneth Ingham</p> <p>Added a bit to the Makefile.PL (as it was distributed in the Win32 Perl Resource Kit). Murray Nesbitt</p> </dd> 
<dt>Time zone fixes</dt> 
<dd>Allowed time zones of the format STD-#DST-#. Peter Gordon. <p>Added time zone support for &quot;+0500 (EST)&quot;. Tom Christiansen.</p> <p>Restricted time zones parsing to 0000-2359 instead of 0000-9999. Frank Cusack</p> <p>Added time zones. W. Phillip Moore, Michael Smith, Samuli Karkkainen</p> </dd> 
<dt>Language fixes</dt> 
<dd>Added Polish support. Ian Wojtowicz. <p>Added Dutch support. Abigail.</p> <p>Added A.M. and P.M. parsing (not just AM and PM). William W. Arnold.</p> <p>Fixed a German initialization problem. Thomas Horster-Moller and Christian Reithmaier</p> </dd> 
<dt>Documentation fixes</dt> 
<dd>Documentation fix. Peter Gordon. <p>Minor documentation changes. Yamamoto Hiroshi.</p> <p>Added info about the RCS problem. Supplied by Kipp E. Howard.</p> </dd>
</dl> <h2>VERSION 5.31 (1998-04-08)</h2>
<dl> 
<dt>New features</dt> 
<dd>Added &quot;epoch SECS&quot; format to ParseDateString. Thanks to: Joshua M. Burgin. <p>Added a patch by Blair Zajac to make Date_NthDayOfYear work with decimal days.</p> </dd> 
<dt>Bug fixes</dt> 
<dd>Fixed a bug in ParseDateDelta (seems to appear only in 5.005 pre-releases). Found by Larry W. Virden. <p>Missed one form in ParseDate. Noted by Tuc.</p> <p>Fixed a bug where &quot;15:00:00&quot; couldn't be parsed. Michael Pizolato.</p> <p>Split Manip.pm. New files are HISTORY, TODO, Manip.pod.</p> <p>Fixed a bug in ParseDateDelta. Antonio Rosella.</p> <p>Removed the only occurrence of $&amp; (which may speed some things up). Fix by Ken Williams. First suggested by Abigail.</p> <p>Fixed an overflow bug in doing date calculations with 2 dates more than 70 years apart. Fix by Vishal Bhatia.</p> <p>Fixed a bug where &quot;5:00pm&quot; wasn't always parsed correctly. Thanks to Jim Trocki.</p> <p>Fixed a bug in UnixDate (it wouldn't return the correct string for a format who's last character was '0') noted by Ramin V.</p> </dd> 
<dt>Time zone fixes</dt> 
<dd>Relaxed some restrictions on time zones so ISO-8601 dates can use non-ISO-8601 time zones. Noted by John Chambers. <p>Fixed a bug in converting time zones with a minutes field (+1030). Found by Paul O.</p> </dd> 
<dt>Language fixes</dt> 
<dd>Some fixes to the French translations by Emmanuel Bataille. <p>Added German support. Thanks to Andreas C. Poszvek.</p> </dd> 
<dt>Documentation fixes</dt> 
<dd>Minor documentation fixes. Will Linden. <p>Fixed a documentation problem with Date_GetPrev. It was still 0-6 instead of 1-7. Thanks to Robert Klep.</p> </dd>
</dl> <h2>VERSION 5.30 (1998-01-21)</h2>
<dl> 
<dt><b>(!) (*) Delta format changed</b></dt> 
<dd>A week field has been added to the internal format of the delta. It now reads &quot;Y:M:W:D:H:MN:S&quot; instead of &quot;Y:M:D:H:MN:S&quot;.</dd> 
<dt><b>(*) Now handles recurring events</b></dt> 
<dd>Added ParseRecur. First suggested by Chris Jackson.</dd> 
<dt>New features</dt> 
<dd>All routines can now take either a 2- or 4-digit year. <p>Added Delta_Format. First suggested by Alan Burlison.</p> <p>Added Date_SetDateField. Thanks to Martin Thurn.</p> </dd> 
<dt>Bug fixes</dt> 
<dd>Made the $err argument to DateCalc optional. <p>Changed the name of several of the library routines (not the callable ones) to standardize naming.</p> </dd>
</dl> <h2>VERSION 5.21 (1998-01-15)</h2>
<dl> 
<dt><b>(!) Long running processes may give incorrect time zone</b></dt> 
<dd>A process that runs during a time zone change (Daylight Saving Time specifically) may report the wrong time zone. See the UpdateCurrTZ variable for more information.</dd> 
<dt><b>(!) UnixDate &quot;%J&quot;, &quot;%W&quot;, and &quot;%U&quot; formats fixed</b></dt> 
<dd>The %J, %W, and %U will no longer report a week 0 or a week 53 if it should really be week 1 of the following year. They now report the correct week number according to ISO 8601.</dd> 
<dt>New features</dt> 
<dd>Added YYtoYYYY variable. Suggested by Michel van der List. <p>Added the UpdateCurrTZ variable to increase speed at the cost of being wrong on the time zone.</p> <p>Added British date formats. Thanks to Piran Montford. <br/> Monday week <br/> today week <br/> as well as some US formats <br/> in 2 months <br/> next month</p> <p>Time can now be written 5pm. Piran Montford.</p> <p>Added the TomorrowFirst variable and Date_NearestWorkDay function.</p> <p>Added UnixDate formats %G and %L to correctly handle the year. Thanks to Samuli Karkkainen.</p> <p>Added ForceDate variable. Based on a suggestion by Christian Campbell.</p> </dd> 
<dt>Bug fixes</dt> 
<dd>Now passes Taint checks. Thanks to Mike Fuhr, Ron E. Nelson, and Jason L Tibbitts III. <p>Put everything in a &quot;use integer&quot; pragma.</p> <p>Added a missing space in the %g UnixDate format. Thanks to Mike Booth.</p> <p>Removed all mandatory call to Date_Init (only called when current time is required). Significantly faster.</p> <p>Fixed a bug in Date_ConvTZ. Thanks to Patrick K Malone.</p> <p>Fixed a bug in Date_IsWorkDay.</p> </dd> 
<dt>Time zone fixes</dt> 
<dd>Fixed some Australian time zones. Kim Davies.</dd> 
<dt>Language fixes</dt> 
<dd>Cleaned up multi-lingual initialization and added the IntCharSet variable. <p>Improved French translations. Thanks to Emmanuel Bataille.</p> <p>Added &quot;Sept&quot; as a recognized abbreviation. Thanks to Martin Thurn.</p> <p>Typo in the French initialization. Thanks to Michel Minsoul.</p> </dd> 
<dt>Test fixes</dt> 
<dd>Fixed the tests to not fail in 1998.</dd> 
<dt>Documentation fixes</dt> 
<dd>Documented how to get around Micro$oft problem. Based on a mail by Patrick Stepp.</dd>
</dl> <h2>VERSION 5.20 (1997-10-12)</h2>
<dl> 
<dt><b>(*) ISO 8601 support</b></dt> 
<dd>ISO 8601 dates are now parsed. This resulted in several other changes specified below.</dd> 
<dt><b>(!) (*) ParseDate formats removed</b></dt> 
<dd>As a result of ISO 8601 support, some formats which previously worked may no longer be parsed since they conflict with an ISO 8601 format. These include MM-DD-YY (conflicts with YY-MM-DD) and YYMMDD (conflicts with YYYYMM). MM/DD/YY still works, so the first form can be kept easily by changing &quot;-&quot; to &quot;/&quot;. YYMMDD can be changed to YY-MM-DD before being parsed. Whenever parsing dates using dashes as separators, they will be treated as ISO 8601 dates. You can get around this by converting all dashes to slashes.</dd> 
<dt><b>(!) (*) Week day numbering</b></dt> 
<dd>The day numbering was changed from 0-6 (Sun-Sat) to 1-7 (Mon-Sun) to be ISO 8601 compatible. Weeks start on Monday (though this can be overridden using the FirstDay config variable) and the 1st week of the year contains Jan 4 (though it can be forced to contain Jan 1 with the Jan1Week1 config variable).</dd> 
<dt>New features</dt> 
<dd>Several new parsing formats added, including: <br/> &quot;Friday&quot; suggested by Rob Perelman <br/> &quot;12th&quot; suggested by Rob Perelman <br/> &quot;last day of MONTH&quot; suggested by Chadd Westhoff <p>Added ParseDateString for speed (and simplicity for modifying ParseDate)</p> <p>Added %J and %K formats to UnixDate.</p> <p>Added Date_DaysInMonth.</p> </dd> 
<dt>Bug fixes</dt> 
<dd>Reorganized ParseDate more efficiently. <p>Fixed some incorrect uses of $in instead of $future in ParseDate. Thanks to Erik Corry.</p> <p>Added some speedups (more to come).</p> </dd> 
<dt>Test fixes</dt> 
<dd>Cleaned up testing mechanism a bit and added tests for ISO 8601 formats.</dd>
</dl> <h2>VERSION 5.11 (1997-08-07)</h2>
<p>Version 5.11 was never released to CPAN.</p>
<dl> 
<dt>Bug fixes</dt> 
<dd>Added one more check for NT perl. Thanks to Rodney Haywood. <p>Added some comments to help me keep my personal libraries up-to-date with respect to Date::Manip and vice-versa.</p> <p>Fixed a bug which showed up in French dates (though it could happen in other languages as well). Thanks to Georges Martin.</p> <p>Fixed a bug in DateCalc. Thanks to Thomas Winzig.</p> <p>Removed the &quot;eval&quot; statement from CheckFilePath which causes a suid c wrapper program to die when it calls a Date::Manip script. Thanks to Hank Hughes.</p> <p>Fixed a bug in business mode calculations. Thanks to Sterling Swartwout.</p> <p>Fixed a bug in which &quot;1997023100:00:00&quot; was accepted as valid. Thanks to Doug Emerald.</p> <p>Fixed a bug in which ConvTZ was not used correctly in ParseDate. Re-did portions of Date_ConvTZ. Thanks to Vivek Khera.</p> <p>Fixed a bug in business mode calculations. Thanks to Ian Duplisse.</p> <p>Added $^X check for Win95 perl. Thanks to Walter Soldierer.</p> <p>Missed one call to NormalizeDelta so the output was wrong. Thanks to Brad A. Buikema.</p> </dd> 
<dt>Time zone fixes</dt> 
<dd>Added time zones. Paul Gillingwater, Rosella Antonio, Kang Taewook</dd>
</dl> <h2>VERSION 5.10 (1997-03-19)</h2>
<dl> 
<dt>Bug fixes</dt> 
<dd>Cleaned up In, At, and On regexps. <p>Added 2 checks for MSWin32 (date command and getpw* didn't work). Thanks to Alan Humphrey.</p> <p>Fixed two bugs in the DateCalc routines. Pointed out by Kevin Baker.</p> <p>Added a check for Windows_95. Thanks to Charlie W.</p> <p>Cleaned up checks for MacOS and Microsoft OS's. Hopefully I'm catching everything. Thanks to Charlie Wu for one more check.</p> <p>Fixed a typo which broke Time%Date (Date=dd%mmm%yy) format. Thanks to Timothy Kimball.</p> </dd> 
<dt>Time zone fixes</dt> 
<dd>Fixed some problems with how &quot;US/Eastern&quot; type time zones were used. Thanks to Marvin Solomon.</dd> 
<dt>Test fixes</dt> 
<dd>Tests will now run regardless of the time zone you are in. <p>Test will always read the DateManip.cnf file in t/ now.</p> <p>A failed test will now give slightly more information.</p> <p>DateManip.cnf file in t/ now sets ALL options to override any changes made in the Manip.pm file.</p> </dd> 
<dt>Documentation fixes</dt> 
<dd>Added documentation for backwards incompatibilities to POD. <p>Fixed some problems in POD documentation. Thanks to Marvin Solomon.</p> <p>Fixed minor POD error pointed out by John Perkins.</p> <p>Changed documentation for Date_IsWorkDay (it was quite confusing using a variable named $time). Thanks to Erik M. Schwartz.</p> <p>Fixed typo in documentation (midnight misspelled). Thanks to Timothy Kimball.</p> </dd>
</dl> <h2>VERSION 5.09 (1997-01-28)</h2>
<dl> 
<dt>Bug fixes</dt> 
<dd>Upgraded to 5.003_23 and fixed one problem associated with it. <p>Used carp and changed all die's to confess.</p> <p>Replaced some UNIX commands with perl equivalents (date with localtime in the tests, pwd with cwd in the path routines).</p> <p>Cleaned up all routines working with the path.</p> </dd> 
<dt>Test fixes</dt> 
<dd>Tests work again (broke in 5.08). Thanks to Alex Lewin and Michael Fuhr for running debugging tests.</dd>
</dl> <h2>VERSION 5.08 (1997-01-24)</h2>
<dl> 
<dt>Bug fixes</dt> 
<dd><b>(*) Fixed serious bug in ConvTZ pointed out by David Hall.</b> <p><b>(*) Modified Date_ConvTZ (and documented it).</b></p> </dd>
</dl> <h2>VERSION 5.07p2 1997-01-03</h2>
<p>Released two patches for 5.07.</p>
<dl> 
<dt>Bug fixes</dt> 
<dd>Fixed a bug where a delta component of &quot;-0&quot; would mess things up. Reported by Nigel Chapman.</dd> 
<dt>Time zone fixes</dt> 
<dd><b>(*) Can now understand PST8PDT type zones (but only in Date_TimeZone).</b> <p>Added lots of time zone abbreviations.</p> </dd> 
<dt>Test fixes</dt> 
<dd>Fixed some tests (good for another year).</dd>
</dl> <h2>VERSION 5.07 (1996-12-10)</h2>
<dl> 
<dt><b>(!) UnixDate &quot;%s&quot; format</b></dt> 
<dd>Used to return the number of seconds since 1/1/1970 in the current time zone. It now returns the number of seconds since 1/1/1970 GMT. The &quot;%o&quot; format was added which returns what &quot;%s&quot; previously did.</dd> 
<dt><b>(!) (*) Internal format of delta</b></dt> 
<dd>The format for the deltas returned by ParseDateDelta changed. Previously, each element of a delta had a sign attached to it (+1:+2:+3:+4:+5:+6). The new format removes all unnecessary signs by default (+1:2:3:4:5:6). Also, because of the way deltas are normalized (see documentation on ParseDateDelta), at most two signs are included. For backwards compatibility, the config variable DeltaSigns was added. If set to 1, all deltas include all 6 signs.</dd> 
<dt><b>(!) (*) Date_Init arguments</b></dt> 
<dd>The format of the Date_Init calling arguments changed. The old method  <pre>   Date_Init($language,$format,$tz,$convtz);
    </pre> <p>is still supported , but this support will likely disappear in the future. Use the new calling format instead:</p>  <pre>   Date_Init(&quot;var=val&quot;,&quot;var=val&quot;,...);
    </pre> <p>NOTE: The old format is no longer supported as of version 5.32 .</p> </dd> 
<dt><b>(*) Added weeks to ParseDateDelta.</b></dt> 
<dd>Suggested by Mike Bassman. Note that since this is a late addition, I did not change the internal format of a delta. Instead, it is added to the days field.</dd> 
<dt><b>(*) Now reads a config file.</b></dt> 
<dd>Refer to the Date_Init documentation for details.</dd> 
<dt><b>(*) Added business mode.</b></dt> 
<dd>See documentation. Suggested by Mike Bassman.</dd> 
<dt>New features</dt> 
<dd><b>(*) Modified how deltas are normalized and added the DeltaSigns config</b> <b>variable.</b> <p>Added %q format &quot;YYYYMMDDHHMMSS&quot; to UnixDate. Requested by Rob Perelman. Also added %P format &quot;YYYYMMDDHH:MM:SS&quot;.</p> <p>Added a new config variable to allow you to work with multiple internal formats (with and without colons). Requested by Rob Perelman. See Date_Init documentation.</p> <p>Added the following formats suggested by Andreas Johansson: <br/> Sunday week 22 [in 1996] [at 12:00] <br/> 22nd Sunday [in 1996] [at 12:00] <br/> Sunday 22nd week [in 1996] [at 12:00]</p> <p>Added a new config variable to allow you to define the first day of the week. See Date_Init documentation.</p> <p>Added the following formats to ParseDate for convenience (some were suggested by Mike Bassman): <br/> next/last Friday [at time] <br/> next/last week [at time] <br/> in 2 weeks [at time] <br/> 2 weeks ago [at time] <br/> Friday in 2 weeks <br/> in 2 weeks on Friday <br/> Friday 2 weeks ago <br/> 2 weeks ago Friday</p> <p>Added Date_SecsSince1970GMT, moved the %s format to %o (secs since 1/1/70) and added %s format (secs since 1/1/70 GMT). Based on suggestions by Mark Osbourne. Note this introduces a minor backward incompatibility described above.</p> <p>Date_SetTime now works with international time separators.</p> <p>Added the %g format (%a, %d %b %Y %H:%M:%S %z) for an RFC 1123 date. Suggested by Are Bryne.</p> <p>Added options to delete existing holidays and ignore global config file.</p> <p>Date_GetNext and Date_GetPrev now return the next/prev occurrence of a time as well as a day. Suggested by Are Bryne.</p> <p>In approximate mode, deltas now come out completely normalized (only 1 sign). Suggested by Rob Perelman.</p> <p>Added Date::Manip::InitDone so initialization isn't duplicated.</p> <p>Added a 3rd internal format to store YYYY-MM-DD HH:MN:SS (iso 8601).</p> <p>Added a config variable to allow you to work with 24 hour business days. Suggested by Mike Bassman.</p> <p>ParseDateDelta now returns &quot;&quot; rather than &quot;+0:0:0:0:0:0&quot; when there is an error.</p> </dd> 
<dt>Bug fixes</dt> 
<dd><b>(*) The d:h:mn:s of ALL deltas are normalized.</b> <p>Huge number of code changes to clean things up.</p> <p>Subroutines now check to see if 4 digit years are entered. Suggested by Are Bryne.</p> <p>Added local($_) to all routines which use $_. Suggested by Rob Perelman.</p> <p>Complete rewrite of DateCalc.</p> <p>Fixed a bug where UnixDate %E format didn't work with single digit dates. Patch supplied by Jyrgen Nyrgaard.</p> <p>Fixed a bug where &quot;today&quot; was not converted to the correct time zone.</p> </dd> 
<dt>Time zone fixes</dt> 
<dd>Fixed bug in Date_TimeZone where it didn't recognize +HHMN type time zones. Thanks to Are Bryne. <p>Added WindowsNT check to Date_TimeZone to get around NT's weird date command. Thanks to Are Bryne.</p> <p>Fixed typo (CSD instead of CST).</p> <p>Fixed sign in military time zones making Date::Manip RFC 1123 compliant (except that time zone information is not stored in any format)</p> </dd> 
<dt>Test fixes</dt> 
<dd><b>(*) Added test suite!</b></dd>
</dl> <h2>VERSION 5.06 (1996-10-25)</h2>
<dl> 
<dt>New features</dt> 
<dd>Added &quot;today at time&quot; formats. <p>ParseDateDelta now normalizes the delta as well as DateCalc.</p> <p>Added %Q format &quot;YYYYMMDD&quot; to UnixDate. Requested by Rob Perelman.</p> </dd> 
<dt>Bug fixes</dt> 
<dd>Fixed another two places where a variable was declared twice using my (thanks to Ric Steinberger). <p>Fixed a bug where fractional seconds weren't parsed correctly.</p> <p>Fixed a bug where &quot;noon&quot; and other special times were not parsed in the &quot;which day of month&quot; formats.</p> <p>Fixed a minor bug where a few matches were case sensitive.</p> <p>The command &quot;date +%Z&quot; doesn't work on SunOS machines (and perhaps others) so 5.05 is effectively broken. 5.06 released to fix this. Reported by Rob Perelman.</p> </dd>
</dl> <h2>VERSION 5.05 (1996-10-11)</h2>
<dl> 
<dt>New features</dt> 
<dd>Changed deltas to be all positive or all negative when produced by DateCalc. Suggested by Steve Braun <p>Added DateManipVersion routine.</p> <p><b>(*) Parses RFC 822 dates (thanks to J.B. Nicholson-Owens for suggestion).</b></p> <p>Parses <b>ctime()</b> date formats (suggested by Matthew R. Sheahan).</p> <p>Now supports times like &quot;noon&quot; and &quot;midnight&quot;.</p> </dd> 
<dt>Bug fixes</dt> 
<dd>Fixed bug introduced in 5.04 when default day set to 1. When no date given, have day default to today rather than 1. It only defaults to one if a partial date is given. <p>Fixed bug where Date_DaysSince999 returned the wrong value (the error did not affect any other functions in Date::Manip due to the way it was called and the nature of the error). Pointed out by Jason Baker</p> <p>Dates with commas in them are now read properly.</p> <p>Fixed two places where a variable was declared twice using my (thanks to Ric Steinberger).</p> <p>Hopefully fixed installation problems.</p> <p>Got rid of the last (I think) couple of US specific strings.</p> <p>Fixed bug in Date_SetTime (didn't work with $hr,$min,$sec &lt; 10).</p> <p>Added ModuloAddition routine and simplified DateCalc.</p> </dd> 
<dt>Time zone fixes</dt> 
<dd><b>(*) Now supports time zones.</b> <p><b>(*) Added Date_ConvTZ routine for time zone support.</b></p> <p>Date_TimeZone will now also check `date '+%Z'` suggested by Aharon Schkolnik.</p> </dd> 
<dt>Language fixes</dt> 
<dd>Added Swedish translation (thanks to Andreas Johansson <p>The time separators are now language specific so the French can write &quot;10h30&quot; and the Swedes can write &quot;10.30&quot;. Suggested by Andreas Johansson.</p> </dd> 
<dt>Documentation fixes</dt> 
<dd>Fixed bad mistake in documentation (use Date::Manip instead of use DateManip) pointed out by tuc@valhalla.stormking.com <p>Minor improvements to documentation.</p> <p>Documented the 'sort within a sort' bug.</p> <p>Fixed type in documentation/README pointed out by James K. Bence.</p> </dd>
</dl> <h2>VERSION 5.04 (1996-08-01)</h2>
<dl> 
<dt>New features</dt> 
<dd>Added support for fractional seconds (as generated by Sybase). They are parsed and ignored. Added by Kurt Stephens</dd> 
<dt>Bug fixes</dt> 
<dd>Fixed bugs reported by J.B. Nicholson-Owens <br/> &quot;Tue Jun 25 1996&quot; wasn't parsed correctly (regexp was case <br/> sensitive) <br/> full day names not parsed correctly <br/> the default day in ErrorCheck should be 1, NOT currd since when <br/> currd&gt;28, it may not be a valid date for the month</dd>
</dl> <h2>VERSION 5.03 (1996-07-17)</h2>
<dl> 
<dt>Bug fixes</dt> 
<dd>Fixed a couple of bugs in UnixDate. <p>Declared package variables to avoid warning &quot;Identifier XXX used only once&quot;. Thanks to Peter Bray for the suggestion.</p> </dd>
</dl> <h2>VERSION 5.02 (1996-07-15)</h2>
<dl> 
<dt>New features</dt> 
<dd><b>(*) Added some internationalization (most of the routines had to be</b> <b>modified at least slightly)</b></dd> 
<dt>Bug fixes</dt> 
<dd>Fixed a bug where repeated calls to ParseDate(&quot;today&quot;) was not reset <p>Replaced the %Date::Manip::Date variable with a large number of other, more flexible variables</p> <p>Rewrote the Init routine</p> </dd>
</dl> <h2>VERSION 5.01 (1996-06-24)</h2>
<dl> 
<dt>New features</dt> 
<dd>Added %F format to UnixDate. Rob Perelman <p>Added &quot;Date at Time&quot; types</p> <p>Weekdays can be entered and checked</p> <p>Two digit years fall in the range CurrYear-89 to CurrYear+10</p> </dd> 
<dt>Bug fixes</dt> 
<dd>Reworked a number of the ParseDate regular expressions to make them more flexible</dd> 
<dt>Documentation fixes</dt> 
<dd>Fixed a typo (Friday misspelled Fridat). Rob Perelman <p>Documentation problem for \$err in DateCalc. Rob Perelman</p> </dd>
</dl> <h2>VERSION 5.00 (1996-06-21)</h2>
<dl> 
<dt><b>(*) Switched to a package.</b></dt> 
<dd>Patch supplied by Peter Bray: <br/> renamed to Date::Manip <br/> changed version number to 2 decimal places <br/> added POD documentation <p>Thanks to Peter Bray, Randal Schwartz, Andreas Koenig for suggestions</p> </dd> 
<dt>Bug fixes</dt> 
<dd>Fixed a bug pointed out by Peter Bray where it was complaining of an uninitialized variable.</dd>
</dl> <h2>VERSION 4.3 (1995-10-26)</h2>
<dl> 
<dt>New features</dt> 
<dd>Added &quot;which dofw in mmm&quot; formats to ParseDate. Mark Dedlow</dd> 
<dt>Bug fixes</dt> 
<dd>Added a bugfix of Adam Nevins where &quot;12:xx pm&quot; used to be parsed &quot;24:xx:00&quot;.</dd>
</dl> <h2>VERSION 4.2 (1995-10-23)</h2>
<dl> 
<dt>New features</dt> 
<dd>UnixDate will now return a scalar or list depending on context <p>ParseDate/ParseDateDelta will now take a scalar, a reference to a scalar, or a reference to an array</p> <p><b>(*) Simple time zone handling</b></p> <p><b>(*) Added Date_SetTime, Date_GetPrev, Date_GetNext</b></p> </dd> 
<dt>Bug fixes</dt> 
<dd>Added copyright notice (requested by Tim Bunce)</dd>
</dl> <h2>VERSION 4.1 (1995-10-18)</h2>
<dl> 
<dt>New features</dt> 
<dd><b>(*) Added DateCalc</b></dd> 
<dt>Bug fixes</dt> 
<dd>Changed %DATE_ to %DateManip::Date <p><b>(*) Rewrote ParseDateDelta</b></p> </dd>
</dl> <h2>VERSION 4.0 (1995-08-13)</h2>
<p><b>(*) First public release</b></p>
<dl> 
<dt>New features</dt> 
<dd>Added time first formats to ParseDate</dd> 
<dt>Bug fixes</dt> 
<dd><b>(*) Switched to perl 5</b> <p>Cleaned up ParseDate, ParseDateDelta</p> </dd>
</dl> <h2>VERSION 3.0 (1995-05-03)</h2>
<dl> 
<dt>New features</dt> 
<dd>Added today/tomorrows/etc. formats <p><b>(*) Added UnixDate</b></p> <p><b>(*) Added ParseDateDelta</b></p> </dd> 
<dt>Bug fixes</dt> 
<dd>Added %DATE_ global variable to clean some stuff up <p>Simplified several routines</p> </dd>
</dl> <h2>VERSION 2.0 (1995-04-17)</h2>
<dl> 
<dt>New features</dt> 
<dd>Included ideas from Time::ParseDate (David Muir Sharnoff) <p>Included ideas from date.pl 3.2 (Terry McGonigal)</p> <p><b>(*) Added seconds to ParseDate</b></p> </dd> 
<dt>Bug fixes</dt> 
<dd>Made error checking much nicer</dd>
</dl> <h2>VERSION 1.2 (1995-03-31)</h2>
<dl> 
<dt>New features</dt> 
<dd>Added a few date formats</dd> 
<dt>Bug fixes</dt> 
<dd>Made months case insensitive</dd>
</dl> <h2>VERSION 1.1 (1995-02-08)</h2>
<dl> 
<dt>New features</dt> 
<dd>Added leap year checking <p>Both &quot;Feb&quot; and &quot;February&quot; formats available</p> </dd>
</dl> <h2>VERSION 1.0 (1995-01-20)</h2>
<dl> 
<dt><b>(*) Initial release</b></dt> 
<dd>Though not released to the public, the initial released combined routines from several scripts into one library.</dd>
</dl> <h2>BUGS AND QUESTIONS</h2>
<p>Please refer to the Date::Manip::Problems documentation for information on submitting bug reports or questions to the author.</p> <h2>SEE ALSO</h2>
<p>Date::Manip - main module documentation</p> <h2>LICENSE</h2>
<p>This script is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Sullivan Beck (sbeck@cpan.org)</p>
