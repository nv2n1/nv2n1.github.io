---
title: "xymond_alert(8)"
name: "xymond_alert"
section: "8"
letter: "x"
url: "/docs/linux/man/8-xymond_alert/"
description: "xymond_alert – xymond worker module for sending out alerts"
---

<p>xymond_alert – xymond worker module for sending out alerts</p> <h2>SYNOPSIS</h2>
<pre><code>xymond_channel --channel=page xymond_alert [options]</code></pre><h2>DESCRIPTION</h2>
<p>xymond_alert is a worker module for xymond, and as such it is normally run via the <i>xymond_channel(8)</i> program. It receives xymond page- and ack-messages from the &quot;page&quot; channel via stdin, and uses these to send out alerts about failed and recovered hosts and services.</p>
<p>The operation of this module is controlled by the <i>alerts.cfg(5)</i> file. This file holds the definition of rules and recipients, that determine who gets alerts, how often, for what servers etc.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>--config=FILENAME</dt> 
<dd>Sets the filename for the <i>alerts.cfg</i> file. The default value is &quot;etc/alerts.cfg&quot; below the Xymon server directory.  </dd> 
<dt>--dump-config</dt> 
<dd>Dumps the configuration after parsing it. May be useful to track down problems with configuration file errors.  </dd> 
<dt>--checkpoint-file=FILENAME</dt> 
<dd>File where the current state of the xymond_alert module is saved. When starting up, xymond_alert will also read this file to restore the previous state.  </dd> 
<dt>--checkpoint-interval=N</dt> 
<dd>Defines how often (in seconds) the checkpoint-file is saved.  </dd> 
<dt>--cfid</dt> 
<dd>If this option is present, alert messages will include a line with &quot;cfid:N&quot; where N is the linenumber in the alerts.cfg file that caused this message to be sent. This can be useful to track down problems with duplicate alerts.  </dd> 
<dt>--test HOST SERVICE [options]</dt> 
<dd>Shows which alert rules matches the given HOST/SERVICE combination. Useful to debug configuration problems, and see what rules are used for an alert. <p>The possible options are: <br/> <b>--color=COLORNAME</b> The COLORNAME parameter is the color of the alert: red, yellow or purple. <br/> <b>--duration=MINUTES</b> The MINUTES parameter is the duration of the alert in minutes. <br/> <b>--group=GROUPNAME</b> The GROUPNAME parameter is a groupid string from the analysis.cfg file. <br/> <b>--time=TIMESTRING</b> The TIMESTRING parameter is the time-of-day for the alert, expressed as an absolute time in the epoch format (seconds since Jan 1 1970). This is easily obtained with the GNU date utility using the &quot;+%s&quot; output format.</p>  </dd> 
<dt>--trace=FILENAME</dt> 
<dd>Send trace output to FILENAME, This allows for more detailed analysis of how alerts trigger, without having the full debugging enabled.  </dd> 
<dt>--debug</dt> 
<dd>Enable debugging output.  </dd>
</dl> <h2>HOW XYMON DECIDES WHEN TO SEND ALERTS</h2>
<p>The xymond_alert module is responsible for sending out all alerts. When a status first goes to one of the ALERTCOLORS, xymond_alert is notified of this change. It notes that the status is now in an alert state, and records the <b>timestamp</b> when this event started, and adds the alert to the list statuses that may potentially trigger one or more alert messages.</p>
<p>This list is then matched against the alerts.cfg configuration. This happens at least once a minute, but may happen more often. E.g. when status first goes into an alert state, this will always trigger the matching to happen.</p>
<p>When scanning the configuration, xymond_alert looks at all of the configuration rules. It also checks the DURATION setting against how long time has elapsed since the event started - i.e. against the timestamp logged when xymond_alert first heard of this event.</p>
<p>When an alert recipient is found, the alert is sent and it is recorded when this recipient is due for his next alert message, based on the REPEAT setting defined for this recipient. The next time xymond_alert scans the configuration for what alerts to send, it will still find this recipient because all of the configuration rules are fulfilled, but an alert message will not be generated until the repeat interval has elapsed.</p>
<p>It can happen that a status first goes yellow and triggers an alert, and later it goes red - e.g. a disk filling up. In that case, xymond_alert clears the internal timer for when the next (repeat) alert is due for all recipients. You generally want to be told when something that has been in a warning state becomes critical, so in that case the REPEAT setting is ignored and the alert is sent. This only happens the first time such a change occurs - if the status switches between yellow and red multiple times, only the first transition from yellow-&gt;red causes this override.</p>
<p>When an status recovers, a recovery message may be sent - depending on the configuration - and then xymond_alert forgets everything about this status. So the next time it goes into an alert state, the entire process starts all over again.</p>

 <h2>ENVIRONMENT</h2>
<dl> 
<dt>MAIL</dt> 
<dd>The first part of a command line used to send out an e-mail with a subject, typically set to &quot;/usr/bin/mail -s&quot; . xymond_alert will add the subject and the mail recipients to form the command line used for sending out email alerts.  </dd> 
<dt>MAILC</dt> 
<dd>The first part of a command line used to send out an e-mail without a subject. Typically this will be &quot;/usr/bin/mail&quot;. xymond_alert will add the mail recipients to form the command line used for sending out email alerts.  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>~xymon/server/etc/alerts.cfg</dt> 

</dl> <h2>SEE ALSO</h2>
<p>alerts.cfg(5), xymond(8), xymond_channel(8), xymon(7)</p>
