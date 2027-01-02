---
title: "alerts.cfg(5)"
name: "alerts-cfg"
section: "5"
letter: "a"
url: "/docs/linux/man/5-alerts-cfg/"
description: "alerts.cfg – Configuration for for xymond_alert module"
---

<p>alerts.cfg – Configuration for for xymond_alert module</p>
 <h2>SYNOPSIS</h2>
<pre><code>~xymon/server/etc/alerts.cfg</code></pre><h2>DESCRIPTION</h2>
<p>The alerts.cfg file controls the sending of alerts by Xymon when monitoring detects a failure.</p>
 <h2>FILE FORMAT</h2>
<p>The configuration file consists of <b>rules</b>, that may have one or more <b>recipients</b> associated. A recipient specification may include additional rules that limit the circumstances when this recipient is eligible for receiving an alert.</p>
<p>Blank lines and lines starting with a hash mark (#) are treated as comments and ignored. Long lines can be broken up by putting a backslash at the end of the line and continuing the entry on the next line.</p>
 <h2>RULES</h2>
<p>A rule consists of one of more filters using these keywords:</p>
<p><b>PAGE=targetstring</b> Rule matching an alert by the name of the page in Xymon. This is the path of the page as defined in the hosts.cfg file. E.g. if you have this setup:</p>
<dl> 
 
<dd> <pre>page servers All Servers
subpage web Webservers
10.0.0.1 www1.foo.com
subpage db Database servers
10.0.0.2 db1.foo.com</pre> </dd>
</dl>
<p>Then the &quot;All servers&quot; page is found with <b>PAGE=servers</b>, the &quot;Webservers&quot; page is <b>PAGE=servers/web</b> and the &quot;Database servers&quot; page is <b>PAGE=servers/db</b>. Note that you can also use regular expressions to specify the page name, e.g. <b>PAGE=%.*/db</b> would find the &quot;Database servers&quot; page regardless of where this page was placed in the hierarchy.</p>
<p>The PAGE name of top-level page is an empty string. To match this, use <b>PAGE=%^$</b> to match the empty string.</p>

<p><b>EXPAGE=targetstring</b> Rule excluding an alert if the pagename matches.</p>
<p><b>DISPLAYGROUP=groupstring</b> Rule matching an alert by the text of the display-group (text following the group, group-only, group-except heading) in the hosts.cfg file. &quot;groupstring&quot; is the text for the group, stripped of any HTML tags. E.g. if you have this setup:</p>
<dl> 
 
<dd> <pre>group Web
10.0.0.1 www1.foo.com
10.0.0.2 www2.foo.com
group Production databases
10.0.1.1 db1.foo.com</pre> </dd>
</dl>
<p>Then the hosts in the Web-group can be matched with <b>DISPLAYGROUP=Web</b>, and the database servers can be matched with <b>DISPLAYGROUP=&quot;Production databases&quot;</b>. Note that you can also use regular expressions, e.g. <b>DISPLAYGROUP=%database</b>. If there is no group-setting for the host, use &quot;DISPLAYGROUP=NONE&quot;.</p>
<p><b>EXDISPLAYGROUP=groupstring</b> Rule excluding a group by matching the display-group string.</p>
<p><b>HOST=targetstring</b> Rule matching an alert by the hostname.</p>
<p><b>EXHOST=targetstring</b> Rule excluding an alert by matching the hostname.</p>
<p><b>SERVICE=targetstring</b> Rule matching an alert by the service name.</p>
<p><b>EXSERVICE=targetstring</b> Rule excluding an alert by matching the service name.</p>
<p><b>GROUP=groupname</b> Rule matching an alert by the group name. Groupnames are assigned to a status via the GROUP setting in the analysis.cfg file.</p>
<p><b>EXGROUP=groupname</b> Rule excluding an alert by the group name. Groupnames are assigned to a status via the GROUP setting in the analysis.cfg file.</p>
<p><b>CLASS=classname</b> Rule matching an alert by the class that the host belongs to. By default, the classname is the operating system name; you can set another class either in <i>hosts.cfg(5)</i> using the CLASS tag, or a client running on the server can set the class (via a parameter to the client startup-script).</p>
<p><b>EXCLASS=classname</b> Rule excluding an alert by the class name.</p>
<p><b>COLOR=color[,color]</b> Rule matching an alert by color. Can be &quot;red&quot;, &quot;yellow&quot;, or &quot;purple&quot;. The forms &quot;!red&quot;, &quot;!yellow&quot; and &quot;!purple&quot; can also be used to NOT send an alert if the color is the specified one.</p>
<p><b>TIME=timespecification</b> Rule matching an alert by the time-of-day. This is specified as the DOWNTIME timespecification in the hosts.cfg file.</p>
<p><b>EXTIME=timespecification</b> Rule excluding an alert by the time-of-day. This is specified as the DOWNTIME timespecification in the hosts.cfg file.</p>
<p><b>DURATION&gt;time, DURATION&lt;time</b> Rule matching an alert if the event has lasted longer/shorter than the given duration. E.g. DURATION&gt;1h (lasted longer than 1 hour) or DURATION&lt;30 (only sends alerts the first 30 minutes). The duration is specified as a number, optionally followed by 'm' (minutes, default), 'h' (hours) or 'd' (days).</p>
<p><b>RECOVERED</b> Rule matches if the alert has recovered from an alert state.</p>
<p><b>NOTICE</b> Rule matches if the message is a &quot;notify&quot; message. This type of message is sent when a host or test is disabled or enabled.</p>
<p>The &quot;targetstring&quot; is either a simple pagename, hostname or servicename, OR a '%' followed by a Perl-compatible regular expression. E.g. &quot;HOST=%www(.*)&quot; will match any hostname that begins with &quot;www&quot;. The same for the &quot;groupname&quot; setting.</p>
 <h2>RECIPIENTS</h2>
<p>The recipients are listed after the initial rule. The following keywords can be used to define recipients:</p>
<p><b>MAIL address[,address]</b> Recipient who receives an e-mail alert. This takes one parameter, the e-mail address. The strings &quot;&amp;host&amp;&quot;, &quot;&amp;service&amp;&quot; and &quot;&amp;color&amp;&quot; in an address will be replaced with the hostname, service and color of the alert, respectively.</p>
<p><b>SCRIPT /path/to/script recipientID</b> Recipient that invokes a script. This takes two parameters: The script filename, and the recipient that gets passed to the script. The strings &quot;&amp;host&amp;&quot;, &quot;&amp;service&amp;&quot; and &quot;&amp;color&amp;&quot; in the recipientID will be replaced with the hostname, service and color of the alert, respectively.</p>
<p><b>IGNORE</b> This is used to define a recipient that does NOT trigger any alerts, and also terminates the search for more recipients. It is useful if you have a rule that handles most alerts, but there is just that one particular server where you don't want cpu alerts on Monday morning. Note that the IGNORE recipient always has the STOP flag defined, so when the IGNORE recipient is matched, no more recipients will be considered. So the location of this recipient in your set of recipients is important.</p>
<p><b>FORMAT=formatstring</b> Format of the text message with the alert. Default is &quot;TEXT&quot; (suitable for e-mail alerts). &quot;PLAIN&quot; is the same as text, but without the URL link to the status webpage. &quot;SMS&quot; is a short message with no subject for SMS alerts. &quot;SCRIPT&quot; is a brief message template for scripts.</p>
<p><b>REPEAT=time</b> How often an alert gets repeated. As with DURATION, time is a number optionally followed by 'm', 'h' or 'd'.</p>
<p><b>UNMATCHED</b> The alert is sent to this recipient ONLY if no other recipients received an alert for this event.</p>
<p><b>STOP</b> Stop looking for more recipients after this one matches. This is implicit on IGNORE recipients.</p>
<p><b>Rules</b> You can specify rules for a recipient also. This limits the alerts sent to this particular recipient.</p>
 <h2>MACROS</h2>
<p>It is possible to use <b>macros</b> in the configuration file. To define a macro:</p>
<p>	$MYMACRO=text extending to end of line</p>
<p>After the definition of a macro, it can be used throughout the file. Wherever the text $MYMACRO appears, it will be substituted with the text of the macro before any processing of rules and recipients.</p>
<p>It is possible to nest macros, as long as the macro is defined before it is used.</p>
 <h2>ALERT SCRIPTS</h2>
<p>Alerts can go out via custom scripts, by using the SCRIPT keyword for a recipient. Such scripts have access to the following environment variables:</p>
<p><b>BBALPHAMSG</b> The full text of the status log triggering the alert</p>
<p><b>ACKCODE</b> The &quot;cookie&quot; that can be used to acknowledge the alert</p>
<p><b>RCPT</b> The recipientID from the SCRIPT entry</p>
<p><b>BBHOSTNAME</b> The name of the host that the alert is about</p>
<p><b>MACHIP</b> The IP-address of the host that has a problem</p>
<p><b>BBSVCNAME</b> The name of the service that the alert is about</p>
<p><b>BBSVCNUM</b> The numeric code for the service. From the SVCCODES definition.</p>
<p><b>BBHOSTSVC</b> HOSTNAME.SERVICE that the alert is about.</p>
<p><b>BBHOSTSVCCOMMAS</b> As BBHOSTSVC, but dots in the hostname replaced with commas</p>
<p><b>BBNUMERIC</b> A 22-digit number made by BBSVCNUM, MACHIP and ACKCODE.</p>
<p><b>RECOVERED</b> Is &quot;0&quot; if the service is alerting, &quot;1&quot; if the service has recovered, &quot;2&quot; if the service was disabled.</p>
<p><b>EVENTSTART</b> Timestamp when the current status (color) began.</p>
<p><b>SECS</b> Number of seconds the service has been down.</p>
<p><b>DOWNSECSMSG</b> When recovered, holds the text &quot;Event duration : N&quot; where N is the DOWNSECS value.</p>
<p><b>CFID</b> Line-number in the alerts.cfg file that caused the script to be invoked. Can be useful when troubleshooting alert configuration rules.</p>
 <h2>SEE ALSO</h2>
<p>xymond_alert(8), xymond(8), xymon(7), the &quot;Configuring Xymon Alerts&quot; guide in the Online documentation.</p>
