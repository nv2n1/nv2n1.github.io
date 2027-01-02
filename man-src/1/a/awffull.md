---
title: "awffull(1)"
name: "awffull"
section: "1"
letter: "a"
url: "/docs/linux/man/1-awffull/"
description: "AWFFull – A Webalizer Fork, Full o' features"
---

<p>AWFFull – A Webalizer Fork, Full o' features</p> <h2>SYNOPSIS</h2>
<pre><code>awffull
[...] [log-file]</code></pre><h2>DESCRIPTION</h2>
<p>AWFFull is a web server log analysis program based on The Webalizer. AWFFull produces usage statistics in HTML format for viewing with a browser. The results are presented in both columnar and graphical format, which facilitates interpretation. Yearly, monthly, daily and hourly usage statistics are presented, along with the ability to display usage by site, URL, referrer, user agent (browser), user name, search strings, entry/exit pages, and country (some information may not be available if not present in the log file being processed).</p>
<p>AWFFull supports the following log formats shown in the following variable list:</p>
<dl> 
<dt>CLF</dt> 
<dd>(common log format) log files</dd> 
<dt>Combined</dt> 
<dd>log formats as defined by NCSA and others, and variations of these which it attempts to handle intelligently</dd> 
<dt>xferlog</dt> 
<dd>wu-ftpd formatted log files allowing analysis of ftp servers, and squid proxy logs.</dd>
</dl>
<p><b>Note</b></p><p>Logs may also be compressed, via <b>gzip</b>. If a compressed log file is detected, it will be automatically uncompressed while it is read. Compressed logs must have the standard <b>gzip</b> extension of <i></i><i>.gz</i>.</p> <p>This documentation applies to AWFFull Version 3.8.2</p> <h2>CHANGES FROM WEBALIZER</h2>
<p>AWFFull is based on The Webalizer code and has a number of large and small changes. These include:</p>
<dl> 
<dt>•</dt> 
<dd>Beyond the raw statistics: Making use of published formulae to provide additional insights into site usage</dd> 
<dt>•</dt> 
<dd>GeoIP IP Address look-ups for more accurate country detection</dd> 
<dt>•</dt> 
<dd>Resizable graphs</dd> 
<dt>•</dt> 
<dd>Integration with GNU gettext allowing for ease of translations. Currently 32 languages are supported.</dd> 
<dt>•</dt> 
<dd>Display more than 12 months of the site history on the front page.</dd> 
<dt>•</dt> 
<dd>Additional page count tracking and sort by same.</dd> 
<dt>•</dt> 
<dd>Some minor visual tweaks, including Geolizer's use of Kb, Mb etc for Volumes</dd> 
<dt>•</dt> 
<dd>Additional Pie Charts for URL counts, Entry and Exit Pages, and Sites</dd> 
<dt>•</dt> 
<dd>Horizontal lines on graphs that are more sensible and easier to read</dd> 
<dt>•</dt> 
<dd>User Agent and Referral tracking is now calculated via PAGES not HITS</dd> 
<dt>•</dt> 
<dd>GNU style long command line options are now supported (eg <b>--help</b>)</dd> 
<dt>•</dt> 
<dd>Can choose what is a page by excluding ‘what isn't’ vs the original ‘what is’ method</dd> 
<dt>•</dt> 
<dd>Requests to the site being analysed are displayed with the matching referring URL</dd> 
<dt>•</dt> 
<dd>A Table of 404 Errors, and the referring URL can be generated</dd> 
<dt>•</dt> 
<dd>An external CSS file can be used with the generated html</dd> 
<dt>•</dt> 
<dd>Manual performance optimisation of the config file is now easier with a post analysis summary output</dd> 
<dt>•</dt> 
<dd>Specified IP Addresses can be assigned to a given country</dd> 
<dt>•</dt> 
<dd>Additional Dump options for detailed analysis with other tools</dd> 
<dt>•</dt> 
<dd>Lotus Domino v6 logs are now detected and processed</dd>
</dl>
<p>Additional changes and improvements are planned and undergoing implementation. See the TODO file for details.</p> <h2>NEW REPORT MEASUREMENTS</h2>
<p>With version 3.8.1 of AWFFull, several new measured results have been added to the detailed report monthly page.</p>
<dl> 
<dt>Single Access</dt> 
<dd>Single Access Pages - the only page seen within a given visit</dd> 
<dt>Stickiness</dt> 
<dd>How useful a given entry page is to draw Visitors deeper into your site</dd> 
<dt>Popularity</dt> 
<dd>The Ratio of Page Entries to Page Exits</dd>
</dl>
<p>These metrics can help towards improving insight in the usage of the processed web site. And hence allow the site owner to make positive change to make the site more useful to site visitors. All three metrics appear in the ‘Entry Pages’ Report. ‘Popularity’ is also on the ‘Exit Pages’ Report.</p>
<p>Single Access</p>
<p>More completely: ‘Single Access Pages’. This is a report on the number of times that a given page was the only page viewed within a Visit. Or in English, Someone came to your website. They only viewed one page. The number is the cumulative count of people who did this for that particular page. Why is this useful? Identifying those entry pages that don't draw visitors deeper into your site. Or seeing entry pages that shouldn't be entry pages. It's also a reality check against the next two values which are calculated from this number. The number generated should be a subset of the ‘Entry Page Views’ and/or ‘Exit Page Views’ metric. If it isn't? Let me know, we have a bug. :-)</p>
<p>Stickiness</p>
<p>Is calculated as 1 - (Single Access / Entry Page Views) expressed as a percentage. In essence Stickiness describes how useful a given entry page is to draw Visitors deeper into your site. The stickier the page, the more folk are caught by it. :-) The closer to 100% the better. Generally. Certain pages within YOUR website may not make sense to have a high stickiness or even &gt; 5%. This measurement is a clue to understanding how your site is used, it is not a rule. How is this useful? How and where are people entering your web site. Does that make sense? Should it be here or there? What can you change to fix this and hence improve their use of your website.</p>
<p>Popularity</p>
<p>Popularity is the Ratio of Page Entries to Page Exits. o If it equals 1.0? Then the number of visitors to your site who started with that page, equals the number who left at that page. o If greater then 1.0, then more people entered here then left. o If less then 0? More people left from here then entered. I personally find this metric one of the more useful &quot;At a Glance: How are Pages Performing&quot; metrics. One of the difficulties with using this particular metric is that certain numbers will NOT make sense for YOUR site. In that a natural exit page would expect to have a very low Popularity. It's an exit page, not an entry page. So if an exit page has a high popularity, then you have a real problem. Likewise, a low Popularity for an entry page is unlikely to be a Good Thing(tm).</p>
<p>&quot;Where &amp; Why?&quot; All three of these metrics are covered very nicely in Hack #58 from &quot;Web Site Measurement Hacks&quot; [1]. Which is where, credit where credit due, the inspiration to add these metrics came from.</p> <h2>RUNNING AWFFULL</h2>
<p>AWFFull is designed to be run from a Unix command line prompt or as a <a href="/docs/linux/man/8-crond/">crond</a>(8) job. There is no need to run with super-user privleges, and indeed, is preferable NOT to.</p>
<p>Once executed, the general flow of the program is:</p>
<p>A default configuration file is scanned for, <i>/etc/awffull/awffull.conf</i> and, if found, is used.</p>
<p>Any command line arguments given to the program are parsed. This may include the specification of one or more configuration files, which are processed at the time it is encountered.</p>
<p>It can be useful to have multiple config files. A master used for multiple sites, and individualised config files. Do be aware that last option set wins. So last config file, or if after a config file, command line options. Useful if you desire to send the output to an alternate directory.</p>
<p>If a log file was specified, it is opened and made ready for processing. If no log file was given, STDIN is used for input. If the log filename '-' is specified, STDIN will be forced.</p>
<p>If an output directory was specified, AWFFull changes to that directory in preparation for generating output. If no output directory was given, the current directory is used.</p>
<p>If no hostname was given, the program attempts to get the hostname using a <a href="/docs/linux/man/2-uname/">uname</a>(2) system call. If that fails, localhost is used.</p>
<p>A history file is searched for in the current directory (output directory) and read if found. This file keeps totals for previous months, which is used in the main index.html HTML document. Note: The file location can now be specified with the HistoryName configuration option.</p>
<p>If incremental processing was specified, a data file is searched for and loaded if found, containing the 'internal state' data of the program at the end of a previous run. Note: The file location can now be specified with the IncrementalName configuration option.</p>
<p>Main processing begins on the log file. If the log spans multiple months, a separate HTML document is created for each month. After main processing, the main index.html page is created, which has totals by month and links to each months HTML document.</p>
<p>A new history file is saved to disk, which includes totals generated by AWFFull during the current run.</p>
<p>If incremental processing was specified, a data file is written that contains the 'internal state' data at the end of this run.</p> <h2>INCREMENTAL PROCESSING</h2>
<p>Version 1.2x of The Webalizer added incremental run capability. Simply put, this allows processing large log files by breaking them up into smaller pieces, and processing these pieces instead. What this means in real terms is that you can now rotate your log files as often as you want, and still be able to produce monthly usage statistics without the loss of any detail. Basically, AWFFull saves and restores all internal data in a file named <i>awffull.current</i>. This allows the program to 'start where it left off' so to speak, and allows the preservation of detail from one run to the next. The data file is placed in the current output directory, and is a plain ASCII text file that can be viewed with any standard text editor. It's location and name may be changed using the IncrementalName configuration keyword.</p>
<p>Some special precautions need to be taken when using the incremental run capability of AWFFull. Configuration options should not be changed between runs, as that could cause corruption of the internal data stored. For example, changing the MangleAgents level will cause different representations of user agents to be stored, producing invalid results in the user agents section of the report. If you need to change configuration options, do it at the end of the month after normal processing of the previous month and before processing the current month. You may also want to delete the awffull.current file as well.</p>
<p>AWFFull also attempts to prevent data duplication by keeping track of the timestamp of the last record processed. This timestamp is then compared to current records being processed, and any records that were logged previous to that timestamp are ignored. This, in theory, should allow you to re-process logs that have already been processed, or process logs that contain a mix of processed/not yet processed records, and not produce duplication of statistics.</p>
<p>The only time this may break is if you have duplicate timestamps in two separate log files. Any records in the second log file that do have the same timestamp as the last record in the previous log file processed, will be discarded as if they had already been processed. There are lots of ways to prevent this however, for example, stopping the web server before rotating logs will prevent this situation, or using a tool such as cronolog (⟨http://cronolog.org/⟩). This setup also necessitates that you always process logs in chronological order, otherwise data loss will occur as a result of the timestamp compare.</p> <h2>REVERSE DNS LOOKUPS</h2>
<p>AWFFull no longer supports DNS lookups. Please use an external program such as DNShistory or DNSTran instead.</p>
<dl> 
<dt>•</dt> 
<dd>⟨http://www.summary.net/soft/dnstran.html⟩</dd> 
<dt>•</dt> 
<dd>⟨http://www.stedee.id.au/dnshistory⟩</dd>
</dl>
<p>With version 3.7.1 of AWFFull, GeoIP capability can be used for improved country detection.</p> <h2>COMMAND LINE OPTIONS</h2>
<p>AWFFull supports many different configuration options that will alter the way the program behaves and generates output. Most of these can be specified on the command line, while some can only be specified in a configuration file. The command line options are listed below, with references to the corresponding configuration file keywords. See also awffull.conf(5).</p>
<p>General Options</p>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display all available command line options and exit program</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Display program version and exit program</dd> 
<dt>-v --verbose</dt> 
<dd><b>Verbosity</b> Display debugging information for errors and warnings. Multiple v's will increase the amount of information displayed.</dd> 
<dt>--match_counts</dt> 
<dd>Display optimisation useful information pertaining to the number of matches against various Group, Hide and Ignore options.</dd> 
<dt>-i --ignore_history</dt> 
<dd><b>IgnoreHist</b> Ignore history. USE WITH CAUTION. This will cause AWFFull to ignore any previous monthly history file only. Incremental data (if present) is still processed.</dd> 
<dt>-p --preserve_state</dt> 
<dd><b>Incremental</b> Preserve internal data between runs.</dd> 
<dt>-T --timing</dt> 
<dd><b>TimeMe</b>. Force display of timing information at end of processing.</dd> 
<dt>-c --config=FILE</dt> 
<dd>Use configuration file FILE</dd> 
<dt>-n NAME</dt> 
<dd><b>HostName</b>. Use the hostname NAME.</dd> 
<dt>-o --output=DIR</dt> 
<dd><b>OutputDir</b>. Use output directory DIR.</dd> 
<dt>-t NAME</dt> 
<dd><b>ReportTitle</b>. Use NAME for report title.</dd> 
<dt>F --logtype=TYPE</dt> 
<dd><b>LogType</b>. Specify log type to be processed. Value can be one of: auto, clf, combined, domino, ftp or squid format. If not specified, will default to auto format. FTP logs must be in standard wu-ftpd xferlog format. A value of ‘auto’ states that the log format automatically ascertained.</dd> 
<dt>-f --fold</dt> 
<dd><b>FoldSeqErr</b>. Fold out of sequence log records back into analysis, by treating as if they were the same date/time as the last good record. Normally, out of sequence log records are simply ignored.</dd> 
<dt>-Y</dt> 
<dd><b>CountryGraph</b>. Suppress country graph.</dd> 
<dt>-G</dt> 
<dd><b>HourlyGraph</b>. Suppress hourly graph.</dd> 
<dt>-x NAME</dt> 
<dd><b>HTMLExtension</b>. Defines the HTML file extension to use on the created report files. If not specified, defaults to html. Do not include the leading period.</dd> 
<dt>-H</dt> 
<dd><b>HourlyStats</b>. Suppress hourly statistics.</dd> 
<dt>-L</dt> 
<dd><b>GraphLegend</b>. Suppress color coded graph legends.</dd> 
<dt>-l NUM</dt> 
<dd><b>GraphLines</b>. Use background lines. The number of lines and where to place are automatically calculated. For backwards compatibility, any number &gt; 0 enables. Use zero ('0') to disable the lines.</dd> 
<dt>-P NAME</dt> 
<dd><b>PageType</b>. Specify file extensions that are considered pages. Sometimes referred to as pageviews.</dd> 
<dt>-m NUM</dt> 
<dd><b>VisitTimeout</b>. Specify the Visit timeout period. Specified in number of seconds. Default is 1800 seconds (30 minutes). Sometimes referred to as sessions.</dd> 
<dt>-I NAME</dt> 
<dd><b>IndexAlias</b>. Use the filename name as an additional alias for index.</dd> 
<dt>-M NUM</dt> 
<dd><b>MangleAgents</b>. Mangle user agent names according to the mangle level specified by num. <p>Mangle levels are:</p> <p>5 - Browser name and major version</p> <p>4 - Browser name, major and minor version</p> <p>3 - Browser name, major version, minor version to two decimal places</p> <p>2 - Browser name, major and minor versions and sub-version</p> <p>1 - Browser name, version and machine type if possible</p> <p>0 - All information (left unchanged).</p> </dd> 
<dt>-g NUM</dt> 
<dd>GroupDomains. Automatically group sites by domain. The grouping level specified by num can be thought of as 'the number of dots' to display in the grouping. The default value of 0 disables any domain grouping.</dd>
</dl>
<p>Hide Options</p>
<dl> 
<dt>-a NAME</dt> 
<dd><b>HideAgent</b>. Hide user agents matching name.</dd> 
<dt>-r NAME</dt> 
<dd><b>HideReferrer</b>. Hide referrer matching name.</dd> 
<dt>-s NAME</dt> 
<dd><b>HideSite</b>. Hide site matching name.</dd> 
<dt>-X NAME</dt> 
<dd><b>HideAllSites</b>. Hide all individual sites (only display groups).</dd> 
<dt>-u NAME</dt> 
<dd><b>HideURL</b>. Hide URL matching name.</dd>
</dl>
<p>Table size options</p>
<dl> 
<dt>-A --top_agents=NUM</dt> 
<dd><b>TopAgents</b>. Display the top num user agents table.</dd> 
<dt>-R --top_refers=NUM</dt> 
<dd><b>TopReferrers</b>. Display the top num referrers table.</dd> 
<dt>-S --top_sites=NUM</dt> 
<dd><b>TopSites</b>. Display the top num sites table.</dd> 
<dt>-U --top_urls=NUM</dt> 
<dd><b>TopURLs</b>. Display the top num URL's table.</dd> 
<dt>-C --top_countries=NUM</dt> 
<dd><b>TopCountries</b>. Display the top num countries table.</dd> 
<dt>-e --top_entry=NUM</dt> 
<dd><b>TopEntry</b>. Display the top num entry pages table.</dd> 
<dt>-E --top_exit=NUM</dt> 
<dd><b>TopExit</b>. Display the top num exit pages table.</dd>
</dl>
<p>Other Options</p>
<dl> 
<dt>--use_geoip</dt> 
<dd>Enables the use of the Maxmind GeoIP capability for more accurate detection of countries. <p><i>NOTE! Do not enable GeoIP if you analyse files that</i> <i>have had the IP Address translated to a Fully Qualified Host Name.</i> <i>Use either raw IP Addresses and GeoIP, or Names and disable GeoIP.</i> <i>ie. Don't use GeoIP AND DNShistory.</i></p> </dd> 
<dt>--match_counts</dt> 
<dd>Display the various Group/Hide etc Match Counts. This option is ideal for optimisation of the awffull.conf file. Just be careful with optimising Agents in particular, as the order is typically important.</dd>
</dl> <h2>CONFIGURATION FILES</h2>
<p>See the awffull.conf(5) man page for complete details of all configuration options.</p>
<p>Configuration files are standard <a href="/docs/linux/man/7-ascii/">ASCII</a>(7) text files that may be created or edited using any standard editor.</p>
<p>Blank lines and lines that begin with a pound sign ('#') are ignored.</p>
<p>Any other lines are considered to be configuration lines, and have the form ‘Keyword Value’, where the ‘Keyword’ is one of the currently available configuration keywords (see awffull.conf(5)), and ‘Value’ is the value to assign to that particular option.</p>
<p>Any text found after the keyword up to the end of the line is considered the keyword's value, so you should not include anything after the actual value on the line that is not actually part of the value being assigned. The file <i>sample.conf</i> provided with the distribution contains lots of useful documentation and examples as well.</p>
<p>Certain &quot;Keywords&quot; will accept a 2nd value. In those situations, the first value may be enclosed in double quotes (&quot;) to allow for whitespace.</p> <h2>SEE ALSO</h2>
<p>awffull.conf(5)</p> <h2>BUGS</h2>
<p>None currently known. YMMV....</p>
<p>Report bugs to ⟨https://bugs.launchpad.net/awffull⟩, or use the email discussion list: &lt;awffull@stedee.id.au&gt;</p> <h2>NOTES</h2>
<p>In case it is not obvious: AWFFull is a play/pun on the word ‘awful’, and is pronounced the same way. Yes it was deliberate.</p> <h2>REFERENCES</h2>
<p>[1] Web Site Measurement Hacks. Eric T. Peterson (and others). O'Reilly. ISBN 0-596-00988-7.</p>
