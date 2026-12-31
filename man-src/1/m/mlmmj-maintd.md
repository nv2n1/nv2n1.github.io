---

title: "mlmmj-maintd(1)"
name: "mlmmj-maintd"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mlmmj-maintd/"
description: "mlmmj-maintd – maintenance for mlmmj maintained lists"
---

<p><code>mlmmj-maintd</code> – maintenance for mlmmj maintained lists</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>mlmmj-maintd</code></td> <td>[<code>-F</code>] [<code>-d</code> <var>/path/to/dir</var> | <code>-L</code> <var>/path/to/dir</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<dl> 
<dt><code>-d</code> <var>&lt;path&gt;</var></dt> 
<dd>Full path to directory with lists</dd> 
<dt><code>-L</code> <var>&lt;path&gt;</var></dt> 
<dd>Full path to list directory</dd> 
<dt><code>-F</code></dt> 
<dd>Don't fork, performing one maintenance run only.</dd>
</dl>
<p>This is the program doing the maintenance for an mlmmj based mailing list. It will unsubscribe people who have bounced for long enough, send out bounce probes, resend mails that couldn't be delivered to relayhost, clean out stale requests for e.g. subscription, resend list mails and clean up leftover files etc.</p>
<p>If a directory containing several lists exists, the <code>-d</code> can be used to specify this, making mlmmj-maintd perform a maintenance run in every listdir below the specified one.</p>
<p>Only either <code>-d</code> or <code>-L</code> can be specified at the same time.</p>
<p>It will run as a daemon, unless the <code>-F</code> switch is specified, in which case it just runs once. The <code>-F</code> option should be used when one wants to avoid running another daemon, and use e.g. cron to control it instead. In case cron is used, <code>mlmmj-maintd</code> should be run every 2 hours or so. An example crontab entry:</p> <pre>0 */2 * * * /usr/bin/mlmmj-maintd -F -L /path/to/list</pre> <h2>AUTHORS</h2>
<p>This manual page was written by the following persons: Søren Boll Overgaard &lt;<a href="mailto:boll@debian.org">boll@debian.org</a>&gt; (based on html2man output) <br/> Mads Martin Jørgensen &lt;<a href="mailto:mmj@mmj.dk">mmj@mmj.dk</a>&gt;</p>
