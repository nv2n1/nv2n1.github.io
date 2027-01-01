---
title: "Date::Manip::Changes6(3)"
name: "date-manip-changes6"
section: "3"
letter: "d"
url: "/docs/linux/man/3-date-manip-changes6/"
description: "Date::Manip::Changes6 – changes in Date::Manip 6.xx"
---

<p>Date::Manip::Changes6 – changes in Date::Manip 6.xx</p> <h2>SYNOPSIS</h2>
<p>This describes the changes made to the Date::Manip module in the 6.xx series of releases. Major changes are marked with asterisks (*).</p><p>For the most part, Date::Manip has remained backward compatible at every release, but occasionally, a change is made which is backward incompatible. These are marked with an exclamation mark (!).</p><p>#=head1 VERSION 7.00 (expected 2025-03-01) # Remove DM5 # Remove TZ variable # Remove Jan1Week1 variable</p><h2>VERSION 6.99 (2026-03-02)</h2>
<dl> 
<dt>Time zone fixes</dt> 
<dd>Newest zoneinfo data (tzdata 2026a).</dd>
</dl> <h2>VERSION 6.98 (2025-06-01)</h2>
<dl> 
<dt>Time zone fixes</dt> 
<dd>Newest zoneinfo data (tzdata 2025b).</dd>
</dl> <h2>VERSION 6.97 (2025-03-02)</h2>
<dl> 
<dt>Fix to avoid warnings in perl 5.41.*</dt> 
<dd>The newest development version of perl gives 'possible precedence problem' warnings for a few lines. Those lines have been fixed by adding some parentheses to avoid any precedence ambiguity. <p>Reported in GitHub #51</p> </dd> 
<dt>Added a requested alternative to 'ago'.</dt> 
<dd>Requested in GitHub #50</dd> 
<dt>Time zone fixes</dt> 
<dd>Newest zoneinfo data (tzdata 2025a).</dd>
</dl> <h2>VERSION 6.96 (2024-12-04)</h2>
<dl> 
<dt>Time zone fixes</dt> 
<dd>There were no new timezone fixes on 2024-06-01 or 2024-09-01, so no release made then. <p>Newest zoneinfo data (tzdata 2024b).</p> </dd>
</dl> <h2>VERSION 6.95 (2024-03-01)</h2>
<dl> 
<dt>Better support for weeks of the year</dt> 
<dd>Added the Week1ofYear config variable and deprecated the Jan1Week1 variable. The first week of the year can now be specified much more easily.</dd> 
<dt>Support for the standard POSIX strftime directives in printf</dt> 
<dd>The Date::Manip::Date::printf method uses a set of directives which is similar, but not identical, to the POSIX strftime directives. <p>A new config variable Use_POSIX_Printf has been added. If set, the printf method will use the POSIX strftime directives more fully (see the PRINTF DIRECTIVES section in the Date::Manip::Date POD for more information).</p> <p>Reported in GitHub #48</p> </dd> 
<dt>Time zone fixes</dt> 
<dd>Newest zoneinfo data (tzdata 2024a).</dd>
</dl> <h2>VERSION 6.94 (2024-01-09)</h2>
<dl> 
<dt>Time zone fixes</dt> 
<dd>The 6.93 release didn't include the windows timezone aliases from GitHub #46. Pointed out by Mike Capella. <p>Newest zoneinfo data (tzdata 2023d).</p> </dd> 
<dt>Documentation fixes</dt> 
<dd>Fixed a grammatical issue. GitHub #49</dd>
</dl> <h2>VERSION 6.93 (2023-12-01)</h2>
<dl> 
<dt>Bug fixes</dt> 
<dd>Bug where Date::Manip::TZ::convert wasn't returning an error code if an invalid date was passed in. GitHub #47.</dd> 
<dt>Time zone fixes</dt> 
<dd>Updated the windows timezone aliases. They were out-of-date. See GitHub #46.</dd> 
<dt>Test fixes</dt> 
<dd>In the test scripts, changed RELEASE_TESTING variable. Now use a release-specific testing variable rather than RELEASE_TESTING. See GitHub #17 in my Locale-Codes module for details.</dd>
</dl> <h2>VERSION 6.92 (2023-06-07)</h2>
<dl> 
<dt>Time zone fixes</dt> 
<dd>Newest zoneinfo data (tzdata 2023c).</dd> 
<dt>Documentation fixes</dt> 
<dd>Typo fix. Reported by Derek Terveer</dd>
</dl> <h2>VERSION 6.91 (2023-03-01)</h2>
<dl> 
<dt>Fixed bug where timezone alias wasn't handled</dt> 
<dd>On linux systems configured to be in a timezone that is an alias, the system timezone wasn't recognized, and it defaulted to GMT. This is now fixed. Patch supplied by Sandi Wallendahl (GitHub #43)</dd>
</dl> <h2>VERSION 6.90 (2022-12-02)</h2>
<dl> 
<dt>Time zone fixes</dt> 
<dd>Aliases in the tzdata database were not being added to the timezone data. Reported in GitHub issue #40. <p>The UTC timezone is now named Etc/UTC instead of UTC to be in line with the aliases.</p> <p>Newest zoneinfo data (tzdata 2022g).</p> </dd> 
<dt>Language fixes</dt> 
<dd>Additions to the Polish translation. GitHub issue #41. <p>Additions to several languages. GitHub issue #42.</p> <p>Added some support for per-language parsing rules to respond to GitHub issue #42.</p> </dd> 
<dt>Documentation fixes</dt> 
<dd>The version numbers in the change log was messed up due to a skipped release (no new timezone fixes that time). Fixed.</dd>
</dl> <h2>VERSION 6.89 (2022-09-01)</h2>
<dl> 
<dt>(!) Date::Manip 5.xx interface to be removed</dt> 
<dd>The old version of Date::Manip (version 5.xx) has been distributed as part of the package in order to support versions of perl older than 5.10 . I see no valid reason to continue to support that, so as of version 7.00, Date::Manip will only include the newer interfaces (which require perl 5.10 or newer). There are no plans to deprecate the functional interface.</dd> 
<dt>Time zone fixes</dt> 
<dd>Newest zoneinfo data (tzdata 2022c).</dd>
</dl> <h2>VERSION 6.88 (2022-06-02)</h2>
<dl> 
<dt>Packaging problem.</dt> 
<dd>I generated a broken MANIFEST file in the previous release. Reported in GitHub issue #39.</dd>
</dl> <h2>VERSION 6.87 (2022-06-01)</h2>
<dl> 
<dt>Bug fixes</dt> 
<dd>The package was being generated with an incorrect MANIFEST file. This is now fixed. RT 140075</dd> 
<dt>Time zone fixes</dt> 
<dd>There were no new timezone fixes on 2022-03-01, so no release made then. <p>Newest zoneinfo data (tzdata 2022a).</p> </dd>
</dl> <h2>VERSION 6.86 (2021-11-15)</h2>
<dl> 
<dt>Change warn to carp</dt> 
<dd>All warnings are now issued with the carp command rather than warn. Requested in GitHub pull request #18, but that request was not used because it only changed the uses in the Date::Manip::Date module.</dd> 
<dt>Bug fixes</dt> 
<dd>Fixed a bug where the next/prev Date::Manip::Recur methods gave incorrect results when there are no dates that match the criteria. (GitHub #36)</dd> 
<dt>Time zone fixes</dt> 
<dd>There were no new timezone fixes on 2021-06-01 or 2021-09-01, so no releases made then. <p>Newest zoneinfo data (tzdata 2021e). (GitHub #37)</p> </dd>
</dl> <h2>VERSION 6.85 (2021-03-01)</h2>
<dl> 
<dt>Test fixes</dt> 
<dd>Missed some tests that were failing.</dd>
</dl> <h2>VERSION 6.84 (2021-03-01)</h2>
<dl> 
<dt>Time zone fixes</dt> 
<dd>Newest zoneinfo data (tzdata 2021a).</dd> 
<dt>Language fixes</dt> 
<dd>Corrections and additions to Italian. Patch supplied by Leo Cacciari (GitHub #33)</dd>
</dl> <h2>VERSION 6.83 (2020-12-01)</h2>
<dl> 
<dt>Time zone fixes</dt> 
<dd>No new zoneinfo data so no release on 2020-09-01. <p>Newest zoneinfo data (tzdata 2020d). Requested by Shawn Carroll (GitHub #32)</p> </dd>
</dl> <h2>VERSION 6.82 (2020-06-01)</h2>
<dl> 
<dt>Time zone fixes</dt> 
<dd>Newest zoneinfo data (tzdata 2020a).</dd>
</dl> <h2>VERSION 6.81 (2020-03-01)</h2>
<dl> 
<dt>Messed up the 6.80 package. This release fixes it.</dt> 

</dl> <h2>VERSION 6.80 (2020-03-01)</h2>
<dl> 
<dt>Missed Changes entry for previous version.</dt> 
<dd>Reported by Tina Muller (GitHub #31)</dd>
</dl> <h2>VERSION 6.79 (2019-12-01)</h2>
<dl> 
<dt>Time zone fixes</dt> 
<dd>Newest zoneinfo data (tzdata 2019c).</dd>
</dl> <h2>VERSION 6.78 (2019-08-29)</h2>
<dl> 
<dt>Time zone fixes</dt> 
<dd>Newest zoneinfo data (tzdata 2019b).</dd> 
<dt>Documentation fixes</dt> 
<dd>Fixed a broken link. Mohammad S Anwar (GitHub #29)</dd>
</dl> <h2>VERSION 6.77 (2019-06-01)</h2>
<dl> 
<dt>Time zone fixes</dt> 
<dd>Newest zoneinfo data (tzdata 2019a).</dd>
</dl> <h2>VERSION 6.76 (2019-03-01)</h2>
<dl> 
<dt>Fixed bug in Date::Manip::Date::list_holidays.</dt> 
<dd>It was using 'now' instead of the stored date. Douglas DeStafeno</dd> 
<dt>Reordered TZ detection methods</dt> 
<dd>Moved checking the tzdata files to lower priority to avoid a pretty unusual situation in docker. Sven Nierlein (GitHub #20)</dd> 
<dt>Time zone fixes</dt> 
<dd>Newest zoneinfo data (tzdata 2018i). Requested by Shawn C Carroll (GitHub #28)</dd>
</dl> <h2>VERSION 6.75 (2018-12-03)</h2>
<dl> 
<dt>Fixed packaging problems</dt> 
<dd>Version 6.74 was not packaged correctly. Version wasn't set correctly in a few files and there were invalid entries in Makefile.PL. RT 127870.</dd>
</dl> <h2>VERSION 6.74 (2018-12-01)</h2>
<dl> 
<dt>Removed travis file from the tarball</dt> 
<dd>The tarball had a .travis.yml file in it that wasn't in the MANIFEST file. Since the MANIFEST file is automatically generated by the perl mkmanifest tool, since it didn't see the .travis.yml file, I have excluded it from the tarball. Reported by Mohammad S Anwar on GitHub (#23)</dd> 
<dt>Time zone fixes</dt> 
<dd>Newest zoneinfo data (tzdata 2018e)</dd>
</dl> <h2>VERSION 6.73 (2018-09-01)</h2>
<dl> 
<dt>Fixed math on non-64-bit architectures</dt> 
<dd>Much of the math in Date::Manip::Base is in a 'use integer' section. This math can overflow in some cases in non-64-bit architectures. Fixed the cases where this would reasonably occur. Reported by Daniel Albers (GitHub #22). Also reported and tested in RT 126052.</dd> 
<dt>Bug in normalizing estimated business deltas</dt> 
<dd>While working on the non-64-bit issue, it uncovered a bug where normalizing estimated business deltas was wrong. It had never been reported, and it was only off by a couple seconds in some rare situations.</dd>
</dl> <h2>VERSION 6.72 (2018-06-06)</h2>
<dl> 
<dt>Fixed recurrence bug</dt> 
<dd>The fix in the previous version for a rare recurrence problem broke another recurrence form. It is now corrected. Michael Schout (GitHub #20)</dd> 
<dt>Fixed version problem</dt> 
<dd>The wrong version was included in two files for some reason. This is fixed.</dd> 
<dt>Documentation fixes</dt> 
<dd>Fixed a grammatical error reported by Xavier Guimard (GitHub #19).</dd>
</dl> <h2>VERSION 6.71 (2018-06-01)</h2>
<dl> 
<dt>Fixed an extremely rare problem with recurrences</dt> 
<dd>It is possible to specify a recurrence that never produces a valid date. In these cases, looking for dates went into an infinite loop. The MaxRecurAttempts config variable was added which will stop that from happening. If no occurrence was found, an error condition will be set. Dean Hamstead (RT 123708)</dd> 
<dt>Changes file supported</dt> 
<dd>It was requested that I include a valid Changes file. I wrote a simple script to convert the Change6.pod file into a valid Change file. The Changes6.pod file is still the canonical source of this information! Requested by H. Merijn Brand</dd> 
<dt>Fix for timezone determination</dt> 
<dd>On MacOS X High Sierra, some of the timezone files were symlinks, but not properly followed. This was fixed by Stu Tomlinson (GitHub #15).</dd> 
<dt>Time zone fixes</dt> 
<dd>Newest zoneinfo data (tzdata 2018e)</dd> 
<dt>Documentation fixes</dt> 
<dd>Minor fix provided by Mohammad S Anwar (GitHub #17)</dd>
</dl> <h2>VERSION 6.70 (2018-03-01)</h2>
<dl> 
<dt><b>(*) (!) Changes to deltas</b></dt> 
<dd>Improved handling of deltas to better support the different types of deltas. Formalized how the semi-exact portions of the delta are used to produce the results that most people would expect. <p>The type can now be specified to guarantee several behaviors. Changed the arguments (in a backward compatible way) to several methods. Explicitly added a new type (estimated) which was there previously, but could not be manually specified.</p> <p>The convert function continues to support converting from a less exact type to a more exact type, but this is deprecated and will be removed in version 7.00.</p> <p>This was prompted by a bug reported by Ian Gibbs.</p> </dd> 
<dt><b>(*) (!) Deprecated some parts of Date::Manip::Delta</b></dt> 
<dd>The options passed to the <b>set</b> and <b>parse</b> methods have changed. The old style will be removed in version 7.00. <p>Deltas will also no longer support the 'exact' and 'approximate' strings (which have not been supported for some time). These will be removed in 7.00 as well.</p> </dd> 
<dt>Deprecation of TZ postponed</dt> 
<dd>The deprecation of the TZ variable has been postponed to version 7.00.</dd> 
<dt>Some speed improvements</dt> 
<dd>I converted some of the functions to use faster algorithms. Previously, the steps were worked out using logical time/calendar based calculations. These were replaced with non-intuitive numerical calculations that gave the same result faster.</dd> 
<dt>Changed behavior if timezone not determined</dt> 
<dd>If the system timezone cannot be determined using any of the methods supplied by Date::Manip, operations will be done in the GMT timezone. Previously, Date::Manip would simply fail to load. Based on a report by Kent Fredric (RT 123229).</dd> 
<dt>Fixed Makefile.PL</dt> 
<dd>The list of what what is provided did not include the path to the file providing each module. I've fixed the Makefile.PL as well as the META files. Graham Knop (GitHub #13)</dd> 
<dt>Time zone fixes</dt> 
<dd>Newest zoneinfo data (tzdata 2018c)</dd> 
<dt>Documentation fixes</dt> 
<dd>Rewrote Date::Manip::Delta page to reflect changes, and clean up the documentation in general.</dd>
</dl> <h2>VERSION 6.60 (2017-09-01)</h2>
<dl> 
<dt>Bug fixes</dt> 
<dd>Fixed a bug where if a recurrence had no interval, start and end dates passed in to the dates method would not work. PJ-DSI-DevOps (GitHub #12).</dd> 
<dt>Documentation fixes</dt> 
<dd>Clarified Date::Manip::TZ::all_periods. Based on discussion with Peter Pfannenschmid.</dd>
</dl> <h2>VERSION 6.59 (2017-06-01)</h2>
<dl> 
<dt>Time zone fixes</dt> 
<dd>Newest zoneinfo data (tzdata 2017b)</dd> 
<dt>Documentation fixes</dt> 
<dd>Improved some of the documentation.</dd>
</dl> <h2>VERSION 6.58 (2017-03-01)</h2>
<dl> 
<dt>Better support for $mode in DateCalc.</dt> 
<dd>DateCalc (in DM6) did not support all values for $mode. Now it does.</dd> 
<dt>Bug fixes</dt> 
<dd>Parsing a date like 01/02/2016 and calling printf with %e gave '02' instead of ' 2'. Robert Wohlfarth (RT 119787). <p>Fixed a problem where the tzdata method of determining the timezone was producing an error which wasn't correct. John (GitHub #8)</p> </dd> 
<dt>Time zone fixes</dt> 
<dd>Newest zoneinfo data (tzdata 2017a)</dd>
</dl> <h2>VERSION 6.57 (2016-12-01)</h2>
<dl> 
<dt>Time zone fixes</dt> 
<dd>Newest zoneinfo data (tzdata 2016j)</dd> 
<dt>Test fixes</dt> 
<dd>A faulty test was failing in a few places. RT 118705 <p>Another test was failing due to a perl bug that popped up in 5.25.7. Tweaked the test to bypass the bug. Kent Fredric (RT 118862)</p> </dd>
</dl> <h2>VERSION 6.56 (2016-09-09)</h2>
<dl> 
<dt>Test fixes</dt> 
<dd>A faulty test was failing most places. New release to correct that problem. Slaven Rezic (RT 117404)</dd>
</dl> <h2>VERSION 6.55 (2016-09-01)</h2>
<dl> 
<dt>Fixed bug where $::TZ wasn't used</dt> 
<dd>The $::TZ variable was not getting interpreted correctly when searching for a timezone. Steven Hartland (RT 114949)</dd> 
<dt>Fixed bug where recurrences were not parsed correctly</dt> 
<dd>Passing in incorrect values for a field was not trapped in all cases and it led to problems. All values passed in to a recurrence are now correctly checked. Albert Hilazo (GitHub #7).</dd> 
<dt>Fixed a bug in some methods of creating new objects</dt> 
<dd>Some methods of creating new objects based on existing objects did not correctly use the existing object. Bug has never been reported, but was discovered when adding tests to get 100% coverage.</dd> 
<dt>Time zone fixes</dt> 
<dd>Newest zoneinfo data (tzdata 2016f)</dd> 
<dt>Test fixes</dt> 
<dd>Added a number of new tests based on Devel::Cover.</dd>
</dl> <h2>VERSION 6.54 (2016-05-31)</h2>
<dl> 
<dt>Deprecation of Date::Manip 5.xx tests</dt> 
<dd>By default, the Date::Manip 5.xx tests will no longer run. Changes to the timezone data can cause failures. Since Date::Manip 5.xx is no longer supported in any way, these tests will no longer run on a system where 6.xx can be run. Richard Jelinek.</dd> 
<dt>Deprecation of TZ postponed</dt> 
<dd>The deprecation of the TZ variable has been postponed to March 2017. I decided that 1 year was not enough notice (especially since not everyone will have updated Date::Manip since March 2015 when the warning was added.</dd> 
<dt>Bug fixes</dt> 
<dd>Changed requirement for ExtUtils::MakeMaker to 6.67_01. Quin Arnold (RT 112286) <p>Fixed a bug where a timezone abbreviation was not parsed correctly when passed in as a value to the SetDate, ForceDate, or TZ config variables. Based on a report in perlmonks.org.</p> </dd> 
<dt>Time zone fixes</dt> 
<dd>Newest zoneinfo data (tzdata 2016d) <p>Made some improvements to how I handled the timezone data which resulted in a few of the default timezones being changed.</p> </dd> 
<dt>Documentation fixes</dt> 
<dd>Fixed one more typo. Gregor Herrmann (RT 114095) <p>Clarified the Config document. Based on a report in perlmonks.org.</p> </dd>
</dl> <h2>VERSION 6.53 (2016-03-02)</h2>
<dl> 
<dt>Bug fixes</dt> 
<dd>Date::Manip::Delta::cmp had a bug in it's comparison. Ian Gibbs. <p>The secs_since_1970_GMT method was missing a test to see if it was a valid object. Michael Stevens (RT 111915)</p> </dd> 
<dt>Time zone fixes</dt> 
<dd>Newest zoneinfo data (tzdata 2016a)</dd> 
<dt>Documentation fixes</dt> 
<dd>Lots of typos fixed. I was using podspell to do spell checking, but it was discarding too much real text (which wasn't getting checked as a result). Switched to pod2text which does a better job. Gregor Herrmann (RT 110025)</dd>
</dl> <h2>VERSION 6.52 (2015-12-01)</h2>
<dl> 
<dt><b>Added date ranges on unmodified dates in Recur</b></dt> 
<dd>The date range can now be specified for either the fully modified dates, or the unmodified dates. This will make it easier to work with holidays in some instances. Based on &lt;http://perlmonks.org/?node_id=1148735&gt;.</dd> 
<dt><b>Added IWn and NWn recurrence modifiers</b></dt> 
<dd>Based on &lt;http://perlmonks.org/?node_id=1148735&gt;.</dd> 
<dt><b>(!) Reworked holidays slightly</b></dt> 
<dd>Previously, every line in the Holidays section defined a unique holiday. Now, the names determine the list of holidays. <p>It is not allowed to have two separate holidays named exactly the same. It IS allowed to have complex holidays that require two (or more) lines in the Holidays section to define them completely.</p> <p>Based on &lt;http://perlmonks.org/?node_id=1148735&gt;.</p> </dd> 
<dt>Bug fixes</dt> 
<dd>Fixed a bug where the RecurRange config variable wasn't getting used. <p>Fixed a bug where some deltas were not parsed correctly as dates. Salvatore Bonaccorso (RT 109600)</p> </dd> 
<dt>Time zone fixes</dt> 
<dd>Newest zoneinfo data (tzdata 2015g)</dd> 
<dt>Test fixes</dt> 
<dd>Added a number of new tests based on Devel::Cover.</dd>
</dl> <h2>VERSION 6.51 (2015-09-01)</h2>
<dl> 
<dt>Changes suggested by perlcritic</dt> 
<dd>Played with perlcritic and made a few minor changes based on it's suggestions. I doubt I will use perlcritic significantly.</dd> 
<dt><b>(!) Date::Manip::Delta::value now returns an empty string</b></dt> 
<dd>If a delta has an error, or no valid delta in it, the value method returns an empty string instead of undef. This is to be consistent with the Date::Manip::Date::value method which returns an empty string.</dd> 
<dt>Bug fixes</dt> 
<dd>Fixed a bug where date/delta calculations with deltas that are too large was not working correctly. They now set an error condition and fail. Jared Selengut (RT 105737) <p>Fixed a bug introduced by the previous patch and luckily discovered pre-release by Tom Wyant.</p> <p>Fixed code that produced a warning in 5.22.0. Tom Wyant</p> </dd> 
<dt>Improved DM6 ParseDate and ParseDateString</dt> 
<dd>Added @opts argument. Based on report by Vitaly Shupak (RT 105622).</dd> 
<dt>Time zone fixes</dt> 
<dd>Newest zoneinfo data (tzdata 2015f) <p>Now uses /etc/localtime as a method to determine the local timezone. Patch supplied by Tom Wyant (RT 105159) (modified by me). The patch uses some code derived from DateTime::TimeZone .</p> <p>Clearer message when the date is not valid in the timezone.</p> </dd> 
<dt>Test fixes</dt> 
<dd>Added a number of new tests based on Devel::Cover. Over the next several releases, I intend to continue to add tests until coverage is 100%.</dd> 
<dt>Documentation fixes</dt> 
<dd>Fixed a typo. Gregor Herrmann (RT 105546)</dd>
</dl> <h2>VERSION 6.50 (2015-06-01)</h2>
<dl> 
<dt>Bug fixes</dt> 
<dd>Not really a bug, but 6.49 got a bunch of NYTprof data bundled with it by mistake. It's been removed. Olivier Mengue (RT 103252) <p>Fixed a bug where information about whether a date was complete or truncated was discarded. Jim Avera</p> <p>Fixed a bug where SetDate with a zone alias failed.</p> <p>Added the Format_MMMYYYY config variable to allow the truncated format mmmYYYY to be parsed instead of mmmDDYY. David W. Morganwalp and Glenn Golden (RT 103142)</p> <p>Fixed Makefile.PL/Build.PL to correct for a change on perl on windows which changes a module prereq requirement. Alexandr Ciornii</p> </dd> 
<dt>Time zone fixes</dt> 
<dd>Newest zoneinfo data (tzdata 2015d) <p>Added aliases for older HP-UX time zones. H. Merijn Brand (RT 104141)</p> </dd> 
<dt>Documentation fixes</dt> 
<dd>Fixed URL for tzdata. Mohammad S Anwar (GitHub #3). <p>Better POD formats.</p> <p>Fixed a documentation error. Glenn Golden (RT 103966)</p> </dd>
</dl> <h2>VERSION 6.49 (2015-03-01)</h2>
<dl> 
<dt>Added a deprecation warning</dt> 
<dd>The TZ config variable is going away. Added a deprecation warning.</dd> 
<dt>Some speedups for timezone handling</dt> 
<dd>Based on a report by Glenn Golden (RT 102284), I have done some optimization of the timezone handling code.</dd> 
<dt>Bug fixes</dt> 
<dd>Added the missing is_date base method to Date::Manip::Base. Mario Domgoergen.</dd> 
<dt>Time zone fixes</dt> 
<dd>Newest zoneinfo data (tzdata 2015a)</dd> 
<dt>Language fixes</dt> 
<dd>A number of corrections by Nicholas Riley</dd>
</dl> <h2>VERSION 6.48 (2014-12-01)</h2>
<dl> 
<dt>Put repository on GitHub</dt> 
<dd>Suggested by Gabor Szabo</dd> 
<dt>parse_time now parses ISO 8601 times</dt> 
<dd>The parse_time routine wouldn't correctly parse ISO 8601 times. This is now fixed.</dd> 
<dt>Parsing special dates with timezones now works</dt> 
<dd>Parsing special date formats with timezones is now supported such as:  <pre>   Christmas at noon PST
   in 3 days at noon PST
   now PST
   epoch 3000000 PST
    </pre> </dd> 
<dt>dm_zdump modified</dt> 
<dd>To match the newest version of zdump, the gmtoff is now added at the end of each line.</dd> 
<dt>Bug fixes</dt> 
<dd>Fixed a bug in the printf method that would not handle embedded newlines correctly (and resulted in an infinite loop if it were preceded by a '%'). Henrique Martins <p>Fixed a bug where '24:00' was not parsed correctly (though '24:00:00' was).</p> <p>Fixed a bug where fractional values separated by a comma weren't parsed correctly.</p> </dd> 
<dt>Time zone fixes</dt> 
<dd>Newest zoneinfo data (tzdata 2014j)</dd>
</dl> <h2>VERSION 6.47 (2014-09-01)</h2>
<dl> 
<dt>Time zone fixes</dt> 
<dd>Newest zoneinfo data (tzdata 2014f)</dd> 
<dt>Language fixes</dt> 
<dd>Fixed some encoding errors in the language pod documentation.</dd>
</dl> <h2>VERSION 6.46 (2014-07-08)</h2>
<dl> 
<dt>Broken distribution</dt> 
<dd>The distribution contained an temporary edit file that caused problems. Alexandr Ciornii (RT 96459)</dd> 
<dt>Time zone fixes</dt> 
<dd>Newest zoneinfo data (tzdata 2014e)</dd> 
<dt>Language fixes</dt> 
<dd>Added some plural abbreviations that were missing. Glenn Golden (RT 96944)</dd>
</dl> <h2>VERSION 6.45 (2014-06-05)</h2>
<dl> 
<dt>Fixed a test</dt> 
<dd>One test was failing (reported by Constantine Peresypkin (RT 96249) as well as several CPAN Tester reports).</dd>
</dl> <h2>VERSION 6.44 (2014-06-01)</h2>
<dl> 
<dt><b>(*) Improvements to UTF8 handling</b></dt> 
<dd>A number of changes based on a report and other discussion with Yuri Nikulin (RT 93545) including: <p>Case insensitive matching of UTF8 strings should work all the time.</p> <p>Fixed two significant bugs in regexps for parsing dates.</p> <p>Improvements to UTF8 handling.</p> <p>Corrected some problems with Russian and added the cp1251 encoding.</p> <p>One correction to Romanian.</p> <p>Added several new test scripts.</p> <p>Preliminary patches were supplied by Yuri.</p> </dd> 
<dt>New features</dt> 
<dd>Modified the parse_format function to return %+ if desired. Mike Cappella</dd> 
<dt>Time zone fixes</dt> 
<dd>Newest zoneinfo data (tzdata 2014c)</dd> 
<dt>Documentation fixes</dt> 
<dd>Clarified some DM6 functions. David Close. <p>Fixed a typo. Mike Cappella (RT 95619)</p> </dd>
</dl> <h2>VERSION 6.43 (2014-03-03)</h2>
<dl> 
<dt>Several changes to distribution files</dt> 
<dd>I made several changes to Build.PL, Makefile.PL, META.yml in order to improve the quality (or kwalitee) of the module. None of these should impact anyone using the module.</dd> 
<dt>Time zone fixes</dt> 
<dd>Newest zoneinfo data (tzdata 2013i)</dd> 
<dt>Documentation fixes</dt> 
<dd>Cleaned up some of the Recur documentation. Suggested by Warren Young (RT 92794)</dd>
</dl> <h2>VERSION 6.42 (2013-12-02)</h2>
<dl> 
<dt>Added ParseDateFormat function</dt> 
<dd>Added the ParseDateFormat function to the DM6 functional interface in response to Eli Lindsey (RT 89286).</dd> 
<dt>Added Common Log format</dt> 
<dd>Added the date format used in apache logs: 11/Oct/2000:13:55:36 -0700 Eli Lindsey (RT 89286).</dd> 
<dt>Time zone fixes</dt> 
<dd>Newest zoneinfo data (tzdata 2013h)</dd> 
<dt>Bug fixes</dt> 
<dd>Fixed a bug where dates of the form of a delta with a timezone attached (i.e. &quot;1 day ago at midnight UTC&quot;) failed. Ludovic Lange (RT 89256) <p>Fixed a bug where events handling gave a warning if there were no events that applied. RT 90344</p> </dd>
</dl> <h2>VERSION 6.41 (2013-09-05)</h2>
<dl> 
<dt>Bug fixes</dt> 
<dd>Removed a .swp file accidentally left in the package. RT 85845 <p>Fixed a bug in parse_format where times between 00:00:00 and 01:00:00 weren't parsed correctly. Ole Nomann Thomsen</p> <p>Fixed generated META.* files to not require Module::Build 0.39. Carsten Wolff (RT 86137)</p> <p>Fixed a bug where parse_format did not work with a '%s' format. Mark Keisler (RT 87498)</p> <p>Fixed a bug where find_encoding wasn't imported from the Encode module. Krishna Subramanian (RT 87665)</p> <p>Fixed a bug where recurrences with no interval did not work if a start and end date were specified, and no dates fell in that range. Jan Pradac</p> </dd> 
<dt>Time zone fixes</dt> 
<dd>Newest zoneinfo data (tzdata 2013d)</dd>
</dl> <h2>VERSION 6.40 (2013-06-01)</h2>
<dl> 
<dt>Removed PODs</dt> 
<dd>POD documentation is no longer generated for Date::Manip::TZ::* and Date::Manip::Offset::* modules.</dd> 
<dt>Time zone fixes</dt> 
<dd>Newest zoneinfo data (tzdata 2013c)</dd>
</dl> <h2>VERSION 6.39 (2013-03-01)</h2>
<dl> 
<dt>Added the $mode argument to ParseDateDelta</dt> 
<dd>The ParseDateDelta function (in functional interface) did not allow you to force a parsed delta to semi or approx where appropriate. This was added. Based on RT 82991.</dd> 
<dt>Added get_config method</dt> 
<dd>The get_config method was added to all classes. Suggested by Philippe Poilbarbe.</dd> 
<dt>Language fixes</dt> 
<dd>Fixed a German language problem. Gosta Oelstrom</dd> 
<dt>Documentation fixes</dt> 
<dd>Documented workaround for dmake problem in strawberry perl. Discussed on perlmonks and Martin Thurn (RT 79837). <p>Clarified the Examples page. Winston Heng</p> </dd>
</dl> <h2>VERSION 6.38 (2013-01-08)</h2>
<dl> 
<dt><b>(*) Tar file format corrected</b></dt> 
<dd>Problems were reported on several OSes by people unable to install Date::Manip (and other modules). It turns out that the version of tar distributed by my linux distro (OpenSuSE) uses the 'posix' format instead of the traditional 'gnu' format by default. This causes problems for some versions of tar. I have had reports from OSX, Windows, and SunOS. Future versions of Date::Manip will be explicitly distributed in the 'gnu' tar archive format. <p>Reported by Jay Allen and John Ralls (RT 80594).</p> </dd> 
<dt><b>(*) Date::Manip 5.xx end-of-life</b></dt> 
<dd>Date::Manip 5.xx is now officially out of support. I will not be doing any further work on it. The only exception is that I will consider adding user supplied patches on a case-by-case basis. <p>If at all possible, please use Date::Manip 6.xx instead.</p> </dd> 
<dt><b>(!) Removed some deprecated config variables</b></dt> 
<dd>The following config variables have been removed.  <pre>   IntCharSet
   RecurNumFudgeDays
    </pre> </dd>
</dl> <h2>VERSION 6.37 (2012-12-01)</h2>
<dl> 
<dt>Bug fixes</dt> 
<dd>Fixed a bug where ISO 8601 format YYYY-WXX-D didn't work if the week ended up in December. Gordon Lugauer.</dd> 
<dt>Time zone fixes</dt> 
<dd>Newest zoneinfo data (tzdata 2012j)</dd> 
<dt>Documentation fixes</dt> 
<dd>Spelling error fixed. RT 80621</dd>
</dl> <h2>VERSION 6.36 (2012-10-31)</h2>
<dl> 
<dt>Fix version numbers</dt> 
<dd>This was an interim release to fix the version numbers (6.35 was released with all of the version numbers 6.34).</dd>
</dl> <h2>VERSION 6.35 (2012-10-31)</h2>
<dl> 
<dt>Fix PATH</dt> 
<dd>This version was an interim release to fix the problem with the PATH being replaced.</dd> 
<dt>Removed dependency on YAML</dt> 
<dd>I've reverted the language data files to perl literals instead of YAML. Though not quite as easy to maintain, it solves a few problems. Patch provided by Christopher Madsen.</dd> 
<dt>Bug fixes</dt> 
<dd>Last versions fix for RT 78566 overrode the PATH even when that wasn't appropriate. This is fixed. Report and patch supplied by Tom Wyant (RT 80435).</dd>
</dl> <h2>VERSION 6.34 (2012-09-04)</h2>
<p>This is a bug fix so that the PATH won't break non-unix installs.</p>
<dl> 
<dt>Bug fixes</dt> 
<dd>Put the PATH inside the Unix section so it doesn't affect non-unix environments. Geoff Rowell</dd>
</dl> <h2>VERSION 6.33 (2012-09-01)</h2>
<dl> 
<dt>Improvements to Date::Manip::Delta</dt> 
<dd>Added convert method. This had been planned since 6.30, but based on a discussion with Henrique Martins, I moved it up in priority. <p>Cleaned up handling of delta field lengths (they are now only calculated once.</p> <p>Added cmp method. Henrique Martins</p> </dd> 
<dt>Bug fixes</dt> 
<dd>The language modules read from the DATA section, but I never closed the filehandle. This is fixed now. Patch by Doru Theodor Petrescu <p>Added better loading of DM5/DM6 modules. Evan Carroll (RT 78152)</p> <p>Added a secure PATH to TZ.pm for taint reasons. In response to Dan Pritts (RT 78566)</p> </dd> 
<dt>Time zone fixes</dt> 
<dd>Now supports timezones in files with spaces where there should be underscores. This occurs in RHEL desktop. Dan Pritts (RT 78566) <p>Newest zoneinfo data (tzdata 2012e)</p> </dd> 
<dt>Documentation fixes</dt> 
<dd>Minor fix. Henrique Martins</dd>
</dl> <h2>VERSION 6.32 (2012-06-01)</h2>
<dl> 
<dt>Modified Build.PL</dt> 
<dd>Build.PL now has better support for building (or not building) HTML files. Apparently this is slow on Windows. Patch provide by Manoj Kumar (RT 75118)</dd> 
<dt>Bug fixes</dt> 
<dd>Fixed a bug in business day calculations. Frederic Briere (RT 76336) <p>Fixed a bug where Delta/Recur objects weren't correctly created. Zsban Ambrus</p> <p>Fixed a bug where SetDate/ForceDate config variables could not be included in a file. Jerry Wilcox</p> </dd> 
<dt>Time zone fixes</dt> 
<dd>Newest zoneinfo data (tzdata 2012c).</dd> 
<dt>Documentation fixes</dt> 
<dd>Better support for UTF-8 in autogenerated language module pod files.</dd>
</dl> <h2>VERSION 6.31 (2012-03-01)</h2>
<dl> 
<dt>Added extended formats to printf method.</dt> 
<dd>These include the %&lt;A=NUM&gt;, %&lt;a=NUM&gt;, %&lt;v=NUM&gt;, %&lt;B=NUM&gt;, %&lt;b=NUM&gt;, %&lt;p=NUM&gt;, and %&lt;E=NUM&gt; formats. Chris Jackson</dd> 
<dt>Can now parse formats where the time and zone are not adjacent</dt> 
<dd>A string like 'Jan 21 17:13:27 2010 -0400' can now be parsed. Requested on perlmonks ('Can Date::Manip parse a unix timestamp' thread).</dd> 
<dt>Added PeriodTimeSep config variable.</dt> 
<dd>This allows you to use a period as a time separator. Ed Avis</dd> 
<dt>Holidays can be used as date strings</dt> 
<dd>You can now parse a holiday name in the Date::Manip::Date::parse method. For example, parse('Christmas'). Requested by Abigail.</dd> 
<dt>Added new recur modifiers</dt> 
<dd>Added WDn, IBD, and NBD modifiers.</dd> 
<dt>Added a new date format</dt> 
<dd>You can now parse '2nd day in May' formats. Randy Harmon</dd> 
<dt>More flexibility in parsing timezones with both offset and abbrev</dt> 
<dd>If you include both the offset and abbreviation in the timezone portion of a date, the parenthesis around the abbreviation are now optional, so you can parse both:  <pre>   -04:00 (EDT)
   -04:00 EDT
    </pre> <p>Requested by Steven Melendez.</p> </dd> 
<dt>Deltas now support fractional values.</dt> 
<dd>You can now use a delta of 1.5 days. Martin Thurn (RT 42699)</dd> 
<dt>Multiple holidays supported</dt> 
<dd>A date may now have multiple holidays. Keith Minkler</dd> 
<dt>Bug fixes</dt> 
<dd>Fixed a bug where abbreviations were not being examined case insensitively. Jurgen Muck <p>The Holidays section may be safely split across multiple config files. A bug prevented this from working before.</p> </dd> 
<dt>Language fixes</dt> 
<dd>The Norwegian translation was broken due to a typo in the language module. <p>Included complete documentation for each language.</p> <p>Fixed a couple problems with Danish. Nicholas Oxhaj</p> <p>Added Finnish (from a VERY old mail that I overlooked somehow). Iikka Virkkunen</p> <p>Cleaned up the values used by printf directives to give the expected result.</p> </dd> 
<dt>Documentation fixes</dt> 
<dd>Fixed a typo. Nicholas Bamber</dd>
</dl> <h2>VERSION 6.30 (2012-01-11)</h2>
<dl> 
<dt><b>(*) (!) Reworked deltas</b></dt> 
<dd>Much of the delta code was reworked. <p>The constraint that a day is treated as 24 hours was removed (by adding the concept of semi-exact deltas) to better handle daylight saving time calculations.</p> <p>Made cosmetic changes to which signs will be included in a delta to make the deltas more readable. Signs which are the same as the next higher field will be omitted, even if they cross set boundaries.</p> <p>Added support for non-normalized deltas. See the $no_normalize option for the parse and set methods.</p> <p>Removed limitations on subtract=2 not working with business calculations.</p> <p>Thanks to discussion on perlmonks, and RT 65774 that prompted me to do this. I'd been wanting to do it for some time, but the discussion on perlmonks made me realize that this needed to be much higher priority.</p> </dd> 
<dt><b>(!) Modified Delta_Format</b></dt> 
<dd>In conjunction with the above work, added the 'semi' mode to Delta_Format.</dd> 
<dt><b>(!) Removed some deprecated config variables</b></dt> 
<dd>The following config variables have been removed.  <pre>   GlobalCnf
   IgnoreGlobalCnf
   PersonalCnf
   PersonalCnfPath
   PathSep
   Internal
   DeltaSigns
   UpdateCurrTZ
   ConvTZ
   OldConfigFiles
   ResetWorkDay
    </pre> </dd> 
<dt>Time zone fixes</dt> 
<dd>Newest zoneinfo data (tzdata 2011n). RT 71595 <p>Corrects a bug where +0000 and -0000 offsets were not parsed correctly. Aaron Hall</p> <p>The zoneinfo data includes rules more than 20 years in the future, so we now store 30 years of future dates instead of 20 to catch these rules.</p> <p>When parsing the timezone portion of the date, timezone abbreviations now take higher precedence than zone names (since that is how timezone information is typically specified). That only impacts dates where the a timezone name is the same as an abbreviation, such as 'CET'.</p> <p>Previously, a date with CET in it was interpreted as in the CET timezone. Now it is interpreted as in a timezone with the CET abbreviation.</p> </dd> 
<dt>Better handling of undef in DM6</dt> 
<dd>The date/delta parsing routines in DM6 will now handle an undef argument without issuing a warning. Earl C. Ruby III</dd> 
<dt>Bug fixes</dt> 
<dd>Fixed a bug with the parse_format %f and %i formats. Tommi Rintala <p>Fixed a bug where the Date::Manip::Delta::set function didn't work to set the month value.</p> <p>Fixed a bug where parsing some dates near during a DST change failed.</p> <p>Minor bug fix when using Delta_Format. Prompted while investigating RT 41095.</p> </dd>
</dl> <h2>VERSION 6.25 (2011-08-31)</h2>
<dl> 
<dt>Relaxed one constraint in ISO 8601 dates</dt> 
<dd>A time separated by whitespace from the date can use a single digit hour. Yuming Philip Xiang</dd> 
<dt><b>(*) Set official removal dates for old config variables</b></dt> 
<dd>Config variables will be removed 2 years after they are deprecated (except for the TZ variable which, due to it's wide use, will be kept for 4 years).</dd> 
<dt>Time zone fixes</dt> 
<dd>Newest zoneinfo data (tzdata 2011i)</dd>
</dl> <h2>VERSION 6.24 (2011-06-13)</h2>
<dl> 
<dt>New features</dt> 
<dd>Spaces are ignored in the SetDate/ForceDate config values. Zsban Ambrus</dd> 
<dt>Bug fixes</dt> 
<dd>Fixed a bug where 'in one week' wasn't correctly parsed. E. M. Shtern <p>Fixed a bug where options passed in to the 'new' as a listref weren't handled properly. Zsban Ambrus</p> </dd> 
<dt>Time zone fixes</dt> 
<dd>Newest zoneinfo data (tzdata 2011g)</dd>
</dl> <h2>VERSION 6.23 (2011-04-15)</h2>
<dl> 
<dt><b>(!) Renamed one Date::Manip::Recur method</b></dt> 
<dd>The Date::Manip::Recur::base method has been renamed to basedate . The Date::Manip::Recur::base method should return the Date::Manip::Base object like all the other Date::Manip modules.</dd> 
<dt><b>(*) Reworked holidays defined as recurrences</b></dt> 
<dd>Improved dealing with the bootstrap problem of defining holidays, especially those that contain business day flags. Mike Tonks</dd> 
<dt>New features</dt> 
<dd>The printf function will now take multiple format strings and return a list of values. Zsban Ambrus</dd> 
<dt>Bug fixes</dt> 
<dd>Fixed a bug where GlobalCnf wasn't working. Peter Edwards <p>Improved error messages in a few cases.</p> <p>Fixed a bug where one invalid date/timezone check was ignored. Morten Bjornsvik</p> <p>Fixed a bug where '$base2 = new Date::Manip::Base $base1' wasn't working. RT 67143</p> <p>Fixed a bug where passing dates in to the Recur-&gt;dates method failed. RT 67144</p> <p>Fixed a bug where the mode wasn't being preserved correctly for a delta. RT 67150</p> <p>Fixed a bug in recurrences where a base date outside of a date range with a very uncommon recurrence format would not work correctly.</p> <p>Fixed a problem where the '%s' printf option didn't work in GMT. Jean-Michel Hiver</p> </dd> 
<dt>Time zone fixes</dt> 
<dd>Newest zoneinfo data (tzdata 2011f)</dd> 
<dt>Documentation fixes</dt> 
<dd>Fixed two bad recurrence examples in the documentation. Peter Edwards and Mike Tonks</dd>
</dl> <h2>VERSION 6.22 (2011-03-07)</h2>
<dl> 
<dt>Time zone fixes</dt> 
<dd>Newest zoneinfo data (tzdata 2011b) <p>Fixed a bug where the gmtoff method of getting the local timezone was broken. Martin Zinser.</p> <p>Fixed the 'env' method of determining the local time zone to allow the value to be an offset of seconds since UTC. This allows the VMS SYS$TIMEZONE_DIFFERENTIAL variable to work correctly. Martin Zinser.</p> <p>Removed the SYS$TIMEZONE_RULE method from VMS since the value stored there is not the name of a timezone (it's a rule in a non-standard format). Based on discussion with Martin Zinser.</p> <p>Improved the order in which aliases, abbreviations, etc., are tested to test current usage before non-current usage (there were a few cases where old usages were getting tested before current usage.</p> </dd> 
<dt>Language fixes</dt> 
<dd>The module will now die if a language module cannot be loaded (most likely due to a YAML::Syck issue). Based on discussion with Martin Zinser.</dd> 
<dt>Documentation fixes</dt> 
<dd>Added a sample config file document. Based on discussion with Rich Duzenbury.</dd>
</dl> <h2>VERSION 6.21 (2011-01-10)</h2>
<dl> 
<dt>New features</dt> 
<dd>Deltas may now contain spelled out numbers, so 'in 2 weeks' and 'in two weeks' will both work. Daniel Shahaf</dd> 
<dt>Bug fixes</dt> 
<dd>Fixed a bug where week_of_year didn't work in some cases. Chris Eveland. <p>Fixed a minor potential bug. Geraint Edwards.</p> </dd> 
<dt>Time zone fixes</dt> 
<dd>Updated windows time zone aliases. Daniel Harding</dd> 
<dt>Language fixes</dt> 
<dd>Added Norwegian. Glenn Sogn</dd>
</dl> <h2>VERSION 6.20 (2010-12-01)</h2>
<dl> 
<dt><b>(*) (!) Reworked recurrences</b></dt> 
<dd>Recurrences were reworked in a (slightly) backward incompatible way to improve their usefulness (and to make them conform to the expected results). Most recurrences will work the same as previously, but a few will differ. Most of this was suggested by Jay Jacobs. <p>A recurring event is now calculated relative to the base date, NOT relative to a previous event. For example, if a recurrence occurs every month, and the base date was Jan 31, then previously, recurring events would have been (in a non-leap year):</p>  <pre>   D(0)                   = Jan 31
   D(1)  = D(0) + 1 month = Feb 28
   D(2)  = D(1) + 1 month = Mar 28
   ...
    </pre> <p>The new behavior is:</p>  <pre>   D(0)                       = Jan 31
   D(1)  = D(0) + 1*(1 month) = Feb 28
   D(2)  = D(0) + 2*(1 month) = Mar 31
   ...
    </pre> <p>Previously, if a base date were not specified, it was not determined from the date range. Now, the start date of the date range acts as the base date.</p> <p>The meaning of the base date has changed slightly. It is much more meaningful and useful now.</p> <p>Added iterator functions. Daniel LaLiberte</p> <p>The RecurNumFudgeDays variable is no longer used and is deprecated.</p> </dd> 
<dt>Time zone fixes</dt> 
<dd>Newest zoneinfo data (tzdata 2010o)</dd>
</dl> <h2>VERSION 6.14 (2010-10-20)</h2>
<dl> 
<dt><b>(*) Date::Manip 5.xx fully integrated with 6.xx</b></dt> 
<dd>Date::Manip 5.xx and 6.xx are both installed automatically, and the correct one will be chosen.</dd> 
<dt>Bug fixes</dt> 
<dd>Fixed a bug where recurrence handling was broken. RT 62128</dd> 
<dt>Documentation fixes</dt> 
<dd>A lot of documentation was cleaned up to be easier to read, and better organized.</dd>
</dl> <h2>VERSION 6.13 (2010-10-13)</h2>
<dl> 
<dt>New features</dt> 
<dd>Added the input methods to Date::Manip::Date and Date::Manip::Delta. Ed Avis. <p>The 'date +%z' command will also be used to determine the timezone. Oliver Schulze</p> </dd> 
<dt>Bug fixes</dt> 
<dd>Several changes to try to get rid of a memory leaks reported in RT 54937. Huge thanks to BrowserUK on perlmonks for help. Unfortunately, it ended up being a bug in perl, and will only be resolved when that bug is fixed. See the Date::Manip::Problems document for more information.  <pre>   Reorganized Base/TZ to get rid of circular references.
   Added end blocks to clean some global variables.
   Got rid of switch/given structures.
    </pre> <p>Fixed a bug where an incomplete date with 'last' in it was causing an error. RT 60138</p> <p>Fixed a bug where 'Sunday, 9th Jan 1972' wasn't parsed correctly. RT 57832</p> </dd> 
<dt>Time zone fixes</dt> 
<dd>Fixed a bug where Zones.pm was generated with the abbreviations in the wrong order. Amish Chana.</dd> 
<dt>Language fixes</dt> 
<dd>French month abbreviations now support periods. Bernard Haerri</dd> 
<dt>Test fixes</dt> 
<dd>Added tests from RT 29655 to make sure that the problem never recurs.</dd> 
<dt>Documentation fixes</dt> 
<dd>Fixed documentation problem with the new_* methods in Date::Manip::Obj. Options must be passed in as \@opts rather than @opts. <p>Cleaned up some of the documentation.</p> </dd>
</dl> <h2>VERSION 6.12 (2010-09-27)</h2>
<dl> 
<dt><b>(!) IntCharSet config variable deprecated</b></dt> 
<dd>With better support for international character sets, the old IntCharSet config variable (which was a bandaid at best) is deprecated. Currently, the functionality still exists, but it will be removed at some point.</dd> 
<dt>New features</dt> 
<dd>Added the Encoding config variable. <p>Now supports parsing the EXIF date format. Rhesa Rozendaal</p> </dd> 
<dt>Bug fixes</dt> 
<dd>Fixed Build.PL to not require perl 5.010 since the distribution as a whole does not require that (and I want that fact to be in META.yml). <p>Fixed a bug where the Date::Manip::Date::set method was broken when setting individual fields. Helmut A. Bender</p> <p>Fixed a bug where set didn't work in Date::Manip::Delta. Patch provided in RT 59096.</p> </dd> 
<dt>Time zone fixes</dt> 
<dd>Newest zoneinfo data (tzdata 2010m)</dd> 
<dt>Language fixes</dt> 
<dd><b>(*) Converted all language files to UTF-8 and added rudimentary support for</b> <b>character encodings. Some assistance by Stephen Ostermiller.</b> <p>Fixed problem in Polish, Dutch. Stephen Ostermiller</p> <p>Extended support for 'nth' up to 53rd. Paco Regodon</p> <p>Added some corrections to German. Dieter Lange</p> </dd> 
<dt>Documentation fixes</dt> 
<dd>Clarified Date::Manip::Recur documentation based on RT 59132.</dd>
</dl> <h2>VERSION 6.11 (2010-04-30)</h2>
<dl> 
<dt>Bug fixes</dt> 
<dd>Fixed a problem in Build.PL that had an incorrect module requirement.</dd>
</dl> <h2>VERSION 6.10 (2010-04-29)</h2>
<dl> 
<dt><b>(*) Combined 5.xx and 6.xx releases into one distribution</b></dt> 
<dd>Because the automatic module management tools cpan/cpanp would try to upgrade Date::Manip to the most recent version, and the most recent version will only work if perl 5.10.0 or higher is installed, both the 5.xx and 6.xx releases are now combined into a single distribution. <p>This is described more fully in the Date::Manip::Problems document.</p> </dd> 
<dt><b>(!) Zones specified by offset</b></dt> 
<dd>In all operations involving time zones, the time zone must be determined. By default, it would take all of the information available (date, ISDST, etc.) and determine the most likely time zone. It would take every time zone that matched each piece of information, starting with those that matched in a standard time followed by those that matched in a daylight saving time. <p>When zones are specified by an offset, a standard time would always match since there are standard time zones that match all year long (the military time zones A-Z and the standard time zones of the form Etc/GMT+01). As a result, a daylight saving time match would never occur.</p> <p>Since (if the date falls during a daylight saving time period) you usually want to use a time zone that has that offset in daylight saving time, the default is now to check daylight saving time zones first, followed by standard times.</p> <p>See the Date::Manip::TZ manual (under the zone method) for more information.</p> </dd> 
<dt>Bug fixes</dt> 
<dd>Fixed a bug where Date_ConvTZ not working correctly with time zones specified by offset. Chris Butler <p>Fixed a bug where business mode calculations involving minutes was not handled correctly. Damien Moore</p> <p>Fixed a bug where business mode calculations failed in some cases. RT 56638</p> </dd> 
<dt>Time zone fixes</dt> 
<dd>Newest zoneinfo data (tzdata 2010i) <p>Changed Date::Manip::TZ::zone so &quot;dst&quot; is sometimes the default $dstflag. Based on the bug report by Chris Butler.</p> <p>OpenUNIX puts a colon at the start of some time zones. It's removed. Jean Hassler</p> </dd> 
<dt>Test fixes</dt> 
<dd>Converted tests to Test::Inter</dd> 
<dt>Documentation fixes</dt> 
<dd>Fixed a documentation bug in Date::Manip::TZ where &quot;stdonly&quot; was listed as the default value for $dstflag, but in actuality, &quot;std&quot; is the default.</dd>
</dl> <h2>VERSION 6.07 (2010-02-05)</h2>
<dl> 
<dt>Bug fixes</dt> 
<dd>Fixed bug in Date_TimeZone where it wasn't returning the time zone. Robert Eden</dd>
</dl> <h2>VERSION 6.06 (2010-02-05)</h2>
<dl> 
<dt>Bug fixes</dt> 
<dd>Minor bug where %Z printf format didn't always work. <p>Added support for 5pm back in (it was omitted accidentally). Mark Kennedy</p> <p>Fixed a minor warning. Morten Bjoernsvik</p> <p>Some additional speedups.</p> </dd> 
<dt>Time zone fixes</dt> 
<dd>Newest zoneinfo data (tzdata 2010b) <p>Added dm_zdump example script.</p> <p>Improved TZ::periods functionality</p> <p>Fixed bug in Date_ConvTZ where empty values weren't defaulting to local time zone. Robert Eden</p> <p>Fixed a couple of problems in the generated time zones for some odd cases (America/Resolute and Asia/Tehran).</p> </dd>
</dl> <h2>VERSION 6.05 (2009-12-09)</h2>
<dl> 
<dt><b>(!) </b><b>%z</b><b> format</b></dt> 
<dd>In Date::Manip 5.xx, the %z format in UnixDate printed the offset in the form -0500. In 6.00, I changed that to -05:00:00, but this broke RFC 822 compliance. <p>I've changed %z back to -0500, and introduced a new format (%N) which returns -05:00:00.</p> <p>Incidentally, this is the LAST unused letter, so I am now going to have to either stop adding formats, or add some extended format syntax. Not sure yet which, but this may involve a backwards incompatible change in the future.</p> </dd> 
<dt><b>(*) Significant speedups.</b></dt> 
<dd>Thanks to Moritz Lenz and BrowserUK on perlmonks for suggestions (and a number of other people on perlmonks for suggestions that I did not end up using, but which provided a great discussion).</dd> 
<dt>Bug fixes</dt> 
<dd>Fixed a bug in parse_date where the current time was getting used instead of the documented 00:00:00 <p>Bug fix where DateCalc didn't work with $mode in some cases.</p> <p>Fixed Makefile.PL/Build.PL to handle Win32::TieRegistry requirement.</p> <p>Changed %z printf behavior back to 5.xx and added %N format. Gilles Lamiral</p> <p>Added dm_date example script.</p> </dd> 
<dt>Time zone fixes</dt> 
<dd>Fixed bug where non-English Windows versions didn't get the time zone. Thanks to Rene Schickbauer for testing.</dd> 
<dt>Test fixes</dt> 
<dd>Reduced the precision of 1 test to avoid a rounding difference when using a perl compiled with uselongdouble. Andreas Koenig</dd>
</dl> <h2>VERSION 6.04 (2009-11-25)</h2>
<dl> 
<dt>Bug fixes</dt> 
<dd>Fixed a bug where events were not interpreted in the correct time zone if SetDate/ForceDate used.</dd>
</dl> <h2>VERSION 6.03 (2009-11-24)</h2>
<dl> 
<dt>Bug fixes</dt> 
<dd>Corrects a backward incompatibility with UnixDate. Rene Schickbauer</dd> 
<dt>Test fixes</dt> 
<dd>A couple more corrections to the tests.</dd>
</dl> <h2>VERSION 6.02 (2009-11-24)</h2>
<dl> 
<dt>Bug fixes</dt> 
<dd>Disabled curr_zone_methods when taint checking on. I believe that Date::Manip is completely taint friendly at this point.</dd> 
<dt>Test fixes</dt> 
<dd>A quick fix to make sure that the tests run correctly in other time zones.</dd>
</dl> <h2>VERSION 6.01 (2009-11-23)</h2>
<dl> 
<dt>Bug fixes</dt> 
<dd><b>(*) Fixed a bug where dates were sometimes getting the wrong time zone when</b> <b>SetDate/ForceDate in effect.</b></dd>
</dl> <h2>VERSION 6.00 (2009-11-23)</h2>
<dl> 
<dt>First release of the 6.xx series</dt> 
<dd>Date::Manip 6.00 is a total rethink of the module, and a nearly complete rewrite. Please refer to the Date::Manip::Changes5to6 document for a list of incompatible changes.</dd> 
<dt>Reorganization</dt> 
<dd><b>(*) Massive reorganization and near total rewrite.</b> <p><b>(*) Broke into several smaller modules</b></p> </dd> 
<dt>New Features</dt> 
<dd><b>(*) Full time zone support (using tzdata 2009s)</b> <p>Added some functionality (suggested by James Elson to improve setting the &quot;current time&quot;. Done with the ForceDate config variable.</p> <p><b>(*) Converted languages to YAML for much easier maintenance. Patch and</b> <b>suggestion provided by Evan Carroll</b></p> <p>Added much better formats for deltas. Suggested by Jim Hranicky.</p> <p>Borrowed the _FindWindowsTZName function from the DateTime-TimeZone module.</p> <p>Added SetDate config variable (based on a suggestion by Christian Campbell).</p> <p>Added parse_format which was first suggested by Kim Ryan.</p> </dd> 
<dt>Other changes</dt> 
<dd>Several config variables deprecated <p>Thanks to Jonathan Hogue for helping test Windows additions.</p> </dd> 
<dt>Bug fixes (correcting problems in the 5.xx releases)</dt> 
<dd>Fixed a bug where &quot;YYtoYYYY=c&quot; wouldn't work. <p>VMS bugfix to not call `date` command. Lane</p> <p>New Year's Day defined using a recurrence which might push the observed day to the previous year was broken. Reported by Jerry Wilcox.</p> </dd> 
<dt>Language fixes</dt> 
<dd>Fixed typo in Turkish translation. <p>Spelling fix in Dutch. Bart Van Loon</p> </dd> 
<dt>Additional credits</dt> 
<dd>I have received many suggestions over time which were automatically handled during the 6.00 rewrite. Although the changes weren't made because of the suggestions specifically, I wanted to acknowledge them since I appreciate the suggestions. <p>I believe the first person to suggest writing Date::Manip as an OO module was Eduard Derksen.</p> <p>Delta_Format initialization done outside of the function. Eric Boehm</p> <p>Added $subtract to calculation routines. First suggested by Steve Berlage.</p> <p>Added ability to set individual parts of the date (Date::Manip::Date::set). First suggested by Martin Thurn.</p> <p>UnixDate (i.e. Date::Manip::Date::printf) only calculates formats when they are needed. Eduard Derksen</p> <p>Parsing will skip some date/time formats if requested. This was first suggested by Eduard Derksen.</p> <p>It has been suggested several times to support multiple languages, multiple config files, or multiple sets of Date_Init options. These suggestions (by Meng Fang, Ed Avis, Christian Campbell, and perhaps others) were at the back of my mind as I developed the Date::Manip::Base class.</p> <p>The regular expressions are all i18n friendly in anticipation of much better support for localization. First suggested by Alex Kapranoff.</p> <p>Parsing a date ('today', 'Monday') gives a time of '00:00:00'. Suggested by Mark Aitchison.</p> <p>Working with fractional days was suggested by Peter van Hardenberg. This is implemented in Date::Manip::Base::day_of_year method.</p> </dd>
</dl> <h2>BUGS AND QUESTIONS</h2>
<p>Please refer to the Date::Manip::Problems documentation for information on submitting bug reports or questions to the author.</p> <h2>SEE ALSO</h2>
<p>Date::Manip - main module documentation</p> <h2>LICENSE</h2>
<p>This script is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Sullivan Beck (sbeck@cpan.org)</p>
