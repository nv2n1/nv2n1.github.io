---
title: "amflush(8)"
name: "amflush"
section: "8"
letter: "a"
url: "/docs/linux/man/8-amflush/"
description: "amflush – flush Amanda backup files from holding disk to tape"
---

<p>amflush – flush Amanda backup files from holding disk to tape</p> <h2>SYNOPSIS</h2>
<pre><code>amflush [-b] [-f] [--exact-match] [-s] [-D datestamp] [-o configoption...] config [host [disk...]...]</code></pre><h2>DESCRIPTION</h2>
<p><b>Amflush</b> writes Amanda backups from the holding disks to tape, and updates the Amanda info database and <b><a href="/docs/linux/man/5-tapelist/">tapelist</a></b>(5) accordingly. It is similar to amdump, but does not perform any backup operations on Amanda clients. Backups may stay in a holding disk when something is wrong with the tape at the time <b>amdump</b> is run. When this happens, the problem must be corrected and <b>amflush</b> run by hand.</p>
<p>The command optionally takes a set of DLE specifications (see <b><a href="/docs/linux/man/7-amanda-match/">amanda-match</a></b>(7)) to narrow the DLEs for which dumps will be flushed. All dumps in holding are flushed if no expressions are given.</p> <h2>OPTIONS</h2>
<p><b>-b</b></p>
<p>Run <b>amflush</b> in batch mode. All datestamps are selected unless specified. The flush is started without confirmation.</p>
<p><b>-f</b></p>
<p>Run <b>amflush</b> in foreground. <b>Amflush</b> normally detaches itself from the tty and runs as a background process. With the <b>-f</b> option, <b>amflush</b> stays in the foreground. This is useful if <b>amflush</b> is run as part of another script that, for example, advances the tape after the flush is completed.</p>
<p><b>-s</b></p>
<p>Write log to stdout/stderr instead of the amflush log file. Requires the <b>-f</b> option.</p>
<p><b>-D datestamp</b></p>
<p>specify a datestamp expression you want to flush; see <b><a href="/docs/linux/man/7-amanda-match/">amanda-match</a></b>(7) for details on the format of this expression. <b>-D 20001225-7</b> will flush all dumps from 25 december 2000 to 27 december 2000.</p>
<p><b>--exact-match</b></p>
<p>The host and disk are parsed as exact values</p>
<p><i>host</i> [<i>disk</i>]*</p>
<p>Specify the host and disk on which the command will work -- see the description of DLE specifications in <b><a href="/docs/linux/man/7-amanda-match/">amanda-match</a></b>(7).</p>
<p><b>-o </b><b></b><i>configoption</i></p>
<p>See the &quot;CONFIGURATION OVERRIDE&quot; section in <b><a href="/docs/linux/man/8-amanda/">amanda</a></b>(8).</p>
<p>You can specify many host/disk expressions, only disks that match an expression will be flushed. All disks are flushed if no expressions are given. see the &quot;HOST &amp; DISK EXPRESSION&quot; section of <b><a href="/docs/linux/man/8-amanda/">amanda</a></b>(8) for a description.</p>
<p><b>Amflush</b> will look in the holding disks specified by the <i>amanda.conf</i> file in /usr/local/etc/amanda/<i>config</i> for any non-empty Amanda work directories. It then prompts you to select a directory or to process all of the directories. The work directories in the holding disks are named by the date at the time <b>amdump</b> was run, e.g. 19910215.</p>
<p>See the <b><a href="/docs/linux/man/8-amanda/">amanda</a></b>(8) man page for more details about Amanda.</p> <h2>EXAMPLE</h2>
<p><b>Amflush</b> will search for holding areas associated with the <i>daily</i> configuration. After you select which holding area to flush, <b>amflush</b> writes the data to tape, updates the databases and sends a mail report similar to <b><a href="/docs/linux/man/8-amdump/">amdump</a></b>(8).</p>
<pre>% amflush MyConfig
Scanning /amanda-hold...
  20001113: found Amanda directory.
  20001114: found Amanda directory.
Multiple Amanda directories, please pick one by letter:
  A. 20001113
  B. 20001114
Select directories to flush [A..B]: [ALL] all
Flushing dumps in 20001113, 20001114,
today: 20001117
to tape drive /dev/rmt/0mn.
Expecting tape DMP014 or a new tape.  (The last dumps were to tape DMP013)
Are you sure you want to do this? yes
Running in background, you can log off now.
You'll get mail when amflush is finished.</pre>
<p>The following example causes amflush to flush everything to tape, then ejects tape, using 'at' to run the task in the background.</p>
<pre>% echo 'amflush -b -f MyConfig &amp;&amp; mt offline' | at now</pre> <h2>EXIT CODE</h2>
<p>The exit code of <b>amflush</b> is the ORed value of:</p>
<pre> 0  = success
 1  = error
 4  = a dle failed
 8  = Don't know the status of a dle (RESULT_MISSING in the report)
 16 = tape error or no more tape</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-amanda/">amanda</a></b>(8), <b><a href="/docs/linux/man/8-amdump/">amdump</a></b>(8), <b><a href="/docs/linux/man/7-amanda-match/">amanda-match</a></b>(7)</p>
<p>The Amanda Wiki: : http://wiki.zmanda.com/</p> <h2>AUTHORS</h2>
<p><b>James da Silva</b> &lt;jds@amanda.org&gt;</p>
<p><b>Stefan G. Weichinger</b> &lt;sgw@amanda.org&gt;</p>
