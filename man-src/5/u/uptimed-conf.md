---
title: "uptimed.conf(5)"
name: "uptimed-conf"
section: "5"
letter: "u"
url: "/docs/linux/man/5-uptimed-conf/"
description: "uptimed.conf – The configuration file for uptimed(8)"
---

<p>uptimed.conf – The configuration file for uptimed(8)</p> <h2>DESCRIPTION</h2>
<p><i>uptimed.conf</i> contains a list of key-value pairs to configure the behaviour of <b>uptimed</b>(8), comments start with <b>#</b>. The beginning of <i>uptimed.conf</i> might look like the following:</p> 
<pre># Uptimed configuration file.
# Interval to write the logfile with in seconds.
UPDATE_INTERVAL=3600
# Maximum number of entries in logfile. Set to 0 for unlimited.
LOG_MAXIMUM_ENTRIES=500</pre> <p>The variables LOG_MINIMUM_UPTIMED, MAIL_MINIMUM_UPTIME and MILESTONE expect a time unit which are encoded by a single letter. <b>h</b> is used for hour, <b>d</b> is used for day, <b>w</b> is used for weeks and <b>y</b> is used for years. Default (nothings specified) is seconds.</p>
<p>The default <i>uptimed.conf</i> is quite well commented so you should be able to use it as a basis. The following keys are supported:</p>
<dl> 
<dt><b>UPDATE_INTERVAL</b></dt> 
<dd>Interval to write the logfile with in seconds, e.g. 60.</dd> 
<dt><b>LOG_MAXIMUM_ENTRIES</b></dt> 
<dd>Maximum number of entries in logfile, e.g. 50. Set to 0 for unlimited.</dd> 
<dt><b>LOG_MINIMUM_UPTIMED</b></dt> 
<dd>Minimum uptime that must be reached to be considered a record.</dd> 
<dt><b>MAIL_MINIMUM_UPTIME</b></dt> 
<dd>Minimum uptime before sending out e-mail.</dd> 
<dt><b>MAIL_MINIMUM_POSITION</b></dt> 
<dd>Minimum position in uptime ranking before sending out e-mail.</dd> 
<dt><b>EMAIL</b></dt> 
<dd>Email address to mail milestones/records to. Assumes <b>sendmail</b>(8) compatible MTA installed as <i>/usr/lib/sendmail</i>. You can enable this with SEND_EMAIL or with the <b>-e</b> option on the commandline.</dd> 
<dt><b>SEND_EMAIL</b></dt> 
<dd>Controls if email is sent. Use <b>0</b> if you never want an email, <b>1</b> if you want emails for both milestones and records, <b>2</b> if you want emails only for milestones and <b>3</b> if you want emails only for records.</dd> 
<dt><b>SENDMAIL</b></dt> 
<dd>Command to call a sendmail compatible mailer, e.g. /usr/lib/sendmail -t.</dd> 
<dt><b>PIDFILE</b></dt> 
<dd>Path to store PID file, e.g. <i>/var/run/uptimed</i></dd> 
<dt><b>MILESTONE</b></dt> 
<dd>Configurable milestones. Syntax is pretty easy: MILESTONE=time:description. Keep in mind that the description needs to fit in the window.  </dd>
</dl> <h3>EXAMPLE FOR MILESTONE SETTINGS</h3> 
<pre>MILESTONE=5d:five days
MILESTONE=10d:ten days
MILESTONE=25d:twenty-five days
MILESTONE=50d:fifty days
MILESTONE=10w:ten weeks
MILESTONE=75d:seventy-five days
MILESTONE=100d:hundred days
MILESTONE=150d:hundred and fifty days
MILESTONE=25w:twenty-five weeks
MILESTONE=200d:two hundred days
MILESTONE=250d:250 days
MILESTONE=300d:three hundred days
MILESTONE=50w:fifty weeks
MILESTONE=1y:one year
MILESTONE=400d:four hundred days
MILESTONE=500d:five hundred days
MILESTONE=100w:hundred weeks
MILESTONE=750d:750 days
MILESTONE=1000d:thousand days</pre> <h2>AUTHOR</h2>
<p>This man page was written by Helge Kreutzmann &lt;kreutzm@itp.uni-hannover.de&gt; for the Debian GNU/Linux project but may be used by others.</p> <h2>SEE ALSO</h2>
<p><b>uptimed</b>(8), <b>uprecords</b>(1)</p>
