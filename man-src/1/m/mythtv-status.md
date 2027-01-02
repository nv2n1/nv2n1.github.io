---
title: "mythtv-status(1)"
name: "mythtv-status"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mythtv-status/"
description: "mythtv-status – Display the status of a MythTV backend"
---

<p>mythtv-status – Display the status of a MythTV backend</p> <h2>SYNOPSIS</h2>
<pre><code> mythtv-status [options]</code></pre><h2>DESCRIPTION</h2>
<p>This script queries a MythTV backend and reports on the status of it, any upcoming recordings and any which are happening right now.</p>
<p>The intention is to warn you if there is a program being recorded or about to be recorded.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c, --colour</b></dt> 
<dd>Use colour when showing the status of the encoder(s).</dd> 
<dt><b>--date</b></dt> 
<dd>Set the date to run as, used for debugging purposes.</dd> 
<dt><b>-d, --description</b></dt> 
<dd>Display the description for the scheduled recordings.</dd> 
<dt><b>--disk-space-warn</b></dt> 
<dd>The threshold (in percent) of used disk space that we should show the disk space in red (if using colour) or send an email if we're in email mode with email only on warnings.</dd> 
<dt><b>--encoder-details</b></dt> 
<dd>Display the input ID and channel name against the recording details.</dd> 
<dt><b>--encoder-skip-idle</b></dt> 
<dd>Suppress displaying idle encoders in the Encoders block.</dd> 
<dt><b>--encoder-warn-non-idle</b></dt> 
<dd>Display warnings if an encoder is not idle. This is the default, it allows you to know if an encoder or the MythTV system is busy. To disable, use <b>--no-encoder-warn-non-idle</b>.</dd> 
<dt><b>-e, --episode</b></dt> 
<dd>Display the episode (subtitle) for the scheduled recordings.</dd> 
<dt><b>--email &lt;address&gt;[ --email &lt;address&gt; ...]</b></dt> 
<dd>Send the output to the listed email addresses. By default the encoder status, currently recording shows and time till next recording is suppressed from the email. <p>To turn the additional blocks on you can use <b>--encoders</b>, <b>--recording-now</b> and/or <b>--next-recording</b>.</p> <p>By default highlight is turned on, to disable it use <b>--nohighlight</b>.</p> </dd> 
<dt><b>--email-only-on-alert</b></dt> 
<dd>Only send an email out (if --email is present) if there is an alert (i.e., schedule conflict or low disk space).</dd> 
<dt><b>-?, --help</b></dt> 
<dd>Display help.</dd> 
<dt><b>--file &lt;file&gt;</b></dt> 
<dd>Load XML from the file specified instead of querying a MythTV backend. Handy for debugging things.</dd> 
<dt><b>--save-file &lt;file&gt;</b></dt> 
<dd>Save the XML we received from the MythTV backend. Handy for debugging things.</dd> 
<dt><b>--guide-days-warn &lt;days&gt;</b></dt> 
<dd>Warn if the number of days of guide data present is equal to or below this level. Default is 2 days.</dd> 
<dt><b>-h HOST, --host=HOST</b></dt> 
<dd>The host to check, defaults to localhost.</dd> 
<dt><b>--highlight</b></dt> 
<dd>Surround any items that are considered a warning with asterisks. This helps to highlight an issue if colour mode is disabled.</dd> 
<dt><b>--nostatus</b>, <b>--noencoders</b>, <b>--norecording-now</b>, <b>--noscheduled-recordings</b>, <b>--noschedule-conflicts</b>, <b>--nonext-recording</b>, <b>--nototal-disk-space</b>, <b>--nodisk-space</b>, <b>--noguide-data</b>, <b>--noauto-expire</b></dt> 
<dd>Suppress displaying blocks of the output if they would normally be displayed.</dd> 
<dt><b>-p PORT, --port=PORT</b></dt> 
<dd>The port to use when connecting to MythTV, defaults to 6544.</dd> 
<dt><b>--oneliner-bullets</b></dt> 
<dd>Insert asterisks (*) before each of the oneliners to stop some email clients from thinking the oneliner block is a paragraph and trying to word wrap them.</dd> 
<dt><b>--auto-expire</b></dt> 
<dd>Display the shows due to auto expire (output is normally suppressed).</dd> 
<dt><b>--auto-expire-count</b></dt> 
<dd>How many of the auto expire shows to display, defaults to 10.</dd> 
<dt><b>--recording-in-warn</b></dt> 
<dd>If the &quot;Next Recording In&quot; time is less than this amount, display it in red. This in seconds, and defaults to 3600 (1 hour).</dd> 
<dt><b>--verbose</b></dt> 
<dd>Have slightly more verbose output. This includes any warnings that might be generated while parsing the XML.</dd> 
<dt><b>-v, --version</b></dt> 
<dd>Show the version of mythtv-status and then exit.</dd>
</dl> <h2>OUTPUT</h2>
<p>The output of this script is broken up into several chunks they are:</p>
<dl> 
<dt>Status</dt> 
<dd>Some general info about the backend, currently just the timestamp of when this program was run.</dd> 
<dt>Guide Data</dt> 
<dd>The number of days of guide data is present. By default it is only shown if the number of days is below the warning level. To show it regardless of the warning level use --guide-data.</dd> 
<dt>Encoders</dt> 
<dd>Each encoder that the backend knows about are listed, with the hostname they are on, the encoder ID (in brackets) and the current status.</dd> 
<dt>Recording Now</dt> 
<dd>Any programs which are being recorded right now.</dd> 
<dt>Scheduled Recordings</dt> 
<dd>Up to 10 programs which are scheduled to be recorded today and tomorrow.</dd> 
<dt>Schedule Conflicts</dt> 
<dd>Any upcoming schedule conflicts (not just limited to today or tomorrow).</dd> 
<dt>Shows due to Auto Expire</dt> 
<dd>The shows which will be deleted and the order they'll be deleted if the auto expirer kicks in.</dd> 
<dt>Total Disk Space</dt> 
<dd>The amount of disk space in total, and used by MythTV.</dd> 
<dt>Next Recording In</dt> 
<dd>If there are no recordings currently happening, then the amount of time until the next recording is displayed.</dd> 
<dt>Disk Space</dt> 
<dd>Details about each storage group that MythTV knows about. By default this only shows storage groups that are above the warning level. Use <b>--disk-space</b> to turn on display of all storage groups.</dd>
</dl> <h2>RETURN CODES</h2>
<p>mythtv-status provides some return codes.</p>
<dl> 
<dt>0</dt> 
<dd>Standard return code</dd> 
<dt>1</dt> 
<dd>A warning is generated</dd>
</dl> <h2>AUTHOR</h2>
<p>Andrew Ruthven, andrew@etc.gen.nz</p> <h2>LICENSE</h2>
<p>Copyright (c) 2007-2025 Andrew Ruthven &lt;andrew@etc.gen.nz&gt; This code is hereby licensed for public consumption under the GNU GPL v3.</p>
