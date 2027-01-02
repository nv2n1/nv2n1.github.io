---
title: "datepage.cgi(1)"
name: "datepage-cgi"
section: "1"
letter: "d"
url: "/docs/linux/man/1-datepage-cgi/"
description: "datepage.cgi – Xymon CGI script to view pre-built reports by date"
---

<p>datepage.cgi – Xymon CGI script to view pre-built reports by date</p> <h2>SYNOPSIS</h2>
<pre><code>datepage.cgi?type={day,week,month} --url=URLPREFIX [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>datepage.cgi</b> is invoked as a CGI script via the datepage.sh CGI wrapper.</p>
<p>datepage.cgi is passed a QUERY_STRING environment variable with the type of time-selection that is desired: Either &quot;day&quot;, &quot;week&quot; or &quot;month&quot; can be requested. It will then generate a web form with appropriate day/week/month selection boxes, and based on the users' selection a resulting url is built from the URLPREFIX and the time selection. The browser is then redirected to this URL.</p>
<p>The URL is constructed from the URLPREFIX, the type-parameter, the value of the &quot;pagepath&quot; or &quot;host&quot; cookie, and the users' selection as follows:</p>

<dl> 
<dt>type=day</dt> 
<dd>The final URL is <b>URLPREFIX/daily/YEAR/MONTH/DAY/PAGEPATH</b>.  </dd> 
<dt>type=week</dt> 
<dd>The final URL is <b>URLPREFIX/weekly/YEAR/WEEK/PAGEPATH</b>.  </dd> 
<dt>type=month</dt> 
<dd>The final URL is <b>URLPREFIX/monthly/YEAR/MONTH/PAGEPATH</b>. <p>YEAR is the full year (4 digits, including century). MONTH is the two-digit number of the month (01..12). DAY is the number of the day in the month (01..31). WEEK is the ISO 8601:1988 week-number (01..53). PAGEPATH is the current value of the &quot;pagepath&quot; cookie if set; if it is not set but the &quot;host&quot; cookie is set, then this host is looked up in the hosts.cfg file and the page where this host is found is used for PAGEPATH. These two cookies are set by the default web-header templates supplied with Xymon.</p>  </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt>--url=URLPREFIX</dt> 
<dd>This specifies the initial part of the final URL. This option is required.  </dd> 
<dt>--hffile=FILENAME</dt> 
<dd>Specifies the template files (from $XYMONHOME/web/) to use. The default is &quot;--hffile=report&quot;.  </dd> 
<dt>--color=COLOR</dt> 
<dd>Sets the background color of the generated webpage. The default is blue.  </dd> 
<dt>--env=FILENAME</dt> 
<dd>Loads the environment defined in FILENAME before executing the CGI script.  </dd> 
<dt>--debug</dt> 
<dd>Enables debugging output.  </dd> 
<dt>$XYMONHOME/web/report_form_daily</dt> 
<dd>HTML form template for the date selection form when type=daily.  </dd> 
<dt>$XYMONHOME/web/report_form_weekly</dt> 
<dd>HTML form template for the date selection form when type=weekly.  </dd> 
<dt>$XYMONHOME/web/report_form_monthly</dt> 
<dd>HTML form template for the date selection form when type=monthly.  </dd> 
<dt>$XYMONHOME/web/report_header</dt> 
<dd>HTML header file for the generated web page  </dd> 
<dt>$XYMONHOME/web/report_footer</dt> 
<dd>HTML footer file for the generated web page  </dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt>XYMONHOME</dt> 
<dd>Used to locate the template files for the generated web pages.  </dd> 
<dt>QUERY_STRING</dt> 
<dd>Contains the parameters for the CGI script.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>xymongen(1), hosts.cfg(5), xymonserver.cfg(5)</p>
