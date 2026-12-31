---
title: "innd(8)"
name: "innd"
section: "8"
letter: "i"
url: "/docs/linux/man/8-innd/"
description: "innd – InterNetNews daemon"
---

<p>innd – InterNetNews daemon</p> <h2>SYNOPSIS</h2>
<pre><code>innd [-adfNrsSu] [-4 address] [-6 address] [-c days] [-H count] [-i count] [-l size] [-m mode] [-n flag] [-o count] [-P port] [-t timeout] [-T count] [-X seconds]</code></pre><h2>DESCRIPTION</h2>
<p><b>innd</b>, the InterNetNews daemon, handles all incoming NNTP feeds, coordinates the storage, retransmission, and overview generation for all accepted articles, and manages the <a href="/docs/linux/man/5-active/">active</a>(5) and <a href="/docs/linux/man/5-history/">history</a>(5) databases. It handles incoming connections on the NNTP port, and also creates and listens to a local Unix-domain stream socket in order to receive articles from local processes such as <a href="/docs/linux/man/8-nnrpd/">nnrpd</a>(8) and <a href="/docs/linux/man/1-rnews/">rnews</a>(1).</p>
<p>As the master daemon, <b>innd</b> should generally be started at boot and be always running. It listens to a Unix-domain datagram socket for commands to control its activities, commands that can be sent using <a href="/docs/linux/man/8-ctlinnd/">ctlinnd</a>(8). The current status of <b>innd</b> can be obtained by running &quot;ctlinnd mode&quot;, or for more detailed output, <a href="/docs/linux/man/8-innstat/">innstat</a>(8).</p>
<p><b>innd</b> can be in one of three operating modes: running, paused, or throttled. Running is the normal mode; when the server is throttled, it closes connections and rejects new ones. Paused is like a temporary throttle, suspending <b>innd</b>'s activities but not causing the server to shut down existing connections. The mode is normally changed via <a href="/docs/linux/man/8-ctlinnd/">ctlinnd</a>(8), either by various automated processes (such as nightly article expiration) or manually by the news administrator, but <b>innd</b> will also throttle itself if it encounters ENOSPC errors in writing data or an excessive number of I/O errors (among other problems).</p>
<p><b>innd</b> normally takes care of spawning <a href="/docs/linux/man/8-nnrpd/">nnrpd</a>(8) to handle connections from news reading clients, but it can be run on a separate port from <a href="/docs/linux/man/8-nnrpd/">nnrpd</a>(8) so that feed connections and news reading connections are handled separately (this can often be faster). Normally, <b>innd</b> listens on port 119, the assigned port for NNTP; if it is desirable to run <b>innd</b> and <a href="/docs/linux/man/8-nnrpd/">nnrpd</a>(8) on separate ports, it's recommended that <a href="/docs/linux/man/8-nnrpd/">nnrpd</a>(8) be given port 119 (since many news reading clients connect only to that port) and that port 433 be used for <b>innd</b>.</p>
<p>The primary configuration files that control <b>innd</b>'s activities are <i>incoming.conf</i>, which specifies what remote sites <b>innd</b> will accept connections from, <i>newsfeeds</i>, which specifies what is to be done with incoming articles besides storing them, and <i>inn.conf</i>, which sets a wide variety of configuration parameters. Some parameters in <a href="/docs/linux/man/5-inn-conf/">inn.conf</a>(5) can also be set with command-line flags; for these, the command-line flags take precedence if used.</p>
<p><b>innd</b> must be run as the news user and news group. It will check for this at startup and fail to start if not run properly. Normally it should be started via <a href="/docs/linux/man/8-rc-news/">rc.news</a>(8) as part of the system boot up process. It relies on the setuid root helper program <a href="/docs/linux/man/8-innbind/">innbind</a>(8) to listen on a privileged port (119, 433 or 563).</p> <h2>OPTIONS</h2>
<p>For the options below that override <i>inn.conf</i> settings, see <a href="/docs/linux/man/5-inn-conf/">inn.conf</a>(5) for the default values if neither the <i>inn.conf</i> setting nor the command-line option is given.</p>
<dl> 
<dt><b>-4</b> <i>address</i></dt> 
<dd>Normally, <b>innd</b> binds to all local IP addresses (unless <i>bindaddress</i> is set in <i>inn.conf</i>). If this option is given, it specifies the IP address that INN should bind as. This is only relevant for servers with multiple local IP addresses. The IP address must be in dotted-quad (&quot;nnn.nnn.nnn.nnn&quot;) format. <p>If this option is specified, it's the same as setting <i>bindaddress</i> in <i>inn.conf</i> and may cause changes in whether INN binds to an IPv6 address as well. See <a href="/docs/linux/man/5-inn-conf/">inn.conf</a>(5) for more details and also the <b>-6</b> flag for <b>innd</b>.</p> <p>This option has no effect when systemd socket activation is used.</p> </dd> 
<dt><b>-6</b> <i>address</i></dt> 
<dd>Only applies when INN has been built with IPv6 support. Normally <b>innd</b> binds to all local IP addresses (unless <i>bindaddress6</i> is set in <i>inn.conf</i>). If this option is given, it specifies the IPv6 address that INN should bind to. The IPv6 address must be in colon-separated RFC 4291 format (&quot;n:n:n:n:n:n:n:n&quot;). <p>If this option is specified, it's the same as setting <i>bindaddress6</i> in <i>inn.conf</i> and may cause changes in whether INN binds to an IPv4 address as well. See <a href="/docs/linux/man/5-inn-conf/">inn.conf</a>(5) for more details and also the <b>-4</b> flag for <b>innd</b>.</p> <p>This option has no effect when systemd socket activation is used.</p> </dd> 
<dt><b>-a</b></dt> 
<dd>By default, if a host connects to <b>innd</b> but is not listed in <i>incoming.conf</i>, the connection is handed off to <b>nnrpd</b> (or rejected if <i>noreader</i> is set in <i>inn.conf</i>). If <b>-a</b> is given, <i>incoming.conf</i> is ignored and any host can connect and transfer articles. This flag should never be used with an accessible server connected to Usenet; it would open the server up for all sorts of abuse.</dd> 
<dt><b>-c</b> <i>days</i></dt> 
<dd><b>innd</b> normally rejects any article that is older (in days) than the value of <i>artcutoff</i> in <i>inn.conf</i>. This option, if given, overrides the value of that setting. If <i>days</i> is 0, this check is suppressed and <b>innd</b> will accept articles regardless of how old they are. <p>Note that rejected articles are remembered during the number of days specified by the &quot;/remember/&quot; line in <a href="/docs/linux/man/5-expire-ctl/">expire.ctl</a>(5). You'll have to wait that number of days before being able to inject again an article with the same previously rejected Message-ID.</p> <p>In case you need re-injecting articles before that amount of time, you'll have to set &quot;/remember/&quot; to &quot;0&quot; in <i>expire.ctl</i>, run the <b>expire</b> process (for instance via <b>news.daily</b> called with the same parameters as in crontab, plus &quot;notdaily&quot;) and undo the change in <i>expire.ctl</i>. All previously rejected or removed articles will then not be considered as duplicate if their Message-ID is proposed.</p> </dd> 
<dt><b>-d</b>, <b>-f</b></dt> 
<dd><b>innd</b> normally puts itself into the background, points its standard output and error to log files, and disassociates itself from the terminal. Using <b>-d</b> prevents all of this, resulting in log messages being written to standard output; this is generally useful only for debugging. Using <b>-f</b> prevents the backgrounding and disassociation but still redirects output; it may be useful if you want to monitor <b>innd</b> with a program that would be confused by forks.</dd> 
<dt><b>-H</b> <i>count</i>, <b>-T</b> <i>count</i>, <b>-X</b> <i>seconds</i></dt> 
<dd>These flags control the number of connections per <i>seconds</i> seconds that are allowed. This code is meant to protect your server from newsreader clients that make too many connections per minute (and therefore these flags are probably only useful when <b>innd</b> is spawning <b>nnrpd</b>). You probably should not use these options unless you're having problems. The table used for this check is fixed at 128 entries and is used as a ring; the size was chosen to make calculating the index easy and to be fairly sure that it won't run out of space. In practice, it is unlikely that even half the table will be used at any given moment. <p>The <b>-H</b> flag limits the number of times a host is allowed to connect to the server per the time interval given by <b>-X</b>. The default is &quot;2&quot;.</p> <p>The <b>-T</b> flag limits the total number of incoming connections per the time interval given by <b>-X</b>. The maximum value is &quot;128&quot;, and the default is &quot;60&quot;.</p> <p>Note that the time interval given by <b>-X</b> is set to &quot;0&quot; by default, that is to say no control is done on the number of connections.</p> </dd> 
<dt><b>-i</b> <i>count</i></dt> 
<dd><b>innd</b> normally allows a maximum number of concurrent NNTP connections given by the value of <i>maxconnections</i> in <i>inn.conf</i>. This option, if given, overrides the value of that setting. If <i>count</i> is &quot;0&quot;, this check is suppressed.</dd> 
<dt><b>-l</b> <i>size</i></dt> 
<dd><b>innd</b> normally rejects any article larger than the value of <i>maxartsize</i> in <i>inn.conf</i>. This option, if given, overrides the value of that setting and specifies a maximum article size of <i>size</i>. If <i>size</i> is &quot;0&quot;, this check is suppressed.</dd> 
<dt><b>-m</b> <i>mode</i></dt> 
<dd>Normally, <b>innd</b> starts in the &quot;running&quot; mode. If this option is given, it specifies what mode <b>innd</b> should start in. <i>mode</i> should begin with one of &quot;g&quot;, &quot;p&quot;, or &quot;t&quot;, and the starting mode will be set to &quot;running&quot;, &quot;paused&quot;, or &quot;throttled&quot;, respectively, based on that initial letter. (&quot;g&quot; is short for &quot;go&quot;.)</dd> 
<dt><b>-N</b></dt> 
<dd>If this option is given, any filters (Perl or Python) are disabled before <b>innd</b> starts (normally, filters default to being enabled). The filters can be enabled after <b>innd</b> has started with <a href="/docs/linux/man/8-ctlinnd/">ctlinnd</a>(8).</dd> 
<dt><b>-n</b> <i>flag</i></dt> 
<dd>Whether <b>innd</b> allows (and hands off to <b>nnrpd</b>) reader connections while paused or throttled is normally determined by the value of <i>readerswhenstopped</i> in <i>inn.conf</i>. This option, if given, overrides that value. If <i>flag</i> is &quot;n&quot;, <b>innd</b> will not allow readers if it is paused or throttled. If <i>flag</i> is &quot;y&quot;, readers will be allowed regardless of <b>innd</b>'s operating mode.</dd> 
<dt><b>-o</b> <i>count</i></dt> 
<dd>This flag limits the number of file descriptors that are available for outgoing file feeds. The default is the number of available file descriptors minus some reserved for internal use (which could potentially starve <b>innd</b> of descriptors to use for accepting new connections). If <b>innd</b> has more file feeds than <i>count</i>, some of them will be buffered and only written out periodically. <p>Normally you never need to use this option, since the number of outgoing feeds is fixed, being the number of file feeds configured in <i>newsfeeds</i>, and is generally small (particularly given that <a href="/docs/linux/man/8-innfeed/">innfeed</a>(8) is now used for most outgoing feeds at large sites).</p> </dd> 
<dt><b>-P</b> <i>port</i></dt> 
<dd>The port <b>innd</b> should listen on is normally given by the value of <i>port</i> in <i>inn.conf</i>. This option, if given, overrides that value and specifies the port that <b>innd</b> should bind to.</dd> 
<dt><b>-r</b></dt> 
<dd>Instructs <b>innd</b> to renumber the <i>active</i> file after starting, just as if a &quot;ctlinnd renumber&quot; command were sent.</dd> 
<dt><b>-s</b></dt> 
<dd>Just check the syntax of the <i>newsfeeds</i> file and exit. <b>innd</b> will exit with a non-zero status if any errors are found; the actual errors will be reported via <a href="/docs/linux/man/3-syslog/">syslog</a>(3).</dd> 
<dt><b>-S</b></dt> 
<dd>Report errors found in <i>incoming.conf</i> via <a href="/docs/linux/man/3-syslog/">syslog</a>(3) and exit normally. (Yes, this is less useful than it should be.)</dd> 
<dt><b>-t</b> <i>seconds</i></dt> 
<dd>Normally, <b>innd</b> will flush any changes to history and the <i>active</i> file after 300 seconds of inactivity. This option changes that timeout to <i>seconds</i>.</dd> 
<dt><b>-u</b></dt> 
<dd>The news log (the trace information for every article accepted by <b>innd</b>) is normally buffered. This option changes the log to be unbuffered.</dd>
</dl> <h2>CONTROL MESSAGES</h2>
<p>Arriving articles that have a Control header field are called &quot;control messages&quot;. Except for cancel messages, these messages are handled by <a href="/docs/linux/man/8-controlchan/">controlchan</a>(8) via a feed set up in <i>newsfeeds</i>.</p>
<p>(Cancel messages update the history database, so they must be handled internally; the cost of syncing, locking, then unlocking would be too high given the number of cancel messages that are received. Note that if an article is cancelled before it is received by the news server, it will be rejected when it arrives since the history database has been updated; it is useful for rejecting spam before it arrives.)</p>
<p>The distribution of control messages is different than that of standard articles. Control messages are normally filed into the pseudo-newsgroup named &quot;control&quot; regardless of which newsgroup they were actually posted to. If, however, a &quot;control.&quot;<i>command</i> newsgroup exists that matches the control command, the control message will be filed into that group instead. For example, a newgroup control message will be filed in &quot;control.newgroup&quot; if that group exists; otherwise, it will be filed in &quot;control&quot;.</p>
<p>If you want to specifically feed all control messages to a given site regardless of whether the control messages would affect the newsgroups you're feeding that site, you can put the appropriate control newsgroup in the subscription list. For example, to feed all cancel messages to a given remote site (normally a bad idea), add &quot;control.cancel&quot; to its subscription list. Normally it's best to exclude the control newsgroups from feeds to keep from sending your peers more control messages than they care about. That's why the <i>newsfeeds</i> pattern &quot;!control,!control.*&quot; is as often as not specified (adding this pattern do not prevent control messages which affect the newsgroups fed to a site from being sent to it).</p>
<p>checkgroups, newgroup and rmgroup control messages receive additional special treatment. If one of these control messages is approved and posted to the newsgroup being created or removed (or to the admin group to which the checkgroups is posted), the message will be sent to all sites whose subscription patterns would cause them to receive articles posted to that group. For example, if a newgroup control message for a nonexistent newsgroup &quot;news.admin.meow&quot; is received, it will be sent to any site whose subscription pattern would cause it to receive &quot;news.admin.meow&quot; if that newsgroup existed (such as a pattern of &quot;news.admin.*&quot;). For this reason, it is correct to post newgroup messages to the newsgroup that the control message would create. It is <i>not</i> generally correct to crosspost newgroup messages to some &quot;well-propagated&quot; newsgroup; not only will this not actually improve their propagation to sites that want such control messages, but it will also cause sites that do not want those control messages to receive them. Therefore, assuming that a newgroup control message is sent to the group &quot;news.admin.meow&quot; (specified in the Newsgroups header field body) in order to create the group &quot;news.admin.meow&quot;, the sites with the following subscription patterns will receive it:</p>

<pre>    *,@news.*
    news.*
    news.*,!control,!control.*
    control,control.*
</pre>
<p>As a matter of fact, for the first pattern, &quot;control.newgroup&quot; (or &quot;control&quot;) is included in &quot;*&quot;. However, the sites with the following subscription patterns will not receive it:</p>

<pre>    *,@news.*,!control,!control.*
    comp.*,@news.*
</pre>
<p>If a control message is posted to a group whose name ends with the four characters &quot;.ctl&quot;, this suffix is stripped off and the control message is propagated as if it were posted to the base group. For example, a cancel message posted to &quot;news.admin.ctl&quot; will be sent to all sites that subscribe to &quot;control.cancel&quot; (or &quot;control&quot; if that newsgroup doesn't exist) or &quot;news.admin&quot;. This behavior is present for historical compatibility reasons and should be considered obsolete; support for the &quot;.ctl&quot; suffix may be removed in a future version of INN.</p>
<p>Finally, articles posted to newsgroups beginning with &quot;to.&quot; are treated specially. Provided that either that newsgroup exists in the <i>active</i> file or <i>mergetogroups</i> is set in <i>inn.conf</i>, the remainder of the newsgroup is taken to be a site name, as configured in <i>newsfeeds</i>, and the article is sent to sites propagating &quot;to.uunet&quot;. If <i>mergetogroups</i> is set, the article will be filed in the group named &quot;to&quot; (which must exist in the <i>active</i> file). For example, with <i>mergetogroups</i> set, an article posted to &quot;to.uunet&quot; will be filed in &quot;to&quot; and sent to the sites propagating &quot;to.uunet&quot;.</p> <h2>PROTOCOL DIFFERENCES</h2>
<p><b>innd</b> implements the NNTP commands defined in RFC 3977 (NNTP), RFC 4643 (NNTP authentication), RFC 4644 (streaming NNTP feeds) and RFC 6048 (NNTP LIST additions) with the following differences:</p>
<dl> 
<dt>1.</dt> 
<dd>A batch transfer command, XBATCH <i>byte-count</i>, is provided. This command will read <i>byte-count</i> bytes and store them for later processing by <a href="/docs/linux/man/1-rnews/">rnews</a>(1) (which must be run separately, probably from cron). See <a href="/docs/linux/man/8-innxbatch/">innxbatch</a>(8) and <b>sendxbatches</b> for more details on this extension.</dd> 
<dt>2.</dt> 
<dd>As INN is a mode-switching news server, <b>innd</b> implements a limited subset of the protocol useful for transferring news. The remaining commands are mostly only useful for readers and are implemented by <a href="/docs/linux/man/8-nnrpd/">nnrpd</a>(8). Use of the MODE READER command will cause <b>innd</b> to pass the connection to <b>nnrpd</b>.</dd> 
<dt>3.</dt> 
<dd><b>innd</b> allows a wider syntax for wildmats.</dd> 
<dt>4.</dt> 
<dd>Three commands (IHAVE, CHECK and TAKETHIS) will continue, for interoperability reasons, to return a reject code (respectively &quot;435&quot;, &quot;438&quot; and &quot;439&quot;) when the command contains a syntax error (which normally leads to &quot;501&quot;).</dd>
</dl> <h2>HEADER MODIFICATIONS</h2>
<p><b>innd</b> modifies as few article headers as possible, although it could be better in this area.</p>
<p>Empty header field bodies and header field bodies that consist of nothing but whitespace are dropped.</p>
<p>The local site's name (as set with the <i>pathhost</i> parameter in <i>inn.conf</i>) and an exclamation point are prepended to the Path header field body, provided the first site name in the Path header field body is different from the local one. In addition, <i>pathalias</i> and <i>pathcluster</i> may be similarly respectively prepended and appended as path identities immediately to the right or the left of <i>pathhost</i> in the Path header field body; see <a href="/docs/linux/man/5-inn-conf/">inn.conf</a>(5) for the details.</p>
<p>The Xref header field is removed and a new one created.</p>
<p><b>innd</b> does not rewrite incorrect header fields. For example, it will not replace an incorrect Lines header field, though it may reject such an article depending on the value of <i>linecountfuzz</i> in <i>inn.conf</i>.</p> <h2>CANCEL FEEDS</h2>
<p>In order to efficiently apply a large number of local cancels (such as from processing NoCeMs or from some other external source), INN supports a special feed mode available only to connections to the local Unix-domain socket (not to connections to any network sockets).</p>
<p>To enter this mode, connect to the Unix-domain socket (<i>pathrun</i>/nntpin) and send the command MODE CANCEL. The response will have code &quot;284&quot;. Every subsequent line sent on that connection should consist of a single message-ID. An attempt will be made to cancel that message-ID, and the server will reply &quot;289&quot; for success or &quot;484&quot; for failure. (Failure can occur, for example, if the server is paused or throttled, or the message-ID is corrupt. Failure does <i>not</i> occur if the article to be cancelled does not exist.)</p> <h2>LOGGING</h2>
<p><b>innd</b> reports all incoming articles in its log file (<i>pathlog</i>/news). This is a text file with a variable number of space-separated fields in one of the following formats:</p>

<pre>    mon dd hh:mm:ss.mmm + feed &lt;message-id&gt; site ...
    mon dd hh:mm:ss.mmm j feed &lt;message-id&gt; site ...
    mon dd hh:mm:ss.mmm c feed &lt;message-id&gt; Cancelling &lt;message-id&gt;
    mon dd hh:mm:ss.mmm - feed &lt;message-id&gt; reason
    mon dd hh:mm:ss.mmm ? feed &lt;message-id&gt; reason
</pre>
<p>There may also be hostname and/or size fields after the message-ID depending on the settings of <i>nntplinklog</i> and <i>logartsize</i> in <i>inn.conf</i>.</p>
<p>The first three fields are the date and time to millisecond resolution. The fifth field is the site that sent the article (based on the Path header field body) and the sixth field is the article's Message-ID; they will be a question mark if the information is not available.</p>
<p>The fourth field indicates whether the article was accepted or not. If it is a plus sign, then the article was accepted. If it is the letter &quot;j&quot;, then the article was accepted, providing all of the newsgroups to which the article was posted were set to status &quot;j&quot; in the <i>active</i> file (or not listed in the <i>active</i> file and <i>wanttrash</i> was set in <i>inn.conf</i>), and then the article was filed into the &quot;junk&quot; newsgroup. In both of these cases, the article has been accepted and the &quot;site ...&quot; field contains the space-separated list of sites to which the article is being sent.</p>
<p>If the fourth field is the letter &quot;c&quot;, then a cancel message was accepted before the original article arrived, and a history entry for the cancelled message was created so that <b>innd</b> will reject that message if it arrives later.</p>
<p>If the fourth field is a minus sign, then the article was rejected. The reasons for rejection generated by <b>innd</b> include:</p>

<pre>    &quot;%s&quot; header too long
    Article exceeds local limit of %s bytes
    Article posted in the future -- &quot;%s&quot;
    Bad &quot;%s&quot; header field
    Can't write history
    Duplicate
    Duplicate &quot;%s&quot; header field
    EOF in headers
    Linecount %s != %s +- %s
    Missing %s header field
    No body
    No colon-space in &quot;%s&quot; header field
    No matching newsgroups in cancel &lt;%s&gt;
    No space
    Space before colon in &quot;%s&quot; header field
    Too old -- &quot;%s&quot;
    Unapproved for &quot;%s&quot;
    Unwanted newsgroup &quot;%s&quot;
    Unwanted distribution &quot;%s&quot;
    Whitespace in &quot;Newsgroups&quot; header field -- &quot;%s&quot;
</pre>
<p>where &quot;%s&quot;, above, is replaced by more specific information. (The Perl and Python filters, if used, may reject articles with other reasons.)</p>
<p>If the fourth field is the letter &quot;?&quot;, the article contains strange strings, such as CR without LF or LF without CR. (These characters should never occur in isolation, only together as CRLF to indicate the end of a line.) This log message is just informational, to give an idea of how widespread such articles are; <b>innd</b> does not reject such articles.</p>
<p>Note that when <i>wanttrash</i> is set to true in <i>inn.conf</i> and an article is received that isn't posted to any valid newsgroups, it will be accepted and logged with two lines, a &quot;j&quot; line and a minus sign line, unless the <i>logtrash</i> parameter is set to false (in which case only the &quot;j&quot; line is written).</p>
<p><b>innd</b> also makes extensive reports through <a href="/docs/linux/man/3-syslog/">syslog</a>(3). The first word of the log message will be the name of the site if the entry is site-specific (such as a &quot;connected&quot; message). The first word will be &quot;SERVER&quot; if the message relates to the server itself, such as when a read error occurs.</p>
<p>If the second word is the four letters &quot;cant&quot;, then an error is being reported. (The absence of an apostrophe is intentional; it makes it easier to grep from the command line and easier to find error messages in FAQs using a search engine. However, &quot;can't&quot; is also used at a few places.) In this case, the next two words generally name the system call or library routine that failed and the object upon which the action was being performed. The rest of the line may contain other information.</p>
<p>In other cases, the second word attempts to summarize what change has been made, while the rest of the line gives more specific information. The word &quot;internal&quot; generally indicates an internal logic error.</p> <h2>SIGNALS</h2>
<p><b>innd</b> will catch SIGTERM and SIGHUP and shut down. If <b>-d</b> is used, SIGINT will also be caught and will result in an orderly shutdown.</p>
<p><b>innd</b> will catch the SIGUSR1 signal and recreate the control channel used by <a href="/docs/linux/man/8-ctlinnd/">ctlinnd</a>(8).</p> <h2>HISTORY</h2>
<p>Written by Rich $alz &lt;rsalz@uunet.uu.net&gt; for InterNetNews.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-active/">active</a>(5), <a href="/docs/linux/man/8-ctlinnd/">ctlinnd</a>(8), <a href="/docs/linux/man/5-history/">history</a>(5), <a href="/docs/linux/man/5-incoming-conf/">incoming.conf</a>(5), <a href="/docs/linux/man/5-inn-conf/">inn.conf</a>(5), <a href="/docs/linux/man/8-innbind/">innbind</a>(8), <a href="/docs/linux/man/8-innfeed/">innfeed</a>(8), <a href="/docs/linux/man/8-innstat/">innstat</a>(8), libinn_dbz(3), libinn_inndcomm(3), <a href="/docs/linux/man/5-newsfeeds/">newsfeeds</a>(5), <a href="/docs/linux/man/8-nnrpd/">nnrpd</a>(8), <a href="/docs/linux/man/1-rnews/">rnews</a>(1), <a href="/docs/linux/man/3-syslog/">syslog</a>(3).</p>
