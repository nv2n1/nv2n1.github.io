---
title: "innduct(8)"
name: "innduct"
section: "8"
letter: "i"
url: "/docs/linux/man/8-innduct/"
description: "innduct – quickly and reliably stream Usenet articles to remote site"
---

<p>innduct – quickly and reliably stream Usenet articles to remote site</p> <h2>SYNOPSIS</h2>
<pre><code>innduct [options] site [fqdn]</code></pre><h2>DESCRIPTION</h2>
<p><b>innduct</b> implements NNTP peer-to-peer news transmission including the streaming extensions, for sending news articles to a remote site. It is intended as a replacement for <b>innfeed</b> or <b>nntpsend</b> and <b>innxmit</b>.</p>
<p>You need to run one instance of innduct for each peer site. innduct manages its interaction with <b>innd</b>, including flushing the feed as appropriate, etc., so that articles are transmitted quickly, and manages the retransmission of its own backlog. innduct includes the locking necessary to avoid multiple simutaneous invocations.</p>
<p>By default, innduct reads the default feedfile corresponding to the site <i>site</i> (ie <i>pathoutgoing</i>/<i>site</i>) and feeds it via NNTP, streaming if possible, to the host <i>fqdn</i>. If <i>fqdn</i> is not specified, it defaults to <i>site</i>.</p>
<p>innduct daemonises after argument parsing, and all logging (including error messages) are sent to syslog (facility <b>news</b>).</p>
<p>The best way to run innduct is probably to periodically invoke it for each feed (e.g. from cron), passing the <b>-q</b> option to arrange that innduct silently exits if an instance is already running for that site.</p> <h2>GENERAL OPTIONS</h2>
<dl> 
<dt><b>-f</b>|<b>--feedfile=</b><i>DIR</i><b>/</b>|<i>PATH</i></dt> 
<dd>Specifies the <i>feedfile</i> to read, and indirectly specifies the paths to be used for various associated files (see FILES, below). If specified as <i>DIR</i><b>/</b> it is taken as a directory to use, and the actual feed file used is <i>path</i>/<i>site</i>. If <i>PATH</i> or <i>DIR</i> does not start with a <b>/</b>, it is taken to be relative to <i>pathoutgoing</i> from inn.conf. The default is <i>site</i>.</dd> 
<dt><b>-q</b>|<b>--quiet-multiple</b></dt> 
<dd>Makes innduct silently exit (with status 0) if another innduct holds the lock for the site. Without <b>-q</b>, this causes a fatal error to be logged and a nonzero exit.</dd> 
<dt><b>--no-daemon</b></dt> 
<dd>Do not daemonise. innduct runs in the foreground, but otherwise operates normally (logging to syslog, etc.).</dd> 
<dt><b>--interactive</b></dt> 
<dd>Do not daemonise. innduct runs in the foreground and all messages (including all debug messages) are written to stderr rather than syslog. A control command line is also available on stdin/stdout.</dd> 
<dt><b>--no-streaming</b></dt> 
<dd>Do not try to use the streaming extensions to NNTP (for use eg if the peer can't cope when we send MODE STREAM).</dd> 
<dt><b>--no-filemon</b></dt> 
<dd>Do not try to use the file change monitoring support to watch for writes by innd to the feed file; poll it instead. (If file monitoring is not compiled in, this option just downgrades the log message which warns about this situation.)</dd> 
<dt><b>-C</b>|<b>--inndconf=</b><i>FILE</i></dt> 
<dd>Read <i>FILE</i> instead of the default <b>inn.conf</b>.</dd> 
<dt><b>--port=</b><i>PORT</i></dt> 
<dd>Connect to port <i>PORT</i> at the remote site rather than to the NNTP port (119).</dd> 
<dt><b>--chdir=</b><i>PATHRUN</i></dt> 
<dd>Change directory to <i>pathrun</i> at startup. The default is <i>pathrun</i> from inn.conf.</dd> 
<dt><b>--cli=</b><i>CLI-DIR</i><b>/</b>|<i>CLI-PATH</i>|<b>none</b></dt> 
<dd>Listen for control command line connections on <i>CLI-DIR</i><b>/</b><i>site</i> (if the value ends with a <b>/)</b> or <i>CLI-PATH</i> (if it doesn't). See CONTROLLING INNDUCT, below. Note that there is a fairly short limit on the lengths of AF_UNIX socket pathnames. If specified as <i>CLI-DIR</i><b>/</b>, the directory will be created with mode 700 if necessary. The default is <b>innduct/</b> which means to create that directory in <i>PATHRUN</i> and listen on <i>PATHRUN</i><b>/innduct/</b><i>site</i>.</dd> 
<dt><b>--help</b></dt> 
<dd>Just print a brief usage message and list of the options to stdout.</dd>
</dl>
<p>See TUNING OPTIONS below for more options.</p> <h2>CONTROLLING INNDUCT</h2>
<p>If you tell innd to drop the feed, innduct will (when it notices, which will normally be the next time it decides to flush) finish up the articles it has in hand now, and then exit. It is harmless to cause innd to flush the feed (but innduct won't notice and flushing won't start a new feedfile; you have to leave that to innduct).</p>
<p>If you want to stop innduct you can send it SIGTERM or SIGINT, or the <b>stop</b> control command, in which case it will report statistics so far and quickly exit. If innduct receives SIGKILL nothing will be broken or corrupted; you just won't see some of the article stats.</p>
<p>innduct listens on an AF_UNIX socket (by default, <i>pathrun</i><b>/innduct/</b><i>site</i>), and provides a command-line interface which can be used to trigger various events and for debugging. When a connection arrives, innduct writes a prompt, reads commands a line at a time, and writes any output back to the caller. (Everything uses unix line endings.) The cli can most easily be accessed with a program like <i>netcat-openbsd</i> (eg <b>nc.openbsd -U</b> <b>/var/run/news/innduct/</b><i>site</i>) or <i>socat</i>. The prompt is <i>site</i><b>|</b>.</p>
<p>The following control commands are supported:</p>
<dl> 
<dt><b>h</b></dt> 
<dd>Print a list of all the commands understood. This list includes undocumented commands which mess with innduct's internal state and should only be used by a developer in conjuction with the innduct source code.</dd> 
<dt><b>flush</b></dt> 
<dd>Start a new feed file and trigger a flush of the feed. (Or, cause the <i>FLUSH-FINISH-PERIOD</i> to expire early, forcibly completing a previously started flush.)</dd> 
<dt><b>stop</b></dt> 
<dd>Log statistics and exit. (Same effect as SIGTERM or SIGINT.)</dd> 
<dt><b>logstats</b></dt> 
<dd>Log statistics so far and zero the stats counters. Stats are also logged periodically, when an input file is completed and just before tidy termination.</dd> 
<dt><b>show</b></dt> 
<dd>Writes summary information about innduct's state to the current CLI connection.</dd> 
<dt><b>dump q</b>|<b>a</b></dt> 
<dd>Writes the same information about innduct's state to a plain text file <i>feedfile</i><b>_dump</b>. This overwrites any previous dump. innduct does not ever delete these dump files. <b>dump q</b> gives a summary including general state and a list of connections; <b>dump a</b> also includes information about each article innduct is dealing with.</dd> 
<dt><b>next blscan</b></dt> 
<dd>Requests that innduct rescan for new backlog files at the next <i>PERIOD</i> poll. Normally innduct assumes that any backlog files dropped in by the administrator are not urgent, and it may not get around to noticing them for <i>BACKLOG-SCAN-PERIOD</i>.</dd> 
<dt><b>next conn</b></dt> 
<dd>Resets the connection startup delay counter so that innduct may consider making a new connection to the peer right away, regardless of the setting of <i>RECONNECT-PERIOD</i>. A connection attempt will still only be made if innduct feels that it needs one, and innduct may wait up to <i>PERIOD</i> before actually starting the attempt.</dd>
</dl> <h2>TUNING OPTIONS</h2>
<p>You should not normally need to adjust these. Time intervals may specified in seconds, or as a number followed by one of the following units: <b>s m h d</b>, <b>sec min hour day</b>, <b>das hs ks Ms</b>.</p>
<dl> 
<dt><b>--max-connections=</b><i>max</i></dt> 
<dd>Restricts the maximum number of simultaneous NNTP connections per peer to <i>max</i>. There is no global limit on the number of connections used by all innducts, as the instances for different sites are entirely independent. The default is <b>10</b>.</dd> 
<dt><b>--max-queue-per-conn=</b><i>per-conn-max</i></dt> 
<dd>Restricts the maximum number of outstanding articles queued on any particular connection to <i>max</i>. (Non-streaming connections can only handle one article at a time.) The default is <b>200</b>.</dd> 
<dt><b>--max-queue-per-file=</b><i>max</i></dt> 
<dd>Restricts the maximum number articles read into core from any one input file to <i>max</i>. The default is <b>twice</b> <i>per-conn-max</i>.</dd> 
<dt><b>--feedfile-flush-size=</b><i>bytes</i></dt> 
<dd>Specifies that innduct should flush the feed and start a new feedfile when the existing feedfile size exceeds <i>bytes</i>; the effect is that the innduct will try to avoid the various batchfiles growing much beyond this size. The default is <b>100000</b>.</dd> 
<dt><b>--period-interval=</b><i>PERIOD-INTERVAL</i></dt> 
<dd>Specifies wakup interval and period granularity. innduct wakes up every <i>PERIOD-INTERVAL</i> to do various housekeeping checks. Also, many of the timeout and rescan intervals (those specified in this manual as <i>PERIOD</i>) are rounded up to the next multiple of <i>PERIOD-INTERVAL</i>. The default is <b>30s</b>.</dd> 
<dt><b>--connection-timeout=</b><i>TIME</i></dt> 
<dd>How long to allow for a connection setup attempt before giving up. The default is <b>200s</b>.</dd> 
<dt><b>--stuck-flush-timeout=</b><i>TIME</i></dt> 
<dd>How long to wait for innd to respond to a flush request before giving up. The default is <b>100s</b>.</dd> 
<dt><b>--feedfile-poll=</b><i>TIME</i></dt> 
<dd>How often to poll the feedfile for new articles written by innd if file monitoring (<i>inotify</i> or equivalent) is not available. (When file monitoring is available, there is no need for periodic checks and we wake immediately up whenever the feedfile changes.) The default is <b>5s</b>.</dd> 
<dt><b>--no-check-proportion=</b><i>PERCENT</i></dt> 
<dd>If the moving average of the proportion of articles being accepted (rather than declined) by the peer exceeds this value, innduct uses &quot;no check mode&quot; - ie it just sends the peer the articles with TAKETHIS rather than checking first with CHECK whether the article is wanted. This only affects streaming connections. The default is <b>95</b> (ie, 95%).</dd> 
<dt><b>--no-check-response-time=</b><i>ARTICLES</i></dt> 
<dd>The moving average mentioned above is an alpha-smoothed value with a half-life of <i>ARTICLES</i>. The default is <b>100</b>.</dd> 
<dt><b>--reconnect-interval=</b><i>RECONNECT-PERIOD</i></dt> 
<dd>Limits initiation of new connections to one each <i>RECONNECT-PERIOD</i>. This applies to reconnections if the peer has been down, and also to ramping up the number of connections we are using after startup or in response to an article flood. The default is <b>1000s</b>.</dd> 
<dt><b>--flush-retry-interval=</b><i>PERIOD</i></dt> 
<dd>If our attempt to flush the feed failed (usually this will be because innd is not running), try again after <i>PERIOD</i>. The default is <b>1000s</b>.</dd> 
<dt><b>--earliest-deferred-retry=</b><i>PERIOD</i></dt> 
<dd>When the peer responds to our offer of an article with a 431 or 436 NNTP response code, indicating that the article has already been offered to it by another of its peers, and that we should try again, we wait at least <i>PERIOD</i>. before offering the article again. The default is <b>100s</b>.</dd> 
<dt><b>--backlog-rescan-interval=</b><i>BACKLOG-SCAN-PERIOD</i></dt> 
<dd>We scan the directory containing <i>feedfile</i> for backlog files at least every <i>BACKLOG-SCAN-PERIOD</i>, in case the administrator has manually dropped in a file there for processing. The default is <b>300s</b>.</dd> 
<dt><b>--max-flush-interval=</b><i>PERIOD</i></dt> 
<dd>We flush the feed and start a new feedfile at least every <i>PERIOD</i> even if the current instance of the feedfile has not reached the size threshold. The default is <b>100000s</b>.</dd> 
<dt><b>--flush-finish-timeout=</b><i>FLUSH-FINISH-PERIOD</i></dt> 
<dd>If we flushed <i>FLUSH-FINISH-PERIOD</i> ago, and are still trying to finish processing articles that were written to the old feed file, we forcibly and violently make sure that we can finish the old feed file: we abandon and defer all the work, which includes unceremoniously dropping any connections on which we've sent some of those articles but not yet had replies, as they're probably stuck somehow. The default is <b>2000s</b>.</dd> 
<dt><b>--idle-timeout=</b><i>PERIOD</i></dt> 
<dd>Connections which have had no activity for <i>PERIOD</i> will be closed. This includes connections where we have sent commands or articles but have not yet had the responses, so this same value doubles as the timeout after which we conclude that the peer is unresponsive or the connection has become broken. The default is <b>1000s</b>.</dd> 
<dt><b>--stats-log-interval=</b><i>PERIOD</i></dt> 
<dd>Log statistics at least every <i>PERIOD</i> The default is <b>2500s</b>.</dd> 
<dt><b>--low-volume-thresh=</b><i>WIN-THRESH </i><b>--low-volume-window=</b><i>PERIOD </i></dt> 
<dd>If innduct has only one connection to the peer, and has processed fewer than <i>WIN-THRESH</i> articles in the last <i>PERIOD</i> and also no articles in the last <i>PERIOD-INTERVAL</i> it will close the connection quickly. That is, innduct switches to a mode where it opens a connection for each article (or, perhaps, each handful of articles arriving together). The default is to close if fewer than <b>3</b> articles in the last <b>1000s</b>.</dd> 
<dt><b>--max-bad-input-data-ratio=</b><i>PERCENT</i></dt> 
<dd>We tolerate up to this proportion of badly-formatted lines in the feedfile and other input files. Every badly-formatted line is logged, but if there are too many we conclude that the corruption to our on-disk data is too severe, and crash; to successfully restart, administrator intervention will be required. This avoids flooding the logs with warnings and also arranges to abort earlyish if an attempt is made to process a file in the wrong format. We need to tolerate a small proportion of broken lines, if for no other reason than that a crash might leave a half-blanked-out entry. The default is <b>1</b> (ie, 1%).</dd> 
<dt><b>--max-bad-input-data-init=</b><i>LINES</i></dt> 
<dd>Additionally, we tolerate this number of additional badly-formatted lines, so that if the badly-formatted lines are a few but at the start of the file, we don't crash immediately. The default is <b>30</b> (which would suffice to ignore one whole corrupt 4096-byte disk block filled with random data, or one corrupt 1024-byte disk block filled with an inappropriate text file with a mean line length of at least 35).</dd>
</dl> <h2>INNDUCT VS INNFEED/NNTPSEND/INNXMIT</h2>
<dl> 
<dt><b>innfeed</b></dt> 
<dd>does roughly the same thing as innduct. However, the way it receives information from innd can result in articles being lost (not offered to peers) if innfeed crashes for any reason. This is an inherent defect in the innd channel feed protocol. innduct uses a file feed, constantly &quot;tailing&quot; the feed file, and where implemented uses <b>inotify</b>(2) to reduce the latency which would come from having to constantly poll the feed file. innduct is much smaller and simpler, at &lt;5kloc to innfeed's ~25kloc. innfeed needs a separate helper script or similar infrastructure (of which there is an example in its manpage), whereas innduct can be run directly and doesn't need help from shell scripts. However, innfeed is capable of feeding multiple peers from a single innfeed instance, whereas each innduct process handles exactly one peer.</dd> 
<dt><b>nntpsend</b></dt> 
<dd>processes feed files in batch mode. That is, you have to periodically invoke nntpsend, and when you do, the feed is flushed and articles which arrived before the flush are sent to the peer. This introduces a batching delay, and also means that the NNTP connection to the peer needs to be remade at each batch. nntpsend (which uses innxmit) cannot make use of multiple connections to a single peer site. However, nntpsend automatically find which sites need feeding by looking in <i>pathoutgoing</i>, whereas the administrator needs to arrange to invoke innduct separately for each peer.</dd> 
<dt><b>innxmit</b></dt> 
<dd>is the actual NNTP feeder program used by nntpsend.</dd>
</dl>

<table> <tr> <td></td> <td><b>innfeed</b></td> <td><b>innduct</b></td> <td><b>nntpsend/innxmit</b></td> </tr> <tr> <td>realtime feed</td> <td>Yes</td> <td>Yes</td> <td>No</td> </tr> <tr> <td>reliable</td> <td>No</td> <td>Yes</td> <td>Yes</td> </tr> <tr> <td>source code size</td> <td>24kloc</td> <td>4.6kloc</td> <td>1.9kloc</td> </tr> <tr> <td>invoke once for all sites</td> <td>Yes</td> <td>No</td> <td>Yes</td> </tr> <tr> <td>number of processes</td> <td>one</td> <td>1/site</td> <td>2/site, intermittently</td> </tr>
</table> <h2>EXIT STATUS</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>An instance of innduct is already running for this <i>feedfile</i> and <b>-q</b> was specified.</dd> 
<dt><b>4</b></dt> 
<dd>The feed has been dropped by innd, and we (or previous innducts) have successfully offered all the old articles to the peer site. Our work is done.</dd> 
<dt><b>8</b></dt> 
<dd>innduct was invoked with bad options or command line arguments. The error message will be printed to stderr, and also (if any options or arguments were passed at all) to syslog with severity <b>crit</b>.</dd> 
<dt><b>12</b></dt> 
<dd>Things are going wrong, hopefully shortage of memory, system file table entries; disk IO problems; disk full; etc. The specifics of the error will be logged to syslog with severity <b>err</b> (if syslog is working!)</dd> 
<dt><b>16</b></dt> 
<dd>Things are going badly wrong in an unexpected way: system calls which are not expected to fail are doing so, or the protocol for communicating with innd is being violated, or some such. Details will be logged with severity <b>crit</b> (if syslog is working!)</dd> 
<dt><b>24</b>-<b>27</b></dt> 
<dd>These exit statuses are used by children forked by innduct to communicate to the parent. You should not see them. If you do, it is a bug.</dd>
</dl> <h2>FILES</h2>
<p>innduct dances a somewhat complicated dance with innd to make sure that everything goes smoothly and that there are no races. (See the two ascii-art diagrams in README.states for details of the protocol.) Do not mess with the feedfile and other associated files, other than as explained here:</p>
<dl> 
<dt><i>pathrun</i></dt> 
<dd>Default current working directory for innduct, and also default grandparent directory for the command line socket.</dd> 
<dt><i>pathoutgoing</i>/<i>site</i></dt> 
<dd>Default <i>feedfile</i>.</dd> 
<dt><i>feedfile</i></dt> 
<dd>Main feed file as specified in <i><a href="/docs/linux/man/5-newsfeeds/">newsfeeds</a></i>(5). This and other batchfiles used by innduct contains lines each of which is of the form <i>token</i> <i>messageid</i> where <i>token</i> is the inn storage API token. Such lines can be written by <b>Tf,Wnm</b> in a <i><a href="/docs/linux/man/5-newsfeeds/">newsfeeds</a></i>(5) entry. During processing, innduct overwrites lines in the batch files which correspond to articles it has processed: each such line is replaced with one containing only spaces. Only innd should create <i>feedfile</i>, and only innduct should remove it.</dd> 
<dt><i>feedfile</i>_lock</dt> 
<dd>Lockfile, preventing multiple innduct invocations for the same feed. A process holds this lock after it has opened the lockfile, made an fcntl F_SETLK call, and then checked with stat and fstat that the file it now has open and has locked still has the name <i>feedfile</i>_lock. (Only) the lockholder may delete the lockfile. For your convenience, after the lockfile is locked, <i>innfeed</i>'s pid, the <i>site</i>, <i>feedfile</i> and <i>fqdn</i> are all written to the lockfile. NB that stale lockfiles may contain stale data so this information should not be relied on other than for troubleshooting.</dd> 
<dt><i>feedfile</i>_flushing</dt> 
<dd>Batch file: the main feedfile is renamed to this filename by innduct before it asks inn to flush the feed. Only innduct should create, modify or remove this file.</dd> 
<dt><i>feedfile</i>_defer</dt> 
<dd>Batch file containing details of articles whose transmission has very recently been deferred at the request of the recipient site. Created, written, read and removed (only) by innduct.</dd> 
<dt><i>feedfile</i>_backlog.<i>time_t</i>.<i>inum</i></dt> 
<dd>Batch file containing details of articles whose transmission has less recently been deferred at the request of the recipient site. Created by innduct, and will also be read, updated and removed by innduct. However you (the administrator) may also safely remove backlog files.</dd> 
<dt><i>feedfile</i>_backlog<i>something</i></dt> 
<dd>Batch file manually provided by the administrator. innduct will automatically find, read and process any file matching this pattern (blanking out entries for processed articles) and eventually remove it. <i>something</i> may not contain <b>#</b> <b>~</b> or <b>/</b>.</dd> 
 
<dd>Be sure to have finished writing the file before you rename it to match the pattern <i>feedfile</i><b>_backlog</b>*, as otherwise innduct may find and process the file, and even think it has finished it, before you have written the complete file. You may also safely remove backlog files.</dd> 
<dt><i>pathrun</i><b>/innduct/</b><b></b><i>site</i></dt> 
<dd>Default AF_UNIX listening socket for the control command line. See CONTROLLING INNDUCT, above.</dd> 
<dt><i>feedfile</i>_dump</dt> 
<dd>On request via a control connection innduct dumps a summary of its state to this text file. This is mostly useful for debugging.</dd> 
<dt>/etc/news/inn.conf</dt> 
<dd>Used for <i>pathoutgoing</i> (to compute default <i>feedfile</i> and associated paths), <i>pathrun</i> (to compute default <i>PATHRUN</i> and hence effective default <i>CLI-DIR</i> and <i>CLI-PATH</i>), for finding how to communicate with innd, and also for <i>sourceaddress</i> and/or <i>sourceaddress6</i>.</dd>
</dl> <h2>HISTORY</h2>
<p>Written by Ian Jackson &lt;ijackson@chiark.greenend.org.uk&gt;</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-inn-conf/">inn.conf</a>(5), <a href="/docs/linux/man/8-innd/">innd</a>(8), <a href="/docs/linux/man/5-newsfeeds/">newsfeeds</a>(5)</p>
