---
title: "amadmin(8)"
name: "amadmin"
section: "8"
letter: "a"
url: "/docs/linux/man/8-amadmin/"
description: "amadmin – administrative interface to control Amanda backups"
---

<p>amadmin – administrative interface to control Amanda backups</p> <h2>SYNOPSIS</h2>
<pre><code>amadmin [--version] [--no-default] [--print-source] [--exact-match] [-o configoption...] config command [command_options...]</code></pre><h2>DESCRIPTION</h2>
<p><b>Amadmin</b> performs various administrative tasks on the <i>config</i> Amanda configuration.</p>
<p>See the <b><a href="/docs/linux/man/8-amanda/">amanda</a></b>(8) man page for more details about Amanda.</p> <h2>OPTIONS</h2>
<p><b>--version</b></p>
<p>Print the version and exit.</p>
<p><b>--no-default</b></p>
<p>Do not print default values for <b>config</b> and <b>disklist</b> commands.</p>
<p><b>--print-source</b></p>
<p>Print where a value is defined for <b>config</b> and <b>disklist</b> commands.</p>
<p><b>--exact-match</b></p>
<p>The host and disk are parsed as exact values</p> <h2>COMMANDS</h2>
<p>Commands that take a <i>hostname</i> [ <i>disks</i> ] parameter pair operate on all disks in the <b><a href="/docs/linux/man/5-disklist/">disklist</a></b>(5) for that <i>hostname</i> if no disks are specified. Where <i>hostname</i> is also marked as being optional, the command operates on all hosts and disks in the <b><a href="/docs/linux/man/5-disklist/">disklist</a></b>(5) when no hostname is given. Both <i>hostname</i> and <i>disks</i> are match expressions; see <b><a href="/docs/linux/man/7-amanda-match/">amanda-match</a></b>(7) for a description.</p>
<p><b>version</b></p>
<p>Show the current version and some compile time and runtime parameters. The <i>config</i> parameter must be present but is ignored.</p>
<p><b>estimate</b> [ <i>hostname</i> [ <i>disks</i> ]* ]*</p>
<p>Print the server estimate for the dles, each output lines have the following format:</p><pre>  hostname diskname level size</pre>
<p>hostname</p>
<p>The quoted hostname</p>
<p>diskname</p>
<p>The quoted diskname</p>
<p>level</p>
<p>The level of the estimate</p>
<p>size</p>
<p>The estimate size in kbytes</p> <p><b>force-bump</b> [ <i>hostname</i> [ <i>disks</i> ]* ]+</p>
<p>Force the <i>disks</i> on <i>hostname</i> to bump to a new incremental level during the next Amanda run.</p>
<p><b>force-no-bump</b> [ <i>hostname</i> [ <i>disks</i> ]* ]+</p>
<p>Force the <i>disks</i> on <i>hostname</i> to not bump to a new incremental level during the next Amanda run.</p>
<p><b>unforce-bump</b> [ <i>hostname</i> [ <i>disks</i> ]* ]+</p>
<p>Undo a previous <b>force-bump</b> or <b>force-no-bump</b> command.</p>
<p><b>force</b> [ <i>hostname</i> [ <i>disks</i> ]* ]+</p>
<p>Force the <i>disks</i> on <i>hostname</i> to do a full (level 0) backup during the next Amanda run.</p>
<p><b>force-level-1</b> [ <i>hostname</i> [ <i>disks</i> ]* ]+</p>
<p>Force the <i>disks</i> on <i>hostname</i> to do a level 1 backup during the next Amanda run.</p>
<p><b>unforce</b> [ <i>hostname</i> [ <i>disks</i> ]* ]+</p>
<p>Undo a previous <b>force</b> or <b>force-level-1</b> command.</p>
<p><b>retention</b> <i>[ tapelabel</i> ... ]</p>
<p>Print the retention for each tapes.</p>
<p><b>reuse</b> <i>tapelabel</i> [ ... ]</p>
<p>The tapes listed will be available for reuse at their point in the tape cycle.</p>
<p><b>no-reuse</b> <i>tapelabel</i> [ ... ]</p>
<p>The tapes listed will not be reused when their turn comes up again in the tape cycle. Note that if this causes the number of reusable tapes to drop below the <b>amanda.conf</b> <i>tapecycle</i> value, Amanda will request new tapes until the count is satisfied again.</p><p>Tape marked <i>no-reuse</i> are available for recovery, marking them <i>no-reuse</i> is a security to be sure amanda will not overwrite them.</p> <p><b>due</b> [ <i>hostname</i> [ <i>disks</i> ]* ]*</p>
<p>Show when the next full dump is due.</p>
<p><b>find</b> [ <b>--sort</b> <i>hkdlspbfw</i> ] [ <i>hostname</i> [ <i>disks</i> ]* ]*</p>
<p>Display all backups currently on tape or in the holding disk. The storage name, tape label or holding disk filename, file number, and status are displayed.</p><p>The <b>--sort</b> option changes the sort order using the following flags:</p>

<pre><i>h</i>: host name
<i>k</i>: disk name
<i>d</i>: dump timestamp
<i>l</i>: backup level
<i>p</i>: dump part
<i>b</i>: tape label
<i>s</i>: storage name
<i>f</i>: filenum on tape
<i>w</i>: write timestamp</pre>
<p>An uppercase letter reverses the sort order for that key. The default sort order is <b>hkdlspbfw</b>.</p> <p><b>holding delete</b> <i>hostname</i> [ <i>disk</i> [ <i>datestamp</i> [ .. ] ] ]</p>
<p>Delete holding files matching the given specification. At least a hostname must be provided.</p>
<p><b>holding list</b> [-l] [-d] [ <i>hostname</i> [ <i>disk</i> [ <i>datestamp</i> [ .. ] ] ] ]</p>
<p>List holding files matching the given dump specification, or all holding files if no specification is provided. See <b><a href="/docs/linux/man/7-amanda-match/">amanda-match</a></b>(7) for more information on dump specifications. With '-l', additional information (size, level, and whether the dump is outdated) is provided. With '-d', only outdated dumps are shown.</p><p>An outdated holding file is one which is not required for a restore of the <i>most recent</i> dump. Note that outdated dumps may still be required for restores at earlier dates. For example, assume that a DLE had a level 0 on Monday, level 1's Tuesday through Thursday, and a level 2 on Friday. Then the files required for a restore of Fridays (the most recent) dump are those from Monday (level 0), Thursday (level 1), and Friday (level 2). Tuesday and Wednesday's files are outdated.</p> <p><b>delete</b> [ <i>hostname</i> [ <i>disks</i> ]* ]+</p>
<p>Delete the specified <i>disks</i> on <i>hostname</i> from the Amanda database.</p>
<p><br/>
<b>Note</b>
<br/>
If you do not also remove the disk from the <b><a href="/docs/linux/man/5-disklist/">disklist</a></b>(5) file, Amanda will treat it as a new disk during the next run.</p> <p><b>tape</b> [ <b>--days</b> <i>&lt;num&gt;</i> ]</p>
<p>Display the tape(s) Amanda expects to write to during the next run. See also <b><a href="/docs/linux/man/8-amcheck/">amcheck</a></b>(8).</p>
<p><b>bumpsize</b></p>
<p>Display the current bump threshold parameters, calculated for all backup levels.</p>
<p><b>balance</b> [ <b>--days</b> <i>&lt;num&gt;</i> ]</p>
<p>Display the distribution of full backups throughout the dump schedule.</p>
<p><b>export</b> [ <i>hostname</i> [ <i>disks</i> ]* ]*</p>
<p>Convert records from the Amanda database to a text format that may be transmitted to another Amanda machine and <b>import</b>ed.</p>
<p><b>import</b></p>
<p>Convert <b>export</b>ed records read from standard input to a form Amanda uses and insert them into the database on this machine.</p>
<p><b>config</b></p>
<p>Dump the full internal representation of this config, in text format.</p>
<p><b>disklist</b> [ <i>hostname</i> [ <i>disks</i> ]* ]*</p>
<p>Display the <b><a href="/docs/linux/man/5-disklist/">disklist</a></b>(5) information for each of the <i>disks</i> on <i>hostname</i> (or all hosts). Mostly used for debugging.</p>
<p><b>hosts</b></p>
<p>Output a list of distinct hosts in the <b><a href="/docs/linux/man/5-disklist/">disklist</a></b>(5), one per line, for easy use in shell scripts.</p>
<p><b>dles</b></p>
<p>Output a list of distinct DLEs in the <b><a href="/docs/linux/man/5-disklist/">disklist</a></b>(5), one per line with host and diskname separated by a space, for easy use in shell scripts.</p>
<p><b>info</b> [ <i>hostname</i> [ <i>disks</i> ]* ]*</p>
<p>Display the database record for each of the <i>disks</i> on <i>hostname</i> (or all hosts). Mostly used for debugging.</p>
<p><b>-o </b><b></b><i>configoption</i></p>
<p>See the &quot;CONFIGURATION OVERRIDE&quot; section in <b><a href="/docs/linux/man/8-amanda/">amanda</a></b>(8).</p> <h2>EXAMPLES</h2>
<p>Request three specific file systems on <i>machine-a</i> get a full level 0 backup during the next Amanda run.</p>
<pre>$ amadmin daily force machine-a / /var /usr
amadmin: machine-a:/ is set to a forced level 0 tonight.
amadmin: machine-a:/var is set to a forced level 0 tonight.
amadmin: machine-a:/usr is set to a forced level 0 tonight.</pre>
<p>Request all file systems on <i>machine-b</i> get a full level 0 backup during the next Amanda run.</p>
<pre>$ amadmin daily force machine-b
amadmin: machine-b:/ is set to a forced level 0 tonight.
amadmin: machine-b:/var is set to a forced level 0 tonight.
amadmin: machine-b:/usr is set to a forced level 0 tonight.
amadmin: machine-b:/home is set to a forced level 0 tonight.</pre>
<p>Undo the previous <b>force</b> request for /home on <i>machine-b</i>. The other file systems will still get a full level 0 backup.</p>
<pre>$ amadmin daily unforce machine-b /home
amadmin: force command for machine-b:/home cleared.</pre>
<p>Locate backup images of /var from <i>machine-c</i>. The <i>tape or file</i> column displays either a tape label or a filename depending on whether the image is on tape or is still in the holding disk. If the image is on tape, the <i>file</i> column tells you which file on the tape has the image (file number zero is a tape label). This column shows zero and is not meaningful if the image is still in the holding disk. The <i>status</i> column tells you whether the backup was successful or had some type of error.</p>
<pre>$ amadmin daily find machine-c /var
date        host      disk lv tape or file                 file part  status
2000-11-09  machine-c /var  0 000110                       9   --  OK
2000-11-08  machine-c /var  2 000109                       2   --  OK
2000-11-07  machine-c /var  2 /amanda/20001107/machine-c._var.2  0 OK
2000-11-06  machine-c /var  2 000107                       2   --  OK
2000-11-05  machine-c /var  2 000106                       3   --  OK
2000-11-04  machine-c /var  2 000105                       2   --  OK
2000-11-03  machine-c /var  2 000104                       2   --  OK
2000-11-02  machine-c /var  2 000103                       2   --  OK
2000-11-01  machine-c /var  1 000102                       5   --  OK
2000-10-31  machine-c /var  1 000101                       3   --  OK</pre>
<p>Forget about the /workspace disk on <i>machine-d</i>. If you do not also remove the disk from the <b><a href="/docs/linux/man/5-disklist/">disklist</a></b>(5) file, Amanda will treat it as a new disk during the next run.</p>
<pre>$ amadmin daily delete machine-d /workspace
amadmin: machine-d:/workspace deleted from database.
amadmin: NOTE: you'll have to remove these from the <b>disklist</b>(5) yourself.</pre>
<p>Find the next tape Amanda will use (in this case, 123456).</p>
<pre>$ amadmin daily tape
The next Amanda run should go onto tape 123456 or a new tape.</pre>
<p>Show how well full backups are balanced across the dump cycle. The <i>due-date</i> column is the day the backups are due for a full backup. <i>#fs</i> shows the number of filesystems doing full backups that night, and <i>orig KB</i> and <i>out KB</i> show the estimated total size of the backups before and after any compression, respectively.</p>
<p>The <i>balance</i> column shows how far off that night's backups are from the average size (shown at the bottom of the balance column). Amanda tries to keep the backups within +/- 5%, but since the amount of data on each filesystem is always changing, and Amanda will never delay backups just to rebalance the schedule, it is common for the schedule to fluctuate by larger percentages. In particular, in the case of a tape or backup failure, a bump will occur the following night, which will not be smoothed out until the next pass through the schedule.</p>
<p>The last line also shows an estimate of how many Amanda runs will be made between full backups for a file system. In the example, a file system will probably have a full backup done every eight times Amanda is run (e.g. every eight days).</p>
<pre>$ amadmin daily balance
 due-date  #fs   orig KB    out KB  balance
-------------------------------------------
11/10 Mon   21    930389    768753    +5.1%
11/11 Tue   29   1236272    733211    +0.2%
11/12 Wed   31   1552381    735796    +0.6%
11/13 Thu   23   1368447    684552    -6.4%
11/14 Fri   32   1065603    758155    +3.6%
11/15 Sat   14   1300535    738430    +0.9%
11/16 Sun   31   1362696    740365    +1.2%
11/17 Mon   30   1427936    773397    +5.7%
11/18 Tue   11   1059191    721786    -1.3%
11/19 Wed   19   1108737    661867    -9.5%
-------------------------------------------
TOTAL      241  12412187   7316312   731631  (estimated 8 runs per dumpcycle)</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-amanda/">amanda</a></b>(8), <b><a href="/docs/linux/man/8-amanda/">amanda</a></b>(8), <b><a href="/docs/linux/man/8-amcheck/">amcheck</a></b>(8), <b><a href="/docs/linux/man/8-amdump/">amdump</a></b>(8), <b><a href="/docs/linux/man/8-amrestore/">amrestore</a></b>(8), <b><a href="/docs/linux/man/8-amfetchdump/">amfetchdump</a></b>(8), <b><a href="/docs/linux/man/7-amanda-match/">amanda-match</a></b>(7)</p>
<p>The Amanda Wiki: : http://wiki.zmanda.com/</p> <h2>AUTHORS</h2>
<p><b>James da Silva</b> &lt;jds@amanda.org&gt;</p>
<p><b>Stefan G. Weichinger</b> &lt;sgw@amanda.org&gt;</p>
