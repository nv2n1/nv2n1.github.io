---
title: "faxrunqd(8)"
name: "faxrunqd"
section: "8"
letter: "f"
url: "/docs/linux/man/8-faxrunqd/"
description: "faxrunqd – daemon to send fax jobs queued by faxspool(1)"
---

<p>faxrunqd – daemon to send fax jobs queued by <a href="/docs/linux/man/1-faxspool/">faxspool</a>(1)</p> <h2>SYNOPSIS</h2>
<pre><code>faxrunqd [-v] [-d] [-D] [-l &lt;ttys&gt;] [-u &lt;user or uid&gt;] [ -g &lt;group or gid&gt; ] [-V]</code></pre><h2>DESCRIPTION</h2>
<p>Runs in the background, and regularily checks the fax queue set up by <a href="/docs/linux/man/1-faxspool/">faxspool</a>(1). Sends all jobs that are due, records results, and takes appropriate action (notify mails etc).</p>
<p><i>faxrunqd</i> basically does the same as <a href="/docs/linux/man/1-faxrunq/">faxrunq</a>(1), just more so. Please read the <a href="/docs/linux/man/1-faxrunq/">faxrunq</a>(1) man page if you're not already familiar with the concept.</p>
<p>The advantages of <i>faxrunqd</i> are:</p>
<p>- runs all the time, so you don't have to set up a cron job (but you have to set up an entry in /etc/inittab or start it from /etc/rc*)</p>
<p>- quicker response to new faxes in queue</p>
<p>- can sensibly handle more than one modem</p>
<p>- can handle prioritized fax jobs</p>
<p>- can do 'policy routing' of faxes depending on the fax number</p>
<p>The disadvantages are:</p>
<p>- needs more system ressources if you have only little fax traffic</p>
<p>- requires Perl 5.004</p>
<p>- more tricky to set up and to debug</p>
 <h2>SETUP</h2>
<p><i>faxrunqd</i> is started at system boot from /etc/rc.*, or from /etc/inittab. You can also start it from the command line. It does <b>not</b> put itself in the background, so you have to start it with an &quot;&amp;&quot;, or from a &quot;:respawn:&quot; line in /etc/inittab. Using /etc/inittab has the advantage that <i>faxrunqd</i> is restarted automatically if something goes wrong and faxrunqd is stopped.</p>
<p><i>faxrunqd</i> will first read a global configuration file (see below), then (optionally) the faxrunqd policy file (see further below). From then on, it will sit in a loop. It will check the fax queue every 60 seconds for new jobs, and will then distribute them over all available modems. If the job is sent, or fails, it will do the same thing <i><a href="/docs/linux/man/1-faxrunq/">faxrunq</a>(1)</i> would do (send a mail, delete the JOB directory, execute a named program, etc.). Both programs are fully compatible in this respect.</p>
<p><b>faxrunqd [-v] [-d] [-D] [-l &lt;ttys&gt;] [-u &lt;user or uid&gt;] [ -g &lt;group or gid&gt; ] [-V]</b></p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b></dt> 
<dd>Tells <i>faxrunqd</i> to write progress information to the log file.</dd> 
<dt><b>-D</b></dt> 
<dd>Tells <i>faxrunqd</i> to run in the background, as a daemon.</dd> 
<dt><b>-d</b></dt> 
<dd>Tells <i>faxrunqd</i> to write debugging information to stdout and the log file (usually used together with -v).</dd> 
<dt><b>-l &lt;ttyS&gt;</b></dt> 
<dd>Specifies the list of modem devices to use. Multiple devices are separated with ':', e.g. '-l ttyS0:ttyS1'.</dd> 
<dt><b>-u &lt;user or uid&gt;</b></dt> 
<dd><i>faxrunqd</i> can now (since 1.1.29) run as unprivileged user. If you start it as root from /etc/inittab or from one of the /etc/rc* scripts, it's strongly recommended to use '-u uucp' (to be precise: the user that is owning the outgoing fax spool directory). This will make <i>faxrunqd</i> drop all its privileges at startup, and run as the specified user. Running <i>faxrunqd</i> as root user might lead to security problems - don't do it. This parameter takes either a uid or a username as argument.</dd> 
<dt><b>-g &lt;group or gid&gt;</b></dt> 
<dd><i>Same effect as above but for the group id. Indicates the group which</i> should own the fax files. This parameter takes either a gid or a groupname as argument.</dd> 
<dt><b>-V</b></dt> 
<dd>print version number and exit  </dd>
</dl> <h2>CONFIGURATION FILE</h2>
<p>Some aspects of the behaviour of <i>faxrunqd</i> can be controlled by a configuration file, usually named /etc/mgetty/faxrunq.config (this is the same file that <i><a href="/docs/linux/man/1-faxrunq/">faxrunq</a>(1)</i> uses, but there are additional options for <i>faxrunqd). In</i> this file, you can use the following options:</p>
<dl> 
<dt><b>success-send-mail [y/n]</b></dt> 
<dd>A boolean parameter that controls whether a mail will be sent after successful completition of the fax job.  </dd> 
<dt><b>failure-send-mail [y/n]</b></dt> 
<dd>A boolean parameter that controls whether a mail will be sent after the fax job has failed more than the maximum number of times.  </dd> 
<dt><b>success-call-program &lt;name&gt;</b></dt> 
<dd>Here, you can specify a program that will be run when the fax has been successfully sent. It will be passed two command line parameters. The first is the full path to the fax JOB file (see faxq(5)), the second is the last exit code from <i>sendfax</i> (for success-call-program, this is always &quot;0&quot;).  </dd> 
<dt><b>failure-call-program &lt;name&gt;</b></dt> 
<dd>Similar to the &quot;success-call-program&quot;, this program will be run when the fax has been failed too often and <i>faxrunqd</i> gives up. This script could, for example, print out the fax on a printer so that it can be sent manually on a paper fax machine.  </dd> 
<dt><b>update-call-program &lt;name&gt;</b></dt> 
<dd>This is, again, similar to &quot;success-call-program&quot;. It will be called for interim status updates (&quot;we've tried and it was BUSY&quot;), so that frontend programs can display this information. &quot;update-call-program&quot; will only be called for jobs that will be <i>kept</i> in the fax queue for at least one more try.  </dd> 
<dt><b>maxfail-costly &lt;n&gt;</b></dt> 
<dd>This specifies the number of times that a fax may fail &quot;fatally&quot;, that is, causing telephone costs (explained above). The default value is 5.  </dd> 
<dt><b>maxfail-total &lt;m&gt;</b></dt> 
<dd>This is the absolute maximum number of times that <i>faxrunqd</i> will try to send any given fax. The default value is 10.  </dd> 
<dt><b>delete-sent-jobs [y/n]</b></dt> 
<dd>Determines whether <i>faxrunqd</i> should delete jobs after sending, or leave them in the fax queue (while moving the &quot;JOB&quot; file to &quot;JOB.done&quot;) so that they can be seen at by &quot;faxq -o&quot;. The default value is &quot;do not delete sent faxes&quot;.  </dd> 
<dt><b>acct-log &lt;path&gt;</b></dt> 
<dd>Specifies where <i>faxrunqd</i> should protocol success and failure of each try to send a fax job. The default location is /var/spool/fax/outgoing/acct.log.  </dd>
</dl>
<p>The options that are specific to <i>faxrunqd</i> are:</p>

<dl> 
<dt><b>fax-devices [tty(s)]</b></dt> 
<dd>Specifies which ttys should be used for sending jobs. <i>faxrunqd</i> will always explicitely tell <i>sendfax</i> which modem to use, so the settings in sendfax.config are ignored. If you use policy routing (see below), this applies only to fax jobs that do not have a tty set by faxrunqd.policy.  </dd> 
<dt><b>faxrunqd-log [filename]</b></dt> 
<dd>Specifies where logging information is written to. This is only used if <i>faxrunqd</i> is called with the <b>-v</b> or <b>-d</b> option.  </dd> 
<dt><b>policy-config [filename]</b></dt> 
<dd>Specifies a file containing rules for &quot;policy routing&quot;, see below. Default is &quot;no file&quot;.  </dd> 
<dt><b>faxrunqd-max-pages [n]</b></dt> 
<dd>If this is set to something greater 1 (default is 10), <i>faxrunqd</i> will combine multiple jobs to the same receipient telephone number into one telephone call. The maximum number of pages that the resulting job may have is specified here. Usually it makes no sense to increase this, but in some surroundings it might make sense to turn off this feature by setting it to 1.  </dd> 
<dt><b>sendfax-tty-map [tty] [program path] [args]</b></dt> 
<dd>Some special cases might require running a non-default <i>sendfax</i> binary for specific ttys (like &quot;testing new version&quot; or &quot;some other call-compatible sendfax applications for non-class-2 modems&quot;). If you want mappings for more than one &quot;special&quot; tty devices, just use the option multiple times. Example: <p>sendfax-tty-map capi0 /usr/sbin/sendfax.capi</p>  </dd> 
<dt><b>queue-length-high [number] [program path] [args]</b></dt> 
<dd>run the specified command when the number of jobs in the fax queue exceeds <i>number</i> (this could be used to send out a warning by syslog or e-mail when too many modems fail on a busy system, and faxes get stuck). The script will be run only once, unless the queue length falls below the ``low water mark'' threshold and rises again later on.  </dd> 
<dt><b>queue-length-low [number] [program path] [args]</b></dt> 
<dd>run the specified command when the queue length has been over the ``high water'' threshold, and is back below this number. This can be used to send ``everything is back to normal'' e-mails, or just to reset the alarm threshold.  </dd> 
<dt><b>modem-error-threshold [number] [program path] [args]</b></dt> 
<dd>this script is called whenever a given modem has more than <i>number</i> consecutive errors. Every successfully sent fax always resets the counter for a given modem to 0. This can be used to notify the sysadmin when a modem breaks (by default, <i>faxrunqd</i> just phases out a problematic modem, but will not report the problem).  </dd> 
<dt><b>delay-rule [errcode] [delay1] [delay2] [...]</b></dt> 
<dd>fine-tune how long <i>faxrunqd</i> waits before re-sending a failed job after <i>sendfax</i> returned with error code &quot;errcode&quot;. &quot;delay1&quot; is used after the first try, &quot;delay2&quot; after the second try, and so on. If <i>faxrunqd</i> needs more tries than delay values are specified, the last one will be re-used. The values given are interpreted as seconds, unless postfixed with 'm' (e.g. &quot;60m&quot;), in which case they are interpreted as minutes.  </dd>
</dl> <h2>POLICY ROUTING</h2>
<p><i>faxrunqd</i> can do some things differently, depending on the phone number where the fax is supposed to be sent to. For example, this might be useful to:</p>
<p>- send in-house faxes over a specific modem connected to a PABX (to avoid paying telco charges)</p>
<p>- send long-distance faxes to the US over a special LD provider, that is, use a specific dial-prefix for those</p>
<p>- use extra high debugging when sending to a known-to-be problematic receipient</p>
<p>etc.</p>
<p>This feature is controlled by a file, containing match / substitute rules. The name of the file is specified with the &quot;policy-config&quot; option in faxrunq.config.</p>
<p>The file is read from top to bottom. Each line starting with a &quot;#&quot; sign is a comment, and is skipped. In every other line, the first field of the line is interpreted as a &quot;match&quot; clause, and compared to the telefone number of an to-be-sent fax job. Regular expressions can be used (see <a href="/docs/linux/man/1-perlre/">perlre</a>(1)).</p>
<p>If the telefone number is matched, the second field is used to substitute parts of the telefone number, for example, cut off a local prefix, or change a digit, or whatever. If you do not want any substitutions, put a &quot;-&quot; in that field.</p>
<p>The third field specifies the tty lines to use for faxes matched by this line (for example, you might have one modem connected to a long-distance provider, and others for local use or so). Put a &quot;-&quot; in this field if you want to use the default fax modems.</p>
<p>The remaining part of the line are appended to the sendfax command line. With those, you can set a different dial-string (&quot;-D ATD&quot;), or a higher debug level (&quot;-x 9&quot;), or whatever else you can imagine. Do NOT set a tty to use here (&quot;-l ttyS1&quot;), because that would confuse the internal tty handling of <i>faxrunqd,</i> leading to weird effects processing the fax queue!!</p>
<p>Examples:</p>
<p># 12345-nnn is sent to &quot;nnn&quot; over a local PABX, modem on tty2</p>
<p>^12345		s/12345//	tty2</p>
<p># fax to 56789 (exact match) is sent with higher debugging</p>
<p>^56789$		-		-	-x 8</p>

 <h2>FILES</h2>
<dl> 
<dt><b>/var/spool/fax/outgoing/stop</b></dt> 
<dd>if this file exists, <i>faxrunqd</i> will stop whatever it's doing at the moment, wait for all outstanding jobs, and then fall asleep until the file is removed. You can use this to stop queue processing while testing something, or if you know that the modem(s) are unavailable and do not want to run into any error messages, etc.  </dd> 
<dt><b>/var/spool/fax/outgoing/faxqueue_done</b></dt> 
<dd>Every time <i>faxrunqd</i> runs the fax queue, a time stamp is written into that file. It is used by <i>faxspool</i> to display a warning if the queue hasn't been run recently (so faxes may get stuck).  </dd>
</dl> <h2>SIGNALS</h2>
<p>To control <i>faxrunqd's</i> behaviour, you can send it the following signals:</p>

<dl> 
<dt><b>SIGINT</b></dt> 
 
<dt><b>SIGTERM</b></dt> 
<dd>remove lock file, remove pid file, terminate immediately.  </dd> 
<dt><b>SIGHUP</b></dt> 
<dd>finish all fax jobs that are currently being sent, then terminate (this is used to signal faxrunqd &quot;I want you to terminate&quot; without disturbing the normal flow of operation - SIGINT/TERM etc. can lead to some faxes being sent twice).  </dd> 
<dt><b>SIGUSR1</b></dt> 
<dd>close, roll, and re-open log file.  </dd> 
<dt><b>SIGUSR2</b></dt> 
<dd>dump current modem success/failure statistics to log file.  </dd>
</dl> <h2>BUGS</h2>
<p><i>faxrunqd</i> does not report if a modem goes bad - instead it will just stop using it (which is good for reliable faxing, but bad for error recovery).</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-faxspool/">faxspool</a>(1), <a href="/docs/linux/man/8-sendfax/">sendfax</a>(8), <a href="/docs/linux/man/1-faxq/">faxq</a>(1), <a href="/docs/linux/man/1-faxrunq/">faxrunq</a>(1), <a href="/docs/linux/man/5-faxqueue/">faxqueue</a>(5)</p> <h2>AUTHOR</h2>
<p><i>faxrunqd</i> is Copyright (C) 1997-2004 by Gert Doering, &lt;gert@greenie.muc.de&gt;. It was inspired by Bodo Bauer's initial faxrunqd, but completely rewritten.</p>
