---
title: "report.cgi(1)"
name: "report-cgi"
section: "1"
letter: "r"
url: "/docs/linux/man/1-report-cgi/"
description: "report.cgi – CGI front-end to xymongen reporting"
---

<p>report.cgi – CGI front-end to xymongen reporting</p> <h2>SYNOPSIS</h2>
<pre><code>report.cgi [--noclean] [xymongen-options]</code></pre><h2>DESCRIPTION</h2>
<p><b>report.cgi</b> is invoked as a CGI script via the report.sh CGI wrapper. It triggers the generation of a Xymon availability report for the timeperiod specified by the CGI parameters.</p>
<p>report.cgi is passed a QUERY_STRING environment variable with the following parameters:</p>
<p> <br/> start-mon (Start month of the report) <br/> start-day (Start day-of-month of the report) <br/> start-yr (Start year of the report) <br/> end-mon (End month of the report) <br/> end-day (End day-of-month of the report) <br/> end-yr (End year of the report) <br/> style (Report style)</p>
<p>The following non-standard parameters are handled by the xymongen version of report.cgi:</p>
<p> <br/> suburl (Page in report to go to, if not the top page)</p>
<p>The &quot;month&quot; parameters must be specified as the three-letter english month name abbreviation: Jan, Feb, Mar ...</p>
<p>Start- and end-days are in the range 1..31; the start- and end-year must be specified including century (e.g. &quot;2003&quot;).</p>
<p>End-times beyond the current time are silently replaced with the current time.</p>
<p>The generated report will include data for the start- and end-days, i.e. the report will begin at 00:00:00 of the start-day, and end at 23:59:59 of the end-day.</p>
<p>The &quot;style&quot; parameter is passed directly to <i>xymongen(1)</i> and should be &quot;crit&quot;, &quot;non-crit&quot; or &quot;all&quot;. Other values result in undefined behaviour.</p>
<p>All of the processing involved in generating the report is done by invoking <i>xymongen(1)</i> with the proper &quot;--reportopts&quot; option.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>--noclean</dt> 
<dd>Do not clean the XYMONREPDIR directory of old reports. Makes the report-tool go a bit faster - instead, you can clean up the XYMONREPDIR directory e.g. via a cron-job.  </dd> 
<dt>--env=FILENAME</dt> 
<dd>Load the environment from FILENAME before executing the CGI.  </dd> 
<dt>xymongen-options</dt> 
<dd>All other options passed to report.cgi are passed on to the <i>xymongen(1)</i> program building the report files.  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>$XYMONHOME/web/report_header</dt> 
<dd>HTML template header for the report request form  </dd> 
<dt>$XYMONHOME/web/report_footer</dt> 
<dd>HTML template footer for the report request form  </dd> 
<dt>$XYMONHOME/web/report_form</dt> 
<dd>HTML template report request form  </dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt>XYMONGENREPOPTS</dt> 
<dd>xymongen options passed by default to the report.cgi. This happens in the report.sh wrapper.</dd> 
<dt>XYMONHOME</dt> 
<dd>Home directory of the Xymon server installation</dd> 
<dt>XYMONREPDIR</dt> 
<dd>Directory where generated reports are stored. This directory must be writable by the userid executing the CGI script, typically &quot;www&quot;, &quot;apache&quot; or &quot;nobody&quot;. Default: $XYMONHOME/www/rep/</dd> 
<dt>XYMONREPURL</dt> 
<dd>The URL prefix to use when accessing the reports via a browser. Default: $XYMONWEB/rep   </dd>
</dl> <h2>SEE ALSO</h2>
<p>xymongen(1), hosts.cfg(5), xymonserver.cfg(5)</p>
