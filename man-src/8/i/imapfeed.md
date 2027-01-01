---
title: "imapfeed(8)"
name: "imapfeed"
section: "8"
letter: "i"
url: "/docs/linux/man/8-imapfeed/"
description: "innfeed, imapfeed – Multi-host, multi-connection, streaming NNTP feeder"
---

<p>innfeed, imapfeed – Multi-host, multi-connection, streaming NNTP feeder</p> <h2>SYNOPSIS</h2>
<pre><code>innfeed [-ChmMvxyz] [-a spool-dir] [-b directory] [-c config-file] [-d log-level] [-e bytes] [-l logfile] [-o bytes] [-p pid-file] [-s command] [-S status-file] [file]</code></pre><h2>DESCRIPTION</h2>
<p><b>innfeed</b> implements the NNTP protocol for transferring news between computers. It handles the standard IHAVE protocol as well as the CHECK/TAKETHIS streaming extension. <b>innfeed</b> can feed any number of remote hosts at once and will open multiple connections to each host if configured to do so. The only limitations are the process limits for open file descriptors and memory.</p>
<p>As an alternative to using NNTP, INN may also be fed to an IMAP server. This is done by using an executable called <b>imapfeed</b>, which is identical to <b>innfeed</b> except for the delivery process. The new version has two types of connections: an LMTP connection to deliver regular messages and an IMAP connection to handle control messages.</p>
<p>Used in conjunction with delayer(8), <b>innfeed</b> can send a delayed feed to remote peers or to another local instance of <b>innd</b>, notably to permit the rejection of spam before it actually arrives.</p> <h2>MODES</h2>
<p><b>innfeed</b> has three modes of operation: channel, funnel-file and batch.</p>
<p>Channel mode is used when no filename is given on the command line, the <i>input-file</i> keyword is <i>not</i> given in the config file, <i>and</i> the <b>-x</b> option is <i>not</i> given. In channel mode, <b>innfeed</b> runs with stdin connected via a pipe to <b>innd</b>. Whenever <b>innd</b> closes this pipe (and it has several reasons during normal processing to do so), <b>innfeed</b> will exit. It first will try to finish sending all articles it was in the middle of transmitting, before issuing a QUIT command. This means <b>innfeed</b> may take a while to exit depending on how slow your peers are. It never (well, almost never) just drops the connection. The recommended way to restart <b>innfeed</b> when run in channel mode is therefore to tell <b>innd</b> to close the pipe and spawn a new <b>innfeed</b> process. This can be done with &quot;ctlinnd flush <i>feed</i>&quot; where <i>feed</i> is the name of the <b>innfeed</b> channel feed in the <i>newsfeeds</i> file.</p>
<p>Funnel-file mode is used when a filename is given as an argument or the <i>input-file</i> keyword is given in the config file. In funnel-file mode, it reads the specified file for the same formatted information as <b>innd</b> would give in channel mode. It is expected that <b>innd</b> is continually writing to this file, so when <b>innfeed</b> reaches the end of the file, it will check periodically for new information. To prevent the funnel file from growing without bounds, you will need to periodically move the file to the side (or simply remove it) and have <b>innd</b> flush the file. Then, after the file is flushed by <b>innd</b>, you can send <b>innfeed</b> a SIGALRM, and it too will close the file and open the new file created by <b>innd</b>. Something like:</p>

<pre>    innfeed -p &lt;pathrun in inn.conf&gt;/innfeed.pid my-funnel-file &amp;
    while true; do
        sleep 43200
        rm -f my-funnel-file
        ctlinnd flush funnel-file-site
        kill -ALRM `cat &lt;pathrun&gt;/innfeed.pid`
    done
</pre>
<p>Batch mode is used when the <b>-x</b> flag is used. In batch mode, <b>innfeed</b> will ignore stdin, and will simply process any backlog created by a previously running <b>innfeed</b>. This mode is not normally needed as <b>innfeed</b> will take care of backlog processing.</p> <h2>CONFIGURATION</h2>
<p><b>innfeed</b> expects a couple of things to be able to run correctly: a directory where it can store backlog files and a configuration file to describe which peers it should handle.</p>
<p>The configuration file is described in <a href="/docs/linux/man/5-innfeed-conf/">innfeed.conf</a>(5). The <b>-c</b> option can be used to specify a different file, and <b>-b</b> to specify a different backlog directory. The <i>backlog-*</i> keys in the configuration file parameterize the behaviour of backlogging. For each peer (say, &quot;foo&quot;), <b>innfeed</b> manages up to 4 files in the backlog directory:</p>
<ul> <li>A <i>foo.lock</i> file, which prevents other instances of <b>innfeed</b> from interfering with this one.</li> <li>A <i>foo.input</i> file which has old article information <b>innfeed</b> is reading for re-processing.</li> <li>A <i>foo.output</i> file where <b>innfeed</b> is writing information on articles that could not be processed (normally due to a slow or blocked peer). Every <i>backlog-rotate-period</i> seconds, <b>innfeed</b> checks whether it is not empty, and, if no <i>foo</i> file exists and <i>foo.input</i> is empty, will then rename <i>foo.output</i> to <i>foo.input</i> and start reading from it.</li> <li>A <i>foo</i> file that is never created by <b>innfeed</b>, but if <b>innfeed</b> notices it when checking every <i>backlog-newfile-period</i> seconds, it will rename it to <i>foo.input</i> at the next opportunity (every <i>backlog-rotate-period</i> seconds if <i>foo.input</i> is empty) and will start reading from it. This lets you create a batch file and put it in a place where <b>innfeed</b> will find it.</li>
</ul>
<p>You should never alter the <i>foo.input</i> or <i>foo.output</i> files of a running <b>innfeed</b>. The format of these last three files is one of the following:</p>

<pre>    /path/to/article &lt;message-id&gt;
    @token@ &lt;message-id&gt;
</pre>
<p>This is the same as the first two fields of the lines <b>innd</b> feeds to <b>innfeed</b>, and the same as the first two fields of the lines of the batch file <b>innd</b> will write if <b>innfeed</b> is unavailable for some reason. When <b>innfeed</b> processes its own batch files, it ignores everything after the first two whitespace separated fields, so moving the <b>innd</b>-created batch file to the appropriate spot will work, even though the lines have extra fields.</p>
<p>The first field can also be a storage API token. The two types of lines can be intermingled; <b>innfeed</b> will use the storage manager if appropriate, and otherwise treat the first field as a filename to read directly.</p>
<p><b>innfeed</b> writes its current status to the file <i>innfeed.status</i> (or the file given by the <b>-S</b> option). This file contains details on the process as a whole, and on each peer this instance of <b>innfeed</b> is managing.</p>
<p>If <b>innfeed</b> is told to send an article to a host it is not managing, then the article information will be put into a file matching the pattern <i>innfeed-dropped.*</i>, with part of the file name matching the pid of the <b>innfeed</b> process that is writing to it. <b>innfeed</b> will not process this file except to write to it. If nothing is written to the file, then it will be removed if <b>innfeed</b> exits normally. Otherwise, the file remains, and <b>procbatch</b> can be invoked to process it afterwards.</p> <h2>SIGNALS</h2>
<p>Upon receipt of a SIGALRM, <b>innfeed</b> will close the funnel file specified on the command line, and will reopen it (see funnel file description above).</p>
<p><b>innfeed</b> with catch SIGINT and will write a large debugging snapshot of the state of the running system into a file named <i>innfeed.snapshot</i> in <i>pathlog</i>.</p>
<p><b>innfeed</b> will catch SIGHUP and will reload both the config and the log files. See <a href="/docs/linux/man/5-innfeed-conf/">innfeed.conf</a>(5) for more details.</p>
<p><b>innfeed</b> will catch SIGCHLD and will close and reopen all backlog files.</p>
<p><b>innfeed</b> will catch SIGTERM and will do an orderly shutdown.</p>
<p>Upon receipt of a SIGUSR1, <b>innfeed</b> will increment the debugging level by one; receipt of a SIGUSR2 will decrement it by one. The debugging level starts at zero (unless the <b>-d</b> option it used), in which case no debugging information is emitted. A larger value for the level means more debugging information. Numbers up to 5 are currently useful.</p> <h2>SYSLOG ENTRIES</h2>
<p>There are 3 different categories of syslog entries for statistics: host, connection and global.</p>
<p>The host statistics are generated for a given peer at regular intervals after the first connection is made (or, if the remote is unreachable, after spooling starts). The host statistics give totals over all connections that have been active during the given time frame. For example (broken here to fit the page, with &quot;vixie&quot; being the peer):</p>

<pre>    May 23 12:49:08 news innfeed[16015]: vixie checkpoint
        seconds 1381 offered 2744 accepted 1286 refused 1021
        rejected 437 missing 0 accsize 8506220 rejsize 142129
        spooled 990 on_close 0 unspooled 240 deferred 10/15.3
        requeued 25 queue 42.1/100:14,35,13,4,24,10
</pre>
<p>The meanings of these fields are:</p>
<dl> 
<dt>seconds</dt> 
<dd>The time since <b>innfeed</b> connected to the host or since the statistics were reset by a &quot;final&quot; log entry.</dd> 
<dt>offered</dt> 
<dd>The number of IHAVE commands sent to the host if it is not in streaming mode. The sum of the number of TAKETHIS commands sent when no-CHECK mode is in effect plus the number of CHECK commands sent in streaming mode (when no-CHECK mode is not in effect).</dd> 
<dt>accepted</dt> 
<dd>The number of articles which were sent to the remote host and accepted by it.</dd> 
<dt>refused</dt> 
<dd>The number of articles offered to the host that it indicated it did not want because it had already seen the message-ID. The remote host indicates this by sending a 435 response to an IHAVE command or a 438 response to a CHECK command.</dd> 
<dt>rejected</dt> 
<dd>The number of articles transferred to the host that it did not accept because it determined either that it already had the article or it did not want it because of the article's Newsgroups or Distribution header fields, etc. The remote host indicates that it is rejecting the article by sending a 437 or 439 response after <b>innfeed</b> sent the entire article.</dd> 
<dt>missing</dt> 
<dd>The number of articles which <b>innfeed</b> was told to offer to the host but which were not present in the article spool. These articles were probably cancelled or expired before <b>innfeed</b> was able to offer them to the host.</dd> 
<dt>accsize</dt> 
<dd>The number of bytes of all accepted articles transferred to the host.</dd> 
<dt>rejsize</dt> 
<dd>The number of bytes of all rejected articles transferred to the host.</dd> 
<dt>spooled</dt> 
<dd>The number of article entries that were written to the <i>.output</i> backlog file because the articles either could not be sent to the host or were refused by it. Articles are generally spooled either because new articles are arriving more quickly than they can be offered to the host, or because <b>innfeed</b> closed all the connections to the host and pushed all the articles currently in progress to the <i>.output</i> backlog file.</dd> 
<dt>on_close</dt> 
<dd>The number of articles that were spooled when <b>innfeed</b> closed all the connections to the host.</dd> 
<dt>unspooled</dt> 
<dd>The number of article entries that were read from the <i>.input</i> backlog file.</dd> 
<dt>deferred</dt> 
<dd>The first number is the number of articles that the host told <b>innfeed</b> to retry later by sending a 431 or 436 response. <b>innfeed</b> immediately puts these articles back on the tail of the queue. <p>The second number is the average (mean) size of deferred articles during the previous logging interval</p> </dd> 
<dt>requeued</dt> 
<dd>The number of articles that were in progress on connections when <b>innfeed</b> dropped those connections and put the articles back on the queue. These connections may have been broken by a network problem or became unresponsive causing <b>innfeed</b> to time them out.</dd> 
<dt>queue</dt> 
<dd>The first number is the average (mean) queue size during the previous logging interval. The second number is the maximum allowable queue size. The third number is the percentage of the time that the queue was empty. The fourth through seventh numbers are the percentages of the time that the queue was &gt;0% to 25% full, 25% to 50% full, 50% to 75% full, and 75% to &lt;100% full. The last number is the percentage of the time that the queue was totally full.</dd>
</dl>
<p>If the <b>-z</b> option is used (see below), then when the peer stats are generated, each connection will log its stats too. For example, for connection number zero (from a set of five):</p>

<pre>    May 23 12:49:08 news innfeed[16015]: vixie:0 checkpoint
        seconds 1381 offered 596 accepted 274 refused 225
        rejected 97 accsize 773623 rejsize 86591
</pre>
<p>If you only open a maximum of one connection to a remote, then there will be a close correlation between connection numbers and host numbers, but in general you cannot tie the two sets of number together in any easy or very meaningful way. When a connection closes, it will always log its stats.</p>
<p>If all connections for a host get closed together, then the host logs its stats as &quot;final&quot; and resets its counters. If the feed is so busy that there is always at least one connection open and running, then after some amount of time (set via the config file), the host stats are logged as final and reset. This is to make generating higher level stats from log files, by other programs, easier.</p>
<p>There is one log entry that is emitted for a host just after its last connection closes and <b>innfeed</b> is preparing to exit. This entry contains counts over the entire life of the process. The &quot;seconds&quot; field is from the first time a connection was successfully built, or the first time spooling started. If a host has been completely idle, it will have no such log entry.</p>

<pre>    May 23 12:49:08 news innfeed[16015]: decwrl global
        seconds 1381 offered 34 accepted 22 refused 3 rejected 7
        missing 0 accsize 81277 rejsize 12738 spooled 0 unspooled 0
</pre>
<p>The final log entry is emitted immediately before exiting. It contains a summary of the statistics over the entire life of the process.</p>

<pre>    Feb 13 14:43:41 news innfeed[22344]: ME global
        seconds 15742 offered 273441 accepted 45750 refused 222008
        rejected 3334 missing 217 accsize 93647166 rejsize 7421839
        spooled 10 unspooled 0
</pre> <h2>OPTIONS</h2>
<p><b>innfeed</b> takes the following options.</p>
<dl> 
<dt><b>-a</b> <i>spool-dir</i></dt> 
<dd>The <b>-a</b> flag is used to specify the top of the article spool tree. <b>innfeed</b> does a <a href="/docs/linux/man/2-chdir/">chdir</a>(2) to this directory, so it should probably be an absolute path. The default is <i>patharticles</i> as set in <i>inn.conf</i>.</dd> 
<dt><b>-b</b> <i>directory</i></dt> 
<dd>The <b>-b</b> flag may be used to specify a different directory for backlog file storage and retrieval, as well as for lock files. If the path is relative, then it is relative to <i>pathspool</i> as set in <i>inn.conf</i>. The default is &quot;innfeed&quot;. <p>You are encouraged to use the <i>backlog-directory</i> parameter in the configuration file to declare a specific directory, as otherwise <b>news.daily</b> won't get it and some maintenance operations on the backlog directory won't be performed.</p> </dd> 
<dt><b>-c</b> <i>config-file</i></dt> 
<dd>The <b>-c</b> flag may be used to specify a different config file from the default value. If the path is relative, then it is relative to <i>pathetc</i> as set in <i>inn.conf</i>. The default is <i>innfeed.conf</i>. <p>Note that if you use a different name than the default one, and also change the default setting of <i>log-file</i> or <i>pid-file</i> in the configuration file, <b>scanlogs</b> will not be able to rotate the debug log files (their names are searched in <i>innfeed.conf</i> and <i>innfeed-delayed.conf</i>). Other maintenance operations performed by <b>news.daily</b> won't also be done if <i>backlog-directory</i> is changed from its default in a configuration file named differently.</p> </dd> 
<dt><b>-C</b></dt> 
<dd>The <b>-C</b> flag is used to have <b>innfeed</b> simply check the config file, report on any errors and then exit.</dd> 
<dt><b>-d</b> <i>log-level</i></dt> 
<dd>The <b>-d</b> flag may be used to specify the initial logging level. All debugging messages go to stderr (which may not be what you want, see the <b>-l</b> flag below).</dd> 
<dt><b>-e</b> <i>bytes</i></dt> 
<dd>The <b>-e</b> flag may be used to specify the size limit (in bytes) for the <i>.output</i> backlog files <b>innfeed</b> creates. If the output file gets bigger than 10% more than the given number, <b>innfeed</b> will replace the output file with the tail of the original version. The default value is &quot;0&quot;, which means there is no limit.</dd> 
<dt><b>-h</b></dt> 
<dd>Use the <b>-h</b> flag to print the usage message.</dd> 
<dt><b>-l</b> <i>logfile</i></dt> 
<dd>The <b>-l</b> flag may be used to specify a different log file from stderr. As <b>innd</b> starts <b>innfeed</b> with stderr attached to <i>/dev/null</i>, using this option can be useful in catching any abnormal error messages, or any debugging messages (all &quot;normal&quot; errors messages go to syslog). <p>You are encouraged to use the <i>log-file</i> parameter in the configuration file to declare a specific file name, as otherwise <b>scanlogs</b> won't get it and the log file won't be rotated.</p> </dd> 
<dt><b>-m</b></dt> 
<dd>The <b>-m</b> flag is used to turn on logging of all missing articles. Normally, if an article is missing, <b>innfeed</b> keeps a count, but logs no further information. When this flag is used, details about message-IDs and expected path names are logged.</dd> 
<dt><b>-M</b></dt> 
<dd>If <b>innfeed</b> has been built with mmap support, then the <b>-M</b> flag turns OFF the use of mmap(); otherwise, it has no effect.</dd> 
<dt><b>-o</b> <i>bytes</i></dt> 
<dd>The <b>-o</b> flag sets a value of the maximum number of bytes of article data <b>innfeed</b> is supposed to keep in memory. This does not work properly yet.</dd> 
<dt><b>-p</b> <i>pid-file</i></dt> 
<dd>The <b>-p</b> flag is used to specify the file name to write the pid of the process into. A relative path is relative to <i>pathrun</i> as set in <i>inn.conf</i>. The default is <i>innfeed.pid</i>. <p>You are encouraged to use the <i>pid-file</i> parameter in the configuration file to declare a specific file name, as otherwise <b>scanlogs</b> won't get it and the log file won't be properly flushed before being rotated.</p> </dd> 
<dt><b>-s</b> <i>command</i></dt> 
<dd>The <b>-s</b> flag specifies the name of a command to run in a subprocess and read article information from. This is similar to channel mode operation, only that <i>command</i> takes the place usually occupied by <b>innd</b>.</dd> 
<dt><b>-S</b> <i>status-file</i></dt> 
<dd>The <b>-S</b> flag specifies the name of the file to write the periodic status to. If the path is relative, it is considered relative to <i>pathlog</i> as set in <i>inn.conf</i>. The default is <i>innfeed.status</i>.</dd> 
<dt><b>-v</b></dt> 
<dd>When the <b>-v</b> flag is given, version information is printed to stderr and then <b>innfeed</b> exits.</dd> 
<dt><b>-x</b></dt> 
<dd>The <b>-x</b> flag is used to tell <b>innfeed</b> not to expect any article information from <b>innd</b> but just to process any backlog files that exist and then exit.</dd> 
<dt><b>-y</b></dt> 
<dd>The <b>-y</b> flag is used to allow dynamic peer binding. If this flag is used and article information is received from <b>innd</b> that specifies an unknown peer, then the peer name is taken to be the IP name too, and an association with it is created. Using this, it is possible to only have the global defaults in the <i>innfeed.conf</i> file, provided the peer name as used by <b>innd</b> is the same as the IP name. <p>Note that <b>innfeed</b> with <b>-y</b> and no peer in <i>innfeed.conf</i> would cause a problem that <b>innfeed</b> drops the first article.</p> </dd> 
<dt><b>-z</b></dt> 
<dd>The <b>-z</b> flag is used to cause each connection, in a parallel feed configuration, to report statistics when the controller for the connections prints its statistics.</dd>
</dl> <h2>BUGS</h2>
<p>When using the <b>-x</b> option, the config file entry's <i>initial-connections</i> field will be the total number of connections created and used, no matter how many big the batch file, and no matter how big the <i>max-connections</i> field specifies. Thus a value of &quot;0&quot; for <i>initial-connections</i> means nothing will happen in <b>-x</b> mode.</p>
<p><b>innfeed</b> does not automatically grab the file out of <i>pathoutgoing</i>. This needs to be prepared for it by external means.</p>
<p>Probably too many other bugs to count.</p> <h2>ALTERNATIVE</h2>
<p>An alternative to <b>innfeed</b> can be <b>innduct</b>, maintained by Ian Jackson and available at &lt;http://www.chiark.greenend.org.uk/ucgi/~ian/git-manpage/innduct.git/innduct.8&gt;. It is intended to solve a design issue in the way <b>innfeed</b> works. As a matter of fact, the program feed protocol spoken between <b>innd</b> and <b>innfeed</b> is lossy: if <b>innfeed</b> dies unexpectedly, articles which <b>innd</b> has written to the pipe to <b>innfeed</b> will be skipped. <b>innd</b> has no way of telling which articles those are, no useful records, and no attempts to resend these articles.</p> <h2>FILES</h2>
<dl> 
<dt><i>pathbin</i>/innfeed</dt> 
<dd>The binary program itself.</dd> 
<dt><i>pathetc</i>/innfeed.conf</dt> 
<dd>The configuration file.</dd> 
<dt><i>pathspool</i>/innfeed</dt> 
<dd>The directory for backlog files.</dd>
</dl> <h2>HISTORY</h2>
<p>Written by James Brister &lt;brister@vix.com&gt; for InterNetNews. Converted to POD by Julien Elie.</p>
<p>Earlier versions of <b>innfeed</b> (up to 0.10.1) were shipped separately; <b>innfeed</b> is now part of INN and shares the same version number.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-ctlinnd/">ctlinnd</a>(8), delayer(8), <a href="/docs/linux/man/5-inn-conf/">inn.conf</a>(5), <a href="/docs/linux/man/5-innfeed-conf/">innfeed.conf</a>(5), <a href="/docs/linux/man/8-innd/">innd</a>(8), <a href="/docs/linux/man/8-procbatch/">procbatch</a>(8).</p>
