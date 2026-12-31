---
title: "expire(8)"
name: "expire"
section: "8"
letter: "e"
url: "/docs/linux/man/8-expire/"
description: "expire – Usenet article and history expiration program"
---

<p>expire – Usenet article and history expiration program</p> <h2>SYNOPSIS</h2>
<pre><code>expire [-iNnptx] [-d dir] [-f file] [-g file] [-h file] [-r reason] [-s size] [-v level] [-w number] [-z file] [expire.ctl]</code></pre><h2>DESCRIPTION</h2>
<p><b>expire</b> scans the <a href="/docs/linux/man/5-history/">history</a>(5)-format text file <i>pathdb</i>/history and uses the information recorded in it to purge itself of old news articles. Its behaviour depends on the setting of <i>groupbaseexpiry</i> in <i>inn.conf</i>.</p>
<p>When <i>groupbaseexpiry</i> is false, article expiration is primarily done by <b>expire</b> based on the expiration rules in <i>expire.ctl</i> that match the storage class of each article. The articles and the history entries are removed by <b>expire</b>, and then <b>expireover</b> does the additional cleanup of removing the overview database entries. History entries of expired articles are removed only if they are older than the number of days specified in the &quot;/remember/&quot; line in <i>expire.ctl</i>. Articles stored using a storage method that has self-expire functionality like CNFS are by default not affected by <b>expire</b>'s primary behaviour (but see the <b>-N</b> flag to disable this).</p>
<p>When <i>groupbaseexpiry</i> is true, article expiration is primarily done by <b>expireover</b> based on the expiration rules in <i>expire.ctl</i> that match each newsgroup. Articles are removed from the news spool by <b>expireover</b>, and then <b>expire</b> does some additional cleanup to remove old history database entries.</p>
<p>For articles in self-expiring storage methods when <i>groupbaseexpiry</i> is set to false in <i>inn.conf</i> and the <b>-N</b> flag is not given, or for <i>all</i> articles when <i>groupbaseexpiry</i> is set to true, <i>expire.ctl</i> is ignored except the &quot;/remember/&quot; line; <b>expire</b> then only probes to see if the article still exists, and purges the relevant history entries if appropriate.</p>
<p>Regardless the setting of <i>groupbaseexpiry</i>, <b>expireover</b> should be run along with <b>expire</b>, usually via <b>news.daily</b> out of cron.</p>
<p>Note that <b>expire</b> never purges articles which do not match any entry in <i>expire.ctl</i>.</p>
<p>Also note that if <i>groupbaseexpiry</i> is true, the server needs an overview database in order to expire articles in storage backends that are not self-expiring. If you do not plan to have an overview database, it would then be better to only use self-expiring backends like CNFS, as the history entries will still get cleaned up by <b>expire</b> when it detects that an article no longer exists in that backend.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b> <i>dir</i></dt> 
<dd>If the <b>-d</b> flag is used, then the new <i>history</i> file and database is created in the specified directory <i>dir</i>. This is useful when the filesystem does not have sufficient space to hold both the old and new history files. When this flag is used, <b>expire</b> leaves the server paused and creates a zero-length file named after the new history file, with an extension of &quot;.done&quot; to indicate that it has successfully completed the expiration. The calling script should install the new history file and unpause the server. The <b>-r</b> flag should be used with this flag.</dd> 
<dt><b>-f</b> <i>file</i></dt> 
<dd>To specify an alternate history file, use the <b>-f</b> flag. This flag is valid when used with the <b>-d</b> flag, and the output will be written to the specified file. The default without <b>-f</b> is &quot;history&quot;.</dd> 
<dt><b>-g</b> <i>file</i></dt> 
<dd>If the <b>-g</b> flag is given, then a one-line summary equivalent to the output of <b>-v 1</b>, except preceded by the current time, will be appended to the specified <i>file</i>.</dd> 
<dt><b>-h</b> <i>file</i></dt> 
<dd>To specify an alternate input text history file, use the <b>-h</b> flag. <b>expire</b> uses the old <i>dbz</i> database to determine the size of the new one. (If the <b>-d</b> flag is not used, the output filename will be the same as the input filename with an extension of &quot;.n&quot;.) <p>The default without the <b>-h</b> flag is <i>pathdb</i>/history.</p> </dd> 
<dt><b>-i</b></dt> 
<dd>To ignore the old database, use the <b>-i</b> flag.</dd> 
<dt><b>-N</b></dt> 
<dd>The control file is normally ignored for articles in storage methods which have self-expire functionality. If the <b>-N</b> flag is used, <b>expire</b> still uses the control file for these articles. <p>This parameter is only useful when <i>groupbaseexpiry</i> is set to false in <i>inn.conf</i>.</p> </dd> 
<dt><b>-n</b></dt> 
<dd>If <b>innd</b> is not running, use the <b>-n</b> flag and <b>expire</b> will not send the &quot;pause&quot; or &quot;go&quot; commands. (For more details on the commands, see <a href="/docs/linux/man/8-ctlinnd/">ctlinnd</a>(8)). Note that <b>expire</b> only needs exclusive access for a very short time -- long enough to see if any new articles arrived since it first hit the end of the file, and to rename the new files to the working files.</dd> 
<dt><b>-p</b></dt> 
<dd><b>expire</b> makes its decisions on the time the article arrived, as found in the <i>history</i> file. This means articles are often kept a little longer than with other expiration programs that base their decisions on the article's posting date. To use the article's posting date, use the <b>-p</b> flag.</dd> 
<dt><b>-r</b> <i>reason</i></dt> 
<dd><b>expire</b> normally sends a &quot;pause&quot; command to the local <b>innd</b> daemon when it needs exclusive access to the <i>history</i> file, using the string &quot;Expiring&quot; as the reason. To give a different reason, use the <b>-r</b> flag. The process ID will be appended to the reason. When <b>expire</b> is finished and the new <i>history</i> file is ready, it sends a &quot;go&quot; command. See also the <b>-n</b> flag.</dd> 
<dt><b>-s</b> <i>size</i></dt> 
<dd><b>expire</b> determines the optimal size of the new <i>history</i> file from the size of the old one. In case you want to force a specific size, use this flag to optimize the new history database for approximately <i>size</i> key-value pairs (i.e. lines in <i>history</i>). Accurately specifying the size will create a more efficient database. (The size should be the estimated eventual number of articles, typically the size of the old <i>history</i> file, in lines.)</dd> 
<dt><b>-t</b></dt> 
<dd>If the <b>-t</b> flag is used, then <b>expire</b> will generate a list of the tokens that should be removed on its standard output, and the new <i>history</i> file will be left in <i>history.n</i>, <i>history.n.dir</i>, <i>history.n.index</i> and <i>history.n.hash</i>. This flag is useful for debugging when used with the <b>-n</b> flag. Note that if the <b>-f</b> flag is used, then the name specified with that flag will be used instead of <i>history</i>.</dd> 
<dt><b>-v</b> <i>level</i></dt> 
<dd>The <b>-v</b> flag is used to increase the verbosity of the program, generating messages to standard output. The <i>level</i> should be a number, where higher numbers result in more output. Level one will print totals of the various actions done (not valid if a new <i>history</i> file is not written), level two will print a report on each individual file, while level five results in multiple lines of output for every history line processed.</dd> 
<dt><b>-w</b> <i>number</i></dt> 
<dd>Use the <b>-w</b> flag to &quot;warp&quot; time so that <b>expire</b> thinks it is running at some time other than the current time. The value should be a signed floating point number indicating the number of days to use as the offset.</dd> 
<dt><b>-x</b></dt> 
<dd>If the <b>-x</b> flag is used, then <b>expire</b> will not create any new history files. This is most useful when combined with the <b>-n</b> and <b>-t</b> flags to see how different expiration policies would change the amount of disk space used.</dd> 
<dt><b>-z</b> <i>file</i></dt> 
<dd>If the <b>-z</b> flag is used, then articles are not removed, but their names are appended to the specified <i>file</i>. See the description of <b>delayrm</b> in <a href="/docs/linux/man/8-news-daily/">news.daily</a>(8). If a filename is specified, it is taken as the control file and parsed according to the rules in <i>expire.ctl</i>. A single dash (&quot;-&quot;) may be used to read the file from standard input. If no file is specified, the file <i>pathetc</i>/expire.ctl is read.</dd>
</dl> <h2>TOMBSTONE LOG</h2>
<p>When <i>expiretombstone</i> and <i>groupbaseexpiry</i> are enabled in <i>inn.conf</i>, <b>expire</b> consumes the per-cycle deletion log produced by <b>expireover</b>, <b>innd</b>, and <b>sm -r</b> (<i>expireover.tombstone</i> and <i>cancels.tombstone</i> log files in <i>pathdb</i>) so it can drop history entries for those articles without doing a per-article &quot;SMretrieve(RETR_STAT)&quot; syscall. An empty tombstone is treated as &quot;no cancels this cycle&quot; and the slow scan is skipped entirely. See <a href="/docs/linux/man/5-inn-conf/">inn.conf</a>(5) under <i>expiretombstone</i> for the file lifecycle, locking model, and recovery story.</p> <h2>HISTORY</h2>
<p>Written by Rich $alz &lt;rsalz@uunet.uu.net&gt; for InterNetNews. Converted to POD by Julien Elie.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-ctlinnd/">ctlinnd</a>(8), <a href="/docs/linux/man/5-expire-ctl/">expire.ctl</a>(5), <a href="/docs/linux/man/8-expireover/">expireover</a>(8), <a href="/docs/linux/man/5-history/">history</a>(5), <a href="/docs/linux/man/5-inn-conf/">inn.conf</a>(5), <a href="/docs/linux/man/8-innd/">innd</a>(8), libinn_dbz(3), libinn_inndcomm(3), <a href="/docs/linux/man/8-news-daily/">news.daily</a>(8).</p>
