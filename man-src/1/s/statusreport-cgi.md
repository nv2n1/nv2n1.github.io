---
title: "statusreport.cgi(1)"
name: "statusreport-cgi"
section: "1"
letter: "s"
url: "/docs/linux/man/1-statusreport-cgi/"
description: "statusreport.cgi – CGI program to report a status for a group of servers"
---

<p>statusreport.cgi – CGI program to report a status for a group of servers</p> <h2>SYNOPSIS</h2>
<pre><code>statusreport.cgi --column=COLUMNNAME [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>statusreport.cgi</b> is a CGI tool to generate a simple HTML report showing the current status of a single column for a group of Xymon hosts.</p>
<p>E.g. You can use this report to get an overview of all of the SSL certificates that are about to expire.</p>
<p>The generated webpage is a simple HTML table, suitable for copying into other documents or e-mail.</p>
<p>statusreport.cgi runs as a CGI program, invoked by your webserver. It is normally run via a wrapper shell-script in the CGI directory for Xymon.</p>
 <h2>EXAMPLES</h2>
<p>The Xymon installation includes two web report scripts using this CGI tool: The <b>certreport.sh</b> script generates a list of SSL server certificates that are yellow or red (i.e. they will expire soon); and the <b>nongreen.sh</b> script generates a report of all statuses that are currently non-green. These can be accessed from a web browser through a URL referencing the script in the Xymon CGI directory (e.g. &quot;/xymon-cgi/xymon-nongreen.sh&quot;).</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>--column=COLUMNNAME</dt> 
<dd>Report the status of the COLUMNNAME column.  </dd> 
<dt>--all</dt> 
<dd>Report the status for all hosts known to Xymon. By default, this tool reports only on the hosts found on the current page from where the CGI was invoked (by looking at the &quot;pagepath&quot; cookie).  </dd> 
<dt>--filter=CRITERIA</dt> 
<dd>Only report on statuses that match the CRITERIA setting. See the <i>xymon(1)</i> man-page - in the &quot;xymondboard&quot; command description - for details about specifying filters.  </dd> 
<dt>--heading=HTML</dt> 
<dd>Defines the webpage heading - i.e. the &quot;title&quot; tag in the generated HTML code.  </dd> 
<dt>--show-column</dt> 
<dd>Include the column name in the display.  </dd> 
<dt>--show-colors</dt> 
<dd>Show the status color on the generated webpage. The default is to not show the status color.  </dd> 
<dt>--no-colors</dt> 
<dd>Do not include text showing the current color of each status in the report. This is the default.  </dd> 
<dt>--show-summary</dt> 
<dd>Show only a summary of the important lines in the status message. By default, the entire status message appears in the generated HTML code. This option causes the first non-blank line of the status message to be shown, and also any lines beginning with &quot;&amp;COLOR&quot; which is used by many status messages to point out lines of interest (non-green lines only, though).  </dd> 
<dt>--show-message</dt> 
<dd>Show the entire message on the webpage. This is the default.  </dd> 
<dt>--link</dt> 
<dd>Include HTML links to the host &quot;info&quot; page, and the status page.  </dd> 
<dt>--embedded</dt> 
<dd>Only generate the HTML table, not a full webpage. This can be used to embed the status report into an external webpage.  </dd> 
<dt>--env=FILENAME</dt> 
<dd>Load the environment from FILENAME before executing the CGI.  </dd> 
<dt>--area=NAME</dt> 
<dd>Load environment variables for a specific area. NB: if used, this option must appear before any --env=FILENAME option.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>xymon(7)</p>
