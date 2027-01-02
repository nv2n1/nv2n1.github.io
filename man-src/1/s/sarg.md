---
title: "sarg(1)"
name: "sarg"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sarg/"
description: "sarg – Squid Analysis Report Generator"
---

<p>sarg – Squid Analysis Report Generator</p> <h2>SYNOPSIS</h2>
<pre><code>sarg [options] [logfile...]</code></pre><h2>DESCRIPTION</h2>
<p><b>sarg</b> is a log file parser and analyzer for the <b>Squid Web Proxy Cache</b>[1]. It allows you to view &quot;where&quot; your users are going to on the Internet.</p>
<p><b>sarg</b> generates reports in HTML with fields such as: users, IP Addresses, bytes, sites, and times. These HTML files can appear in your web server's directory for browsing by users or administrators. You may also have <b>sarg</b> email the reports to the Squid Cache administrator.</p>
<p><b>sarg</b> can read squid or Microsoft ISA access logs. Optionally, it can complement the reports with the log of a Squid filter/redirector such as <b>squidGuard</b>[2].</p> <h2>OPTIONS</h2>
<p>A summary of options is included below.</p>
<p><b>-h</b> <b>--help</b></p>
<p>Show summary of options.</p>
<p><b>-a hostname|ip address</b></p>
<p>Limits report to records containing the specified hostname/ip address</p>
<p><b>-b </b><b></b><i>filename</i></p>
<p>Enables UserAgent log and writes it to <i>filename</i>.</p>
<p><b>-c </b><b></b><i>filename</i></p>
<p>Read <i>filename</i> for a list of the web hosts to exclude from the report. See the section called “HOST EXCLUSION FILE”.</p>
<p><b>--convert</b></p>
<p>Convert a squid log file date/time field to a human-readable format. All the log files are read and output as one text on the standard output.</p>
<p><b>--css</b></p>
<p>Output, on the standard output, the internal css <b>sarg</b> inlines in the reports. You can redirect the output to a file of your choice and edit it. Then you can override the internal css with <i>external_css_file</i> in sarg.conf.</p><p>Using an external css can reduce the size of the report file. If you are short on disk space, you may consider exporting the css as explained above.</p> <p><b>-d </b><b></b><i>date</i></p>
<p>Use <i>date</i> to restrict the report to some date range during log file processing. Format for <i>date</i> is <b>dd/mm/yyyy-dd/mm/yyyy</b> or a single date <b>dd/mm/yyyy</b>. Date ranges can also be specified as <i>day-</i><i></i><b>n</b>, <i>week-</i><i></i><b>n</b>, or <i>month-</i><i></i><b>n</b> where <b>n</b> is the number of days, weeks or months to jump backward. Note that there is no spaces around the hyphen.</p>
<p><b>-e </b><b></b><i>email</i></p>
<p>Sends report to <i>email</i> (stdout for console).</p>
<p><b>-f </b><b></b><i>filename</i></p>
<p>Reads configuration from <i>filename</i>.</p>
<p><b>-g e|u</b></p>
<p>Sets date format in generated reports.</p><p>e = Europe -&gt; dd/mm/yy</p>
<p>u = USA -&gt; mm/dd/yy</p> <p><b>-i</b></p>
<p>Generates reports by user and ip address.</p>
<p><br/>
<b>Note</b>
<br/>
This requires the <i>report_type</i> option in config file to contain &quot;users_sites&quot;.</p> <p><b>--keeplogs</b></p>
<p>Don't delete any old report. It is equivalent to setting <b>--lastlog 0</b> but is provided for convenience.</p>
<p><b>-l </b><b></b><i>filename</i></p>
<p>Uses <i>filename</i> as the input log. This option can be repeated up to 255 times to read multiple files. If the files end with the extension .gz, .bz2 or .Z they are decompressed. If the file name is just <i>-</i>, the log file is read from standard input. In that case, it cannot be compressed.</p><p>This option is kept for compatibility with older versions of sarg but, starting with sarg 2.3, the log files may be named on the command line without the <b>-l</b> option. It allows the use of wildcards on the command line. Make sure you don't exceed the limit of 255 files.</p> <p><b>--lastlog </b><b></b><i>n</i></p>
<p>Limit the number of logs kept in the output directory to <i>n</i>. Any supernumerary report is deleted starting with the oldest report. The value of <i>n</i> must be positive or zero. A value of zero means no report should be deleted.</p>
<p><b>-L </b><b></b><i>filename</i></p>
<p>Reads a proxy redirector log file such as one created by squidGuard or Rejik. If you use this option, you may want to configure <i>redirector_log_format</i> in sarg.conf to match the output format of your web content filtering program. This option can be repeated up to 64 times to read multiple files.</p>
<p><b>-n</b></p>
<p>Enables ip address resolution.</p>
<p><b>-o </b><b></b><i>dir</i></p>
<p>Writes report in <i>dir</i>.</p>
<p><b>-p</b></p>
<p>Generates reports using ip address instead of userid.</p>
<p><b>-P </b><b></b><i>prefix</i> <b>--splitprefix </b><b></b><i>prefix</i></p>
<p>This option must be used with <b>--split</b>. If it is provided, the input log is split among several files each containing one day. The name of the output files is made of the <i>prefix</i> and the date formatted as -YYYY-MM-DD.</p><p>The output files are written in the output directory specified with <b>-o</b> or in the current directory.</p> <p><b>-r</b></p>
<p>Output the realtime report on the standard output and exit.</p>
<p><b>-s </b><b></b><i>string</i></p>
<p>Limits report to the site specified by <i>string</i> [eg. www.debian.org]</p>
<p><b>--split</b></p>
<p>Split the squid log file and output it as text on the standard output omitting the dates outside of the range specified by the <b>-d</b> parameter. If it is combined with <b>--convert</b> the dates are also converted to a human-readable format.</p><p>Combined with <b>-P</b>, the log is written in several files each containing one day of the original log.</p> <p><b>--statistics</b></p>
<p>Writes some statistics about the execution time. The statistics include the total execution time; the number of records read in the input log files and the time it took to read them; the number of records and users processed and the time it took to process them.</p>
<p><b>-t </b><b></b><i>string</i></p>
<p>Limits the records included in the report based on time-of-day. Format for <i>string</i> is <b>HH:MM</b> or <b>HH:MM-HH:MM</b>. The former reports only the requested time. The latter reports any entry falling within the requested range. This limit complement the limit imposed by option <b>-d</b>.</p>
<p><b>-u </b><b></b><i>user</i></p>
<p>Limits reports to <i>user</i> activities.</p>
<p><b>-v</b></p>
<p>Write sarg version and exit.</p>
<p><b>-w </b><b></b><i>dir</i></p>
<p>Store temporary files in <i>dir</i>. In fact, <b>sarg</b> stores its temporary files in the sarg subdirectory of <i>dir</i>. Be sure to set the HTML output directory to a place outside of the temporary directory or sarg may fail or delete the report when it completes its task.</p>
<p><b>-x</b></p>
<p>Writes debug messages to stdout</p>
<p><b>-z</b></p>
<p>Writes process messages to stdout.</p> <h2>HOST EXCLUSION FILE</h2>
<p>Sarg can be told to exclude visited hosts from the report by providing it with a file containing one host to exclude per line. The &quot;host&quot; may be one of the following:</p>

<p>•a full host name,</p>

<p>•a host name starting with a wildcard (*) to match any prefix,</p>

<p>•a single ip address,</p>

<p>•a subnet noted a.b.c.d/e.</p>
<p><b>Example 1. Example of a hosts exclusion file</b></p>
<p>*.google.com</p>
<p>10.0.0.0/8</p>
<p>Sarg cannot exclude IPv6 addresses at the moment.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-squid/">squid</a>(8)</p> <h2>AUTHORS</h2>
<p>This manual page was written by Luigi Gangitano&lt;gangitano@lugroma3.org&gt;, for the Debian GNU/Linux system (but may be used by others). Revised by Billy Newsom.</p>
<p>Currently maintained by Frédéric Marchal&lt;fmarchal@users.sourceforge.net&gt;.</p> <h2>AUTHORS</h2>
<p><b>Frédéric Marchal</b> &lt;fmarchal@users.sourceforge.net&gt;</p>
<p>Docbook version of the manual page</p>
<p><b>Billy Newsom</b></p>
<p>Revision of the manual page</p>
<p><b>Luigi Gangitano</b> &lt;gangitano@lugroma3.org&gt;</p>
<p>Author of the first manual page</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2012 Frédéric Marchal</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Squid Web Proxy Cache</dd>
</dl>
<p>http://www.squid-cache.org/</p>
<dl> 
<dt> 2.</dt> 
<dd>squidGuard</dd>
</dl>
<p>http://www.squidguard.org/</p>
