---

title: "calamaris(1)"
name: "calamaris"
section: "1"
letter: "c"
url: "/docs/linux/man/1-calamaris/"
description: "calamaris – generate text and graphical statistics out of log files from Proxy-Cache-Servers"
---

<p><b>calamaris</b> - generate text and graphical statistics out of log files from Proxy-Cache-Servers</p>
 <h2>SYNOPSIS</h2>
<pre><code>cat log | calamaris [ --config-file .../calamaris.conf ] [ switches ]</code></pre><h2>DESCRIPTION</h2>
<p><b>Calamaris</b> is used to produce statistical output from <b>Squid</b>, <b>NetCache</b>, <b>Inktomi Traffic Server</b>, <b>Oops! proxy server</b>, <b>Compaq Tasksmart</b>, <b>Cisco Content Engines</b> or related Proxy log files. The resulting output can be ascii or html with or without graphic and with or without frames. It is possible to cache calculated data in a file to use them in later runs.</p>
<p>This manual page describes the options of <b>Calamaris</b> and gives a few examples.</p>
 <h2>OPTIONS</h2> <h3>Configuration File</h3>
<dl> 
<dt><i>--config-file file</i></dt> 
<dd> <p>Not all reports and modification can be made through command-line-switches. To use all options of Calamaris you´ll have to use the configuration file. You'll find the configuration-directives below, always inside of braces. Examples are in the calamaris.conf which should come with this package.</p>  </dd>
</dl> <h3>Reports</h3>
<dl> 
<dt><i>--all-useful-reports|-a</i></dt> 
<dd>extracts all useful reports available, <i>--all-useful-reports</i> equals <i>--size-distribution-report 10</i> <i>--domain-report 20</i> <i>--performance-report 60</i> <i>--requester-report 20</i> <i>--status-report</i> <i>--type-report 20</i> <i>--response-time-report</i> <i>--errorcode-distribution-report</i>  </dd> 
<dt><i>--domain-report|-d n ($domain_report)</i></dt> 
<dd>switches the top level and the second level report on. The data is derived from the URL. The output is limited by n. (-1 is unlimited)  </dd> 
<dt><i>--domain-report-limit n ($domain_report_limit)</i></dt> 
<dd>limit the domain-report to lines which have n or more requests.  </dd> 
<dt><i>--domain-report-n-level|-N n ($domain_report_n_level)</i></dt> 
<dd>All URL-Host reports will be switched from 2nd-level to n-level-reports. (-1 shows a full urlhost-report) <p><b>Note:</b> This option is only useful with activated domain-report.</p>  </dd> 
<dt><i>--errorcode-distribution-report ($errorcode_distribution_report)</i></dt> 
<dd>shows the Response code distribution over all objects  </dd> 
<dt><i>($object_freshness_report)</i></dt> 
<dd>shows the freshness of objects in your cache. <b>Calamaris</b> looks for freshness tags like 'TCP_HIT', 'TCP_REFRESH_MISS', ... and make statistics on it. With this information you can optimize the caching behaviour of your cache depending on the objects content type. E.g. squid admins could use this information to configure the refresh_pattern. This option needs more configuration in the configuration-file.  </dd> 
<dt><i>--peak-report|-p type ($peak_report)</i></dt> 
<dd>Measures the peaks of the Proxy usage in requests per second, per minute and per hour. It reports peaks for TCP, UDP and ALL requests. If set to <i>'old'</i> these values were calculated with the old slow method, if set to <i>'new'</i> the new faster (but still slow) method is used.  </dd> 
<dt><i>--performance-report|-P n ($performance_report)</i></dt> 
<dd>Shows the throughput of TCP requests for every n minutes.  </dd> 
<dt><i>--performance-report-adjust|-T n ($performance_report_adjust)</i></dt> 
<dd>Time: Adjust the Performancereport in minutes for non GMT-Timezoners.  </dd> 
<dt><i>--requester-report|-r n ($requester_report)</i></dt> 
<dd>Switches the UDP and TCP requester reports on. The output is limited by n. (-1 is unlimited)  </dd> 
<dt><i>--requester-report-no-dns-lookup|-n ($requester_report_no_dns_lookup)</i></dt> 
<dd>Switches the IP lookup for the requesters off.  </dd> 
<dt><i>--requester-report-use-user-info|-u ($requester_report_use_user_info)</i></dt> 
<dd>Switches the usage of eventually available ident information for requester reports on. <p><b>Warning:</b> This breaks the privacy of your users! (see PRIVACY-Section below)</p>  </dd> 
<dt><i>--requester-report-with-targets|-R n ($requester_report_with_targets)</i></dt> 
<dd>adds to each line of the requester report the requested URLs. The output is limited by n. (-1 is unlimited, and can result in very very long reports.) <p><b>Warning:</b> Using this option breaks the privacy of your users! (see PRIVACY-Section below)</p>  </dd> 
<dt><i>--response-time-report ($response_time_report)</i></dt> 
<dd>sums up the time distribution over all objects  </dd> 
<dt><i>(@response_time_report_interval)</i></dt> 
<dd>This array defines the time steps, which should be reported in the response-time-report.  </dd> 
<dt><i>--size-distribution-report|-D n ($size_distribution_report)</i></dt> 
<dd>shows size-based distribution of requested objects, smaller numbers result in more verbose reports. (choose 2, 10 or 100 for useful output.)  </dd> 
<dt><i>--status-report|-s ($status_report)</i></dt> 
<dd>alters the default behaviour of <b>Calamaris</b> and makes the status reports more verbose.  </dd> 
<dt><i>--type-report|-t n ($type_report)</i></dt> 
<dd>switches the content type and the file extension report on. The output is limited by n. (-1 is unlimited)  </dd> 
<dt><i>--type-report-ignore-case|-c ($type_report_ignore_case)</i></dt> 
<dd>Switch to case-insensitive. This is useful for the 'Requested extensions' report.  </dd>
</dl> <h3>Input</h3>
<dl> 
<dt><i>--input-format|-f type ($input_format)</i></dt> 
<dd>sets the type of input logfiles. If set to <p><i>'auto'</i> <b>Calamaris</b> tries to guess the input file format. This is the Default.</p> <p><b>Note:</b> If the first line of your input file is corrupted, <b>Calamaris</b> will stop with an error.</p> <p><i>'squid'</i> <b>Calamaris</b> expects native logfile derived from <b>Squid</b> V1.1.beta26-V2.x or <b>OOPS.</b></p> <p><i>'squid-extended'</i> <b>Calamaris</b> expects native logfile derived from <b>Squid</b> V1.1.alpha1-V2.x with <i>log_mime_hdrs</i> enabled or <b>Squid</b> with <b>Smartfilter-Patch</b> or squid-style logfiles out of <b>Cisco Content Engines.</b> (This only enables parsing of these kind of logfile, the additional data will be ignored.)</p> <p>(Logging of MIME-Headers breaks the privacy of your users! (see PRIVACY-Section below)</p> <p><i>'squid-old'</i> <b>Calamaris</b> expects native logfile derived from <b>Squid</b> V1.1.alpha1-V1.1.beta25.</p> <p><i>'nc'</i> <b>Calamaris</b> expects Logfiles from <b>NetCache</b> up to V4.x. (Please see the README on this.)</p> <p><i>'its'</i> <b>Calamaris</b> expects Logfiles from <b>Inktomi Traffic Server.</b></p> <p><i>'elff'</i> <b>Calamaris</b> expects Logfiles in Extended Logfile Format (i.e. from <b>Compaq Tasksmart,</b> <b>Novell Internet Caching System</b> or <b>NetCache</b> V5.x)</p> <p><i>'nse'</i> <b>Calamaris</b> expects Logfiles in Netscape Extended-1 or Netscape Extended-2 Logfile Format (from <b>Netscape/iPlanet/SunOne Proxy-Server</b> )</p>  </dd> 
<dt><i>--ipfilter-exclude IP/range ($ipfilter_exclude)</i></dt> 
<dd>all IPs are analyzed, except IP/range. Format: 1.1.1.1/32:1.1.2.0/24 or 1.1.1.1/255.255.255.255:1.1.2.0/255.255.255.0 <p>IP list separated by ':' This switch needs the perl Module NetAddr::IP.</p> <p><b>Warning:</b> This breaks the privacy of your users! (see PRIVACY-Section below)</p>  </dd> 
<dt><i>--ipfilter-include IP/range ($ipfilter_include)</i></dt> 
<dd>no IPs are analyzed, except IP/range. Format: see --ipfilter-exclude <p><b>Warning:</b> This breaks the privacy of your users! (see PRIVACY-Section below)</p>  </dd> 
<dt><i>--no-input|-z ($no_input)</i></dt> 
<dd>Switches reading from standard input off. You can use this to merge many cache files to one (see <i>--cache-input-file</i> and <i>--cache-output-file)</i> or to generate a report out of cache files.  </dd> 
<dt><i>--time-interval|-I t-t ($time_interval)</i></dt> 
<dd>defines which time-interval should be parsed. t has to be the format yyyymmddhhmmss (localtime) <p><b>Note:</b> omitting the beginning or ending date is allowed.</p>  </dd>
</dl> <h3>Output</h3>
<p>Standard output format is plain ascii with 80 chars width.</p>

<dl> 
<dt><i>($column1_color)</i></dt> 
<dd><i>($column2_color)</i> defines the colors for the columns in graphics. (only useful with <i>--output-format</i> graph)  </dd> 
<dt><i>($formats[n])</i></dt> 
<dd>Through the config-file you are able to modify the width of the report and alter the culomns that are displayed in the reports. n is the number of the report, as displayed by --help in the --show-reports-option.  </dd> 
<dt><i>--hostname|-H name ($hostname)</i></dt> 
<dd>The name for the title or subject of the output. If set to <i>'lookup'</i> <b>Calamaris</b> looks up the host name of the system its been run on.  </dd> 
<dt><i>--image-type ($image_type)</i></dt> 
<dd>Sets the image type to gif, png, jpeg, gd or gd2. Only useful when <i>--output-format graph</i> is set. The available images types are depending on your GD::Graph installation. Default is 'png'.  </dd> 
<dt><i>--logo|-l string ($logo)</i></dt> 
<dd>add a custom string to a HTML-Report. It'll be added to a table on the top of the output. <i>-l '&lt;A HREF=&quot;https://cord.de/&quot;&gt;&lt;IMG BORDER=0</i> SRC=&quot;https://cord.de/sites/default/files/cordlog2n.gif&quot; ALT=&quot;Cord&quot;&gt;&lt;/A&gt;' will add my logo with a link to the Report. <p><b>Note:</b> <i>--logo</i> works only in combination with <i>--output-format html or html-frame</i></p>  </dd> 
<dt><i>--meta|-M string ($meta)</i></dt> 
<dd>Meta: adds a custom string or the content of a file into the &lt;HEAD&gt; of a HTML-Report. Useful if you want to add Stylesheets or something to the Report. <p><b>Note:</b> <i>--meta</i> works only in combination with <i>--output-format html or html-frame</i></p>  </dd> 
<dt><i>--output-format|-F type[,type[,type[,...]]] ($output_format)</i></dt> 
<dd>Format: sets the format of the output-report. If set to <p><i>'mail'</i> adds a subject header to the beginning of the report.</p> <p><i>'html'</i> all output is given in html with tables. Can be combined with <i>'mail'</i> to send html mails.</p> <p><i>'html-frame'</i> all output is given in html frames with tables.</p> <p><i>'html-embed'</i> all output is given in html with tables without HTML-Headers. Useful for Server-Side-Includes.</p> <p><i>'graph'</i> enables graphics for html, html-embed or html-frame.</p> <p><i>'unformatted'</i> gives out the raw numbers separated by spaces. Useful for re-using the output in other scripts. If you use this along with <i>-U,</i> the byte values are calculated in the given Unit, and displayed without indication along with the numbers. the indication moves up to the header of the report.</p>  </dd> 
<dt><i>--output-path ($output_path)</i></dt> 
<dd>output calamaris statistics to /path. In case of graph output, the graphics destination is /path and the filename is index.html, else it is calamaris.txt. If <i>--output-path</i> is not given, all graphics are written to the working directory.  </dd> 
<dt><i>--output-file ($output_file)</i></dt> 
<dd>alter the filename of --output-path.  </dd> 
<dt><i>--output-file-prefix ($output_file_prefix)</i></dt> 
<dd>adds a prefix to <i>--output-file</i> <i>%t</i> is replaced by the timerange of the report, <i>%h</i> by the hostname (see <i>--hostname</i> )  </dd> 
<dt><i>--show-reports|-S n[,n[,n[,...]]] ($show_reports)</i></dt> 
<dd>Show: Shows only the defined reports in the specified order. Default is to display the reports as they are defined through the report-switches above. The following numbers are defined:  </dd>
</dl>
<p>0 Summary</p>
<p>1 Incoming request peak per protocol</p>
<p>2 Incoming transfer volume peak per protocol</p>
<p>3 Incoming requests by method</p>
<p>4 Incoming UDP-requests by status</p>
<p>5 Incoming TCP-requests by status</p>
<p>6 Outgoing requests by status</p>
<p>7 Outgoing requests by destination</p>
<p>8 Request-destinations by 2ndlevel-domain</p>
<p>9 Request-destinations by toplevel-domain</p>
<p>10 TCP-Request-protocol</p>
<p>11 Requested content-type</p>
<p>12 Requested extensions</p>
<p>13 Incoming UDP-requests by host</p>
<p>14 Incoming TCP-requests by host</p>
<p>15 Size Distribution Diagram</p>
<p>16 Performance in n minute steps</p>
<p>17 UDP-Request duration distribution in msec</p>
<p>18 TCP-Request duration distribution in msec</p>
<p>19 UDP Response code distribution</p>
<p>20 TCP Response code distribution</p>
<p><b>Note:</b> Using this doesn't make <b>Calamaris</b> any faster, the internal calculations will be done as the report-switches were set (see above).</p>

<dl> 
<dt><i>--sort-order|-O ($sort_order)</i></dt> 
<dd>Changes the sort order in the reports to request size, default is sorting by number of requests.  </dd> 
<dt><i>($text_color)</i></dt> 
<dd>defines the colors for text/axis/legend/labels in graphics. (only useful with <i>--output-format graph</i> )  </dd> 
<dt><i>--unit|-U string ($unit)</i></dt> 
<dd>You can define this to K(ilo), M(ega), G(iga) or T(era) for the Byte-units.  </dd> 
<dt><i>($width)</i></dt> 
<dd>defines the width of the graphics. height is calculated from this with a 3:2-ratio. (only useful with <i>--output-format graph</i> )  </dd> 
<dt><i>($x_scale)</i></dt> 
<dd>defines how many datasets should be drawn on the graph. 30 is a good value, but you can play with this. if $x_scale gets to big, you're on your own ;-)  </dd> 
<dt><i>--generate-index ($generate_index)</i></dt> 
<dd>generates an index for all reports that match <i>--output-file-prefix.</i>  </dd>
</dl> <h3>Caching</h3>
<dl> 
<dt><i>--cache-input-file|-i file ($cache_input_file)</i></dt> 
<dd>You can reuse a cache file generated with <i>--cache-output-file file</i> to add old data to a new report. Several files can be separated with a ':'. <p><b>Note:</b> if you use more than one cache file, make sure they are chronologicaly ordered (oldest first).</p> <p><b>Note:</b> if you reuse cache-files, which were not created with <i>-d -1 -r -1 -t -1 -R -1</i> the number of 'others' would be wrong everywhere. In this case the number of 'others' are omitted.</p>  </dd> 
<dt><i>--cache-output-file|-o file ($cache_output_file)</i></dt> 
<dd><b>Calamaris</b> stores a summary of the computed information in <i>file</i> and you can reuse it at a later time with <i>--cache-input-file</i> <p><b>Note:</b> The output file can be the same as the input file: it is simply overwritten after reading the data. It is not recommended to change the options between different runs if you include older data as this can result in strange measurements.</p>  </dd>
</dl> <h3>Misc</h3>
<dl> 
<dt><i>--benchmark|-b n ($benchmark)</i></dt> 
<dd>benchmark: A switch for the impatient as it prints a '#' for every n parsed lines.  </dd> 
<dt><i>--copyright|-C</i></dt> 
<dd>Prints the copyright information of <b>Calamaris</b>  </dd> 
<dt><i>--help|-h</i></dt> 
<dd>Prints a brief description of the command line options.  </dd> 
<dt><i>--version|-V</i></dt> 
<dd>Prints out the Version-Number.  </dd>
</dl> <h3>Debug</h3>
<dl> 
<dt><i>--dump-loop|-L</i></dt> 
<dd>prints the internal loop to STDERR. (for Debugging)  </dd> 
<dt><i>($test)</i></dt> 
<dd>activates some small tests for the programmer.  </dd> 
<dt><i>--verbose|-v ($verbose)</i></dt> 
<dd>print more information about what is Calamaris is doing and believing.  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>This example mails the daily statistics to root:</dt> 
<dd>cat /var/log/squid/access.log | nice -39 <b>calamaris</b> <i>--all-useful-reports</i> <i>--hostname</i> &quot;daily worf&quot; <i>--output-format</i> mail | mail root  </dd> 
<dt>This one only caches a summary for later use:</dt> 
<dd>cat /var/log/squid/access.log | <b>calamaris</b> --all-useful-reports --cache-output-file daily.`date +&quot;%w&quot;` &gt; /dev/null  </dd> 
<dt>You can then use the caches to have weekly statistics:</dt> 
 
<dt>if [ $DAYOFWEEK = &quot;0&quot; ]; then</dt> 
<dd><b>calamaris</b> --all-useful-reports --cache-input-file daily.1:daily.2:daily.3:daily.4:daily.5:daily.6:daily.0 --no-input --output-format mail --hostname &quot;weekly worf&quot; | mail root ;</dd> 
<dt>fi</dt> 

</dl> <h2>BUGS</h2>
<p>If you have a problem with <b>Calamaris</b> , please make sure that you use the recent version of <b>Calamaris</b> (see VERSION below). Also check that your proxy works correctly and doesn't produce invalid Logfiles. (see the README for buglist and pointers.)</p>
<p>If you're sure that you've encountered a bug in <b>Calamaris</b> please report it to Calamaris-bug@cord.de. This also applies if <b>Calamaris</b> itself says 'please report this'.</p>
 <h2>PRIVACY</h2>
<p><b>Calamaris</b> can be (mis-)used to track what users are requesting.</p>
<p>So please read the following and think about it, before using <b>Calamaris</b> to be the <i>Big Brother.</i></p>

<dl> 
<dt>-</dt> 
<dd>If you don't trust your users than there is something more wrong than the loss of productivity.  </dd> 
<dt>-</dt> 
<dd>Squid has some nice acl-mechanisms. If you think that your users don't use the net properly, don't let them use it. (You can also open the net at specific times or to specific sites, if you want.)  </dd> 
<dt>-</dt> 
<dd>If you still want to use <b>Calamaris</b> that way, let your vict^Wusers know, that they'll be monitored. (in Germany you have to let them know!)  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-squid/">squid</a>(8)</b></p>
 <h2>AUTHOR</h2>
<p>Cord Beermann &lt;Cord@Wunder-Nett.org&gt;, Michael Pophal &lt;michael.pophal@nefkom.net&gt;. There are also a lot of people who contributed code, gave ideas or requested features. Look them up in the executable.</p>
<p>This man page was written by Philipp Frauenfelder &lt;pfrauenf@debian.org&gt;, maintainer of the Debian package. Maintenance is now taken over by Cord Beermann.</p>
 <h2>VERSION</h2>
<p>Version of this manpage: $Id: calamaris.1,v 3.1 2006-03-19 17:52:48 cord Exp $</p>
<p>It describes the usage of Calamaris V3.0 and later.</p>
<p>Information about new releases, mailing lists, and other related issues can be found from the <b>Calamaris</b> home page at URL https://Calamaris.Cord.de/</p>
 <h2>WARRANTY</h2>
<p><b>Calamaris</b> comes with &quot;absolutely no warranty&quot;.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 1997-2006, 2013, 2015, 2017, 2021 Cord Beermann</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>(If you modify and want to publish it under the name <b>Calamaris</b> , please ask me. I don't want to confuse the 'audience' with many different versions of the same name and/or Version number. (This is not part of the license, it is only a favour i asked of you.))</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 59 Temple Place - Suite 330, Boston, MA 02111-1307, USA.</p>
