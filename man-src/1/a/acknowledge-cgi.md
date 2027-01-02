---
title: "acknowledge.cgi(1)"
name: "acknowledge-cgi"
section: "1"
letter: "a"
url: "/docs/linux/man/1-acknowledge-cgi/"
description: "acknowledge.cgi – Xymon CGI script to acknowledge alerts"
---

<p>acknowledge.cgi – Xymon CGI script to acknowledge alerts</p> <h2>SYNOPSIS</h2>
<pre><code>acknowledge.cgi?ACTION=action&amp;NUMBER=acknum&amp;DELAY=validity&amp;MESSAGE=text</code></pre><h2>DESCRIPTION</h2>
<p><b>acknowledge.cgi</b> is invoked as a CGI script via the acknowledge.sh CGI wrapper.</p>
<p>acknowledge.cgi is passed a QUERY_STRING environment variable with the ACTION, NUMBER, DELAY and MESSAGE parameters.</p>
 <h2>PARAMETERS</h2>
<p>ACTION is the action to perform. The only supported action is &quot;Ack&quot; to acknowledge an alert.</p>
<p>NUMBER is the number identifying the host/service to be acknowledged. It is included in all alert-messages sent out by Xymon.</p>
<p>DELAY is the time (in minutes) that the acknowledge is valid.</p>
<p>MESSAGE is an optional text which will be shown on the status page while the acknowledgment is active. You can use it to e.g. tell users not to contact you about the problem, or inform them when the problem is expected to be resolved.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>--no-pin</dt> 
<dd>acknowledge.cgi normally requires the user to enter the acknowledgment code received in an alert message. If you run it with this option, the user will instead get a list of the current non-green statuses, and he may send an acknowledge without knowing the code.  </dd> 
<dt>--no-cookies</dt> 
<dd>Normally, acknowledge.cgi uses a cookie sent by the browser to initially filter the list of hosts presented. If this is not desired, you can turn off this behaviour by calling acknowledge.cgi with the --no-cookies option. This would normally be placed in the CGI_ACK_OPTS setting in <i>cgioptions.cfg(5)</i>  </dd> 
<dt>--env=FILENAME</dt> 
<dd>Loads the environment defined in FILENAME before executing the CGI script.  </dd> 
<dt>--debug</dt> 
<dd>Enables debugging output.  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>$XYMONHOME/web/acknowledge_header</dt> 
<dd>HTML header file for the generated web page  </dd> 
<dt>$XYMONHOME/web/acknowledge_footer</dt> 
<dd>HTML footer file for the generated web page  </dd> 
<dt>$XYMONHOME/web/acknowledge_form</dt> 
<dd>Query form displayed when acknowledge.cgi is called with no parameters.  </dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt>XYMONHOME</dt> 
<dd>Used to locate the template files for the generated web pages.  </dd> 
<dt>QUERY_STRING</dt> 
<dd>Contains the parameters for the CGI script.  </dd>
</dl> <h2>BUGS</h2>
<p>When using alternate pagesets, hosts will only show up on the acknowledgment page if this is accessed from the primary page in which they are defined. So if you have hosts on multiple pages, they will only be visible for acknowledging from their main page which is not what you would expect.</p>
 <h2>SEE ALSO</h2>
<p>xymongen(1), hosts.cfg(5), xymonserver.cfg(5)</p>
