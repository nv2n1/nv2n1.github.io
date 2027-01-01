---

title: "iostat2pcp(1)"
name: "iostat2pcp"
section: "1"
letter: "i"
url: "/docs/linux/man/1-iostat2pcp/"
description: "iostat2pcp – import iostat data and create a PCP archive"
---

<p><b>iostat2pcp</b> - import iostat data and create a PCP archive</p> <h2>SYNOPSIS</h2>
<pre><code>iostat2pcp [-v] [-S start] [-t interval] [-V version] [-Z timezone] infile outfile</code></pre><h2>DESCRIPTION</h2>
<p><b>iostat2pcp</b> reads a text file created with <b><a href="/docs/linux/man/1-iostat/">iostat</a></b>(1) (<i>infile</i>) and translates this into a Performance Co-Pilot (PCP) archive with the basename <i>outfile</i>. If <i>infile</i> is ``-'' then <i>iostat2pcp</i> reads from standard input, allowing easy preprocessing of the <i><a href="/docs/linux/man/1-iostat/">iostat</a></i>(1) output with <i><a href="/docs/linux/man/1-sed/">sed</a></i>(1) or similar.</p>
<p>The resultant PCP archive may be used with all the PCP client tools to graph subsets of the data using <b><a href="/docs/linux/man/1-pmchart/">pmchart</a></b>(1), perform data reduction and reporting, filter with the PCP inference engine <b><a href="/docs/linux/man/1-pmie/">pmie</a></b>(1), etc.</p>
<p>A series of physical files will be created with the prefix <i>outfile</i>. These are <i>outfile</i><b>.0</b> (the performance data), <i>outfile</i><b>.meta</b> (the metadata that describes the performance data) and <i>outfile</i><b>.index</b> (a temporal index to improve efficiency of replay operations for the archive). If any of these files exists already, then <b>iostat2pcp</b> will <b>not</b> overwrite them and will exit with an error message.</p>
<p>The first output sample from <i><a href="/docs/linux/man/1-iostat/">iostat</a></i>(1) contains a statistical summary since boot time and is ignored by <i>iostat2pcp</i>, so the first real data set is the second one in the <i><a href="/docs/linux/man/1-iostat/">iostat</a></i>(1) output.</p>
<p>The best results are obtained when <i><a href="/docs/linux/man/1-iostat/">iostat</a></i>(1) was run with its own <b>-t</b> flag, so each output sample is prefixed with a timestamp. Even better is <b>-t</b> with $<b>S_TIME_FORMAT=ISO</b> set in environment when <i><a href="/docs/linux/man/1-iostat/">iostat</a></i>(1) is run, in which case the timestamp includes the timezone.</p>
<p>Note that if $<b>S_TIME_FORMAT=ISO</b> is <b>not</b> used with the <b>-t</b> option then <i><a href="/docs/linux/man/1-iostat/">iostat</a></i>(1) may produce a timestamp controlled by <b>LC_TIME</b> from the locale that is in a format <i>iostat2pcp</i> cannot parse. The formats for the timestamp that <i>iostat2pcp</i> accepts are illustrated by these examples:</p>
<dl> 
<dt><b>2013-07-06T21:34:39+1000</b></dt> 
<dd>(for the $<b>S_TIME_FORMAT=ISO</b>).</dd> 
<dt><b>2013-07-06 21:34:39</b></dt> 
<dd>(for some of the European formats, e.g. de_AT, de_BE, de_LU and en_DK.utf8).</dd> 
<dt><b>06/07/13 21:34:39</b></dt> 
<dd>(for all of the $<b>LC_TIME</b> settings for English locales outside North America, e.g. en_AU, en_GB, en_IE, en_NZ, en_SG and en_ZA, and all the Spanish locales, e.g. es_ES, es_MX and es_AR).</dd>
</dl>
<p>In particular, note that some common North American $<b>LC_TIME</b> settings will <b>not</b> work with <i>iostat2pcp</i> (namely, en_US, POSIX and C) because they use the MM/DD format which may be incorrectly converted with the assumed DD/MM format. This is another reason to recommend setting $<b>S_TIME_FORMAT=ISO</b>.</p>
<p>If there are no timestamps in the input stream, <i>iostat2pcp</i> will try and deduce the sample interval if basic Disk data (<b>-d</b> option for <i><a href="/docs/linux/man/1-iostat/">iostat</a></i>(1)) is found. If this fails, then the <b>-t</b> option may be used to specify the sample <i>interval</i> in seconds. This option is ignored if timestamps are found in the input stream.</p>
<p>The <b>-S</b> option may be used to specify as start time for the first real sample in <i>infile</i>, where <i>start</i> must have the format HH:MM:SS. This option is ignored if timestamps are found in the input stream.</p>
<p>The <b>-V</b> option specifies the version for the output PCP archive. By default the archive version <b>$PCP_ARCHIVE_VERSION</b> (set to 3 in current PCP releases) is used, and the only values currently supported for <i>version</i> are 2 or 3.</p>
<p>The <b>-Z</b> option may be used to specify a timezone. It must have the format +HHMM (for hours and minutes East of UTC) or -HHMM (for hours and minutes West of UTC). Note in particular that <b>neither</b> the <b>zoneinfo</b> (aka Olson) format, e.g. Europe/Paris, nor the Posix <b>TZ</b> format, e.g. EST+5 is allowed for the <b>-Z</b> option. This option is ignored if ISO timestamps are found in the input stream. If the timezone is not specified and cannot be deduced, it defaults to ``UTC''.</p>
<p>Some additional diagnostic output is generated with the <b>-v</b> option.</p>
<p><b>iostat2pcp</b> is a Perl script that uses the PCP::LogImport Perl wrapper around the PCP <i>libpcp_import</i> library, and as such could be used as an example to develop new tools to import other types of performance data and create PCP archives.</p> <h2>OPTIONS</h2>
<p>The available command line options are:</p>
<dl> 
<dt><b>-S</b> <i>start</i></dt> 
<dd>Specify the <i>start</i> time for the first sample.</dd> 
<dt><b>-t</b> <i>interval</i></dt> 
<dd>Specify the sample <i>interval</i> in seconds.</dd> 
<dt><b>-v</b></dt> 
<dd>Print verbose output.</dd> 
<dt><b>-Z</b> <i>timezone</i></dt> 
<dd>Specify the <i>timezone</i> to use, see above.</dd>
</dl> <h2>CAVEATS</h2>
<p><b>iostat2pcp</b> requires <i>infile</i> to have been created by the version of <b><a href="/docs/linux/man/1-iostat/">iostat</a></b>(1) from <b>http://freshmeat.net/projects/sysstat</b>.</p>
<p><b>iostat2pcp</b> handles the <b>-c</b> (CPU), <b>-d</b> (Disk), <b>-x</b> (eXtended Disk) and <b>-p</b> (Partition) report formats (including their <b>-k</b>, <b>-m</b>, <b>-z</b> and <b>ALL</b> variants), but does not accommodate the <b>-n</b> (Network Filesystem) report format from <b><a href="/docs/linux/man/1-iostat/">iostat</a></b>(1); this is a demand-driven limitation rather than a technical limitation.</p> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-iostat/">iostat</a></b>(1), <b><a href="/docs/linux/man/1-pmchart/">pmchart</a></b>(1), <b><a href="/docs/linux/man/1-pmie/">pmie</a></b>(1), <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1), <b><a href="/docs/linux/man/1-sed/">sed</a></b>(1), <b>Date::Format</b>(3pm), <b>Date::Parse</b>(3pm), <b>PCP::LogImport</b>(3pm) and <b><a href="/docs/linux/man/3-logimport/">LOGIMPORT</a></b>(3).</p>
