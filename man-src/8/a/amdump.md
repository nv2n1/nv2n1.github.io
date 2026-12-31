---
title: "amdump(8)"
name: "amdump"
section: "8"
letter: "a"
url: "/docs/linux/man/8-amdump/"
description: "amdump – back up all disks in an Amanda configuration"
---

<p>amdump – back up all disks in an Amanda configuration</p> <h2>SYNOPSIS</h2>
<pre><code>amdump [--no-taper] [--no-dump] [--no-flush] [--no-vault] [--exact-match] [-o configoption...] config [host [disk...]...]</code></pre><h2>DESCRIPTION</h2>
<p><b>Amdump</b> is the main interface to the Amanda backup process. It loads the specified configuration and attempts to back up every disk specified by the <b><a href="/docs/linux/man/5-disklist/">disklist</a></b>(5). <b>Amdump</b> is normally run by <b>cron</b>.</p>
<p>The command optionally takes a set of DLE specifications (see <b><a href="/docs/linux/man/7-amanda-match/">amanda-match</a></b>(7)) to narrow the DLEs that will be dumped. All disks are dumped if no expressions are given.</p>
<p>If a file named hold exists in the configuration directory, <b>amdump</b> will wait until it is removed before starting the backups. This allows scheduled backups to be delayed when circumstances warrant, for example, if the tape device is being used for some other purpose. While waiting, <b>amdump</b> checks for the hold file every minute.</p>
<p>In some cases it is desirable to dump all Amanda clients to holding disk without writing anything to storage media. The <b>--no-taper</b> option instructs Amanda to not start the taper, and thus enter degraded mode immediately.</p>
<p>See the <b><a href="/docs/linux/man/8-amanda/">amanda</a></b>(8) man page for more details about Amanda.</p> <h2>OPTIONS</h2>
<p><b>--no-taper</b></p>
<p>Disable writting to tape, including flush and vault.</p>
<p><b>--no-dump</b></p>
<p>Disable dump operations.</p>
<p><b>--no-flush</b></p>
<p>Disable flush, like setting autoflush to NO for all storages.</p><p>Dump done in this run will be flushed.</p> <p><b>--no-vault</b></p>
<p>Disable all vault.</p>
<p><b>--exact-match</b></p>
<p>The host and disk are parsed as exact values.</p>
<p><b>-o </b><b></b><i>configoption</i></p>
<p>See the &quot;CONFIGURATION OVERRIDE&quot; section in <b><a href="/docs/linux/man/8-amanda/">amanda</a></b>(8).</p>
<p><i>host</i> [<i>disk</i>]*</p>
<p>Specify the host and disk on which the command will work -- see the description of DLE specifications in <b><a href="/docs/linux/man/7-amanda-match/">amanda-match</a></b>(7).</p> <h2>EXAMPLE</h2>
<p>Here is a typical crontab entry. It runs <b>amdump</b> every weeknight at 1 a.m. as user <b>bin</b>:</p>
<pre>0 1 * * 1-5 bin /usr/local/sbin/amdump daily</pre>
<p>Please see the <b><a href="/docs/linux/man/5-crontab/">crontab</a></b>(5) or <b><a href="/docs/linux/man/1-crontab/">crontab</a></b>(1) manual page for the correct crontab format for your system.</p> <h2>MESSAGES</h2>
<p>amdump: waiting for hold file to be removed</p>
<p>The &quot;hold&quot; file exists and <b>amdump</b> is waiting for it to be removed before starting backups.</p>
<p>amdump: amdump or amflush is already running, or you must run amcleanup</p>
<p>Amdump detected another <b>amdump</b> or <b>amflush</b> running, or the remains of a previous incomplete <b>amdump</b> or <b>amflush</b> run. This run is terminated. If the problem is caused by the remains of a previous run, you must execute <b><a href="/docs/linux/man/8-amcleanup/">amcleanup</a></b>(8) and then rerun <b>amdump</b>.</p> <h2>EXIT CODE</h2>
<p>The exit code of <b>amdump</b> is the ORed value of:</p>
<pre> 0  = success
 1  = error
 2  = a dle give strange message
 4  = a dle failed
 8  = Don't know the status of a dle (RESULT_MISSING in the report)
 16 = tape error or no more tape</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-amanda/">amanda</a></b>(8), <b><a href="/docs/linux/man/8-amcheck/">amcheck</a></b>(8), <b><a href="/docs/linux/man/8-amcleanup/">amcleanup</a></b>(8), <b><a href="/docs/linux/man/8-amrestore/">amrestore</a></b>(8), <b><a href="/docs/linux/man/8-amflush/">amflush</a></b>(8), <b><a href="/docs/linux/man/8-cron/">cron</a></b>(8), <b><a href="/docs/linux/man/7-amanda-match/">amanda-match</a></b>(7)</p>
<p>The Amanda Wiki: : http://wiki.zmanda.com/</p> <h2>AUTHORS</h2>
<p><b>James da Silva</b> &lt;jds@amanda.org&gt;</p>
<p><b>Stefan G. Weichinger</b> &lt;sgw@amanda.org&gt;</p>
