---

title: "pullnews(1)"
name: "pullnews"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pullnews/"
description: "pullnews – Pull news from multiple news servers and feed it to another"
---

<p>pullnews – Pull news from multiple news servers and feed it to another</p> <h2>SYNOPSIS</h2>
<pre><code>pullnews [-BhnOqRx] [-a hashfeed] [-b fraction] [-c config] [-C width] [-d level] [-f fraction] [-F fakehop] [-g groups] [-G newsgroups] [-H headers] [-k checkpt] [-l logfile] [-L size] [-m header_pats] [-M num] [-N timeout] [-p port] [-P hop_limit] [-Q level] [-r file] [-s to-server[:port][_tlsmode]] [-S max-run] [-t retries] [-T connect-pause] [-w num] [-z article-pause] [-Z group-pause] [from-server ...]</code></pre><h2>REQUIREMENTS</h2>
<p>The &quot;Net::NNTP&quot; module must be installed. This module is available as part of the libnet distribution and comes with recent versions of Perl. For older versions of Perl, you can download it from &lt;http://www.cpan.org/&gt;.</p> <h2>DESCRIPTION</h2>
<p><b>pullnews</b> reads a config file named <i>pullnews.marks</i>, and connects to the upstream servers given there as a reader client. This file is looked for in <i>pathdb</i> when <b>pullnews</b> is run as the user set in <i>runasuser</i> in <i>inn.conf</i> (which is by default the &quot;news&quot; user); otherwise, this file is looked for in the running user's home directory.</p>
<p>By default, <b>pullnews</b> connects to all servers listed in the configuration file, but you can limit <b>pullnews</b> to specific servers by listing them on the command line: a whitespace-separated list of server names can be specified, like <i>from-server</i> for one of them. For each server it connects to, it pulls over articles and feeds them to the destination server via the IHAVE or POST commands. This means that the system <b>pullnews</b> is run on must have feeding access to the destination news server.</p>
<p><b>pullnews</b> is designed for very small sites that do not want to bother setting up traditional peering and is not meant for handling large feeds.</p>
<p>In case you have running peers and don't want to propagate them the articles you are pulling from upstream servers, you should add a fake hop with the <b>-F</b> flag to all the pulled articles, and add that very fake hop in the exclusion sub-field of all the sites configured in your <i>newsfeeds</i> file which should not receive these articles. For example, using &quot;pullnews -F myserverimported&quot;, change &quot;sitename:*:Tm:innfeed!&quot; to &quot;sitename/myserverimported:*:Tm:innfeed!&quot; for every <i>sitename</i> in <i>newsfeeds</i> you don't want to feed the pulled articles to (like your outgoing peers and a possible &quot;inpaths!&quot; entry). Entries like &quot;ME&quot;, &quot;controlchan!&quot;, &quot;innfeed!&quot; or &quot;nocem!&quot; do not need that exclusion.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b> <i>hashfeed</i></dt> 
<dd>This option is a deterministic way to control the flow of articles and to split a feed. The <i>hashfeed</i> parameter must be in the form &quot;value/mod&quot; or &quot;start-end/mod&quot;. The Message-ID of each article is hashed using MD5, which results in a 128-bit hash. The lowest 32 bits are then taken by default as the hashfeed value (which is an integer). If the hashfeed value modulus &quot;mod&quot; plus one equals &quot;value&quot; or is between &quot;start&quot; and &quot;end&quot;, <b>pullnews</b> will feed the article. All these numbers must be integers. <p>For instance:</p>  <pre>    pullnews -a 1/2      Feeds about 50% of all articles.
    pullnews -a 2/2      Feeds the other 50% of all articles.
    </pre> <p>Another example:</p>  <pre>    pullnews -a 1-3/10   Feeds about 30% of all articles.
    pullnews -a 4-5/10   Feeds about 20% of all articles.
    pullnews -a 6-10/10  Feeds about 50% of all articles.
    </pre> <p>You can use an extended syntax of the form &quot;value/mod:offset&quot; or &quot;start-end/mod:offset&quot; (using an underscore &quot;_&quot; instead of a colon &quot;:&quot; is also recognized). As MD5 generates a 128-bit return value, it is possible to specify from which byte-offset the 32-bit integer used by hashfeed starts. The default value for &quot;offset&quot; is &quot;:0&quot; and thirteen overlapping values from &quot;:0&quot; to &quot;:12&quot; can be used. Only up to four totally independent values exist: &quot;:0&quot;, &quot;:4&quot;, &quot;:8&quot; and &quot;:12&quot;.</p> <p>Therefore, it allows generating a second level of deterministic distribution. Indeed, if <b>pullnews</b> feeds &quot;1/2&quot;, it can go on splitting thanks to &quot;1-3/9:4&quot; for instance. Up to four levels of deterministic distribution can be used.</p> <p>The algorithm is compatible with the one used by Diablo 5.1 and up.</p> </dd> 
<dt><b>-b</b> <i>fraction</i></dt> 
<dd>Backtrack on server numbering reset. Specify the proportion (&quot;0.0&quot; to &quot;1.0&quot;) of a group's articles to pull when the server's article number is less than our high for that group. When <i>fraction</i> is &quot;1.0&quot;, pull all the articles on a renumbered server. The default is to do nothing.</dd> 
<dt><b>-B</b></dt> 
<dd>Feed is header-only, that is to say <b>pullnews</b> only feeds the headers of the articles, plus one blank line. It adds the Bytes header field if the article does not already have one, and keeps the body only if the article is a control article.</dd> 
<dt><b>-c</b> <i>config</i></dt> 
<dd>Normally, the config file is stored in <i>pullnews.marks</i> in <i>pathdb</i> when <b>pullnews</b> is run as the news user, or otherwise in the running user's home directory. If <b>-c</b> is given, <i>config</i> will be used as the config file instead. This is useful if you're running <b>pullnews</b> as a system user on an automated basis out of cron or as an individual user, rather than the news user. <p>See &quot;CONFIG FILE&quot; below for the format of this file.</p> </dd> 
<dt><b>-C</b> <i>width</i></dt> 
<dd>Use <i>width</i> characters per line for the progress table. The default value is &quot;50&quot;.</dd> 
<dt><b>-d</b> <i>level</i></dt> 
<dd>Set the debugging level to the integer <i>level</i> (up to &quot;4&quot;); more debugging output will be logged as this increases. The default value is &quot;0&quot;.</dd> 
<dt><b>-f</b> <i>fraction</i></dt> 
<dd>This changes the proportion of articles to get from each group to <i>fraction</i> and should be in the range &quot;0.0&quot; to &quot;1.0&quot; (&quot;1.0&quot; being the default).</dd> 
<dt><b>-F</b> <i>fakehop</i></dt> 
<dd>Prepend <i>fakehop</i> as a host to the Path header field body of articles fed.</dd> 
<dt><b>-g</b> <i>groups</i></dt> 
<dd>Specify a collection of groups to get. <i>groups</i> is a list of newsgroups separated by commas (only commas, no spaces). Each group must be defined in the config file, and only the remote hosts that carry those groups will be contacted. Note that this is a simple list of groups, not a wildmat expression, and wildcards are not supported.</dd> 
<dt><b>-G</b> <i>newsgroups</i></dt> 
<dd>Add the comma-separated list of groups <i>newsgroups</i> to each server in the configuration file (see also <b>-g</b> and <b>-w</b>).</dd> 
<dt><b>-h</b></dt> 
<dd>Print a usage message and exit.</dd> 
<dt><b>-H</b> <i>headers</i></dt> 
<dd>Remove these named header fields (colon-separated list) from fed articles.</dd> 
<dt><b>-k</b> <i>checkpt</i></dt> 
<dd>Checkpoint (save) the config file every <i>checkpt</i> articles (default is &quot;0&quot;, that is to say at the end of the session).</dd> 
<dt><b>-l</b> <i>logfile</i></dt> 
<dd>Log progress/stats to <i>logfile</i> (default is &quot;stdout&quot;).</dd> 
<dt><b>-L</b> <i>size</i></dt> 
<dd>Specify the largest wanted article size in bytes. The default is to download all articles, whatever their size. When this option is used, <b>pullnews</b> will first retrieve overview data (if available) of each newsgroup to process so as to obtain articles sizes, before deciding which articles to actually download.</dd> 
<dt><b>-m</b> <i>header_pats</i></dt> 
<dd>Feed an article based on header field body matching. The argument is a number of whitespace-separated tuples (each tuple being a colon-separated header field name and regular expression). For instance:  <pre>    -m &quot;Hdr1:regexp1 !Hdr2:regexp2 #Hdr3:regexp3 !#Hdr4:regexp4&quot;
    </pre> <p>specifies that the article will be passed only if the &quot;Hdr1&quot; header field body matches &quot;regexp1&quot; and the &quot;Hdr2&quot; header field body does not match &quot;regexp2&quot;. Besides, if the &quot;Hdr3&quot; header field body matches &quot;regexp3&quot;, that header is removed; and if the &quot;Hdr4&quot; header field body does not match &quot;regexp4&quot;, that header is removed.</p> </dd> 
<dt><b>-M</b> <i>num</i></dt> 
<dd>Specify the maximum number of articles (per group) to process. The default is to process all new articles. See also <b>-f</b>.</dd> 
<dt><b>-n</b></dt> 
<dd>Do nothing but read articles -- does not feed articles downstream, writes no <b>rnews</b> file, does not update the config file.</dd> 
<dt><b>-N</b> <i>timeout</i></dt> 
<dd>Specify the timeout length, as <i>timeout</i> seconds, when establishing an NNTP connection.</dd> 
<dt><b>-O</b></dt> 
<dd>Use an optimized mode: <b>pullnews</b> checks whether the article already exists on the downstream server, before downloading it. It may help for huge articles or a slow link to upstream hosts.</dd> 
<dt><b>-p</b> <i>port</i></dt> 
<dd>Connect to the destination news server on a port other than the default of &quot;119&quot;. This option does not change the port used to connect to the source news servers.</dd> 
<dt><b>-P</b> <i>hop_limit</i></dt> 
<dd>Restrict feeding an article based on the number of hops it has already made. Count the hops in the Path header field body (<i>hop_count</i>), feeding the article only when <i>hop_limit</i> is &quot;+num&quot; and <i>hop_count</i> is more than <i>num</i>; or <i>hop_limit</i> is &quot;-num&quot; and <i>hop_count</i> is less than <i>num</i>.</dd> 
<dt><b>-q</b></dt> 
<dd>Print out less status information while running.</dd> 
<dt><b>-Q</b> <i>level</i></dt> 
<dd>Set the quietness level (&quot;-Q 2&quot; is equivalent to &quot;-q&quot;). The higher this value, the less gets logged. The default is &quot;0&quot;.</dd> 
<dt><b>-r</b> <i>file</i></dt> 
<dd>Rather than feeding the downloaded articles to a destination server, instead create a batch file that can later be fed to a server using <b>rnews</b>. See <a href="/docs/linux/man/1-rnews/">rnews</a>(1) for more information about the batch file format.</dd> 
<dt><b>-R</b></dt> 
<dd>Be a reader (use MODE READER and POST commands) to the downstream server. Some posts will then be rejected because of unexpected injection header fields, obsolete or incorrectly formatted header fields, or with a date too far in the past. You may then want to set <i>artcutoff</i> to &quot;0&quot; in <i>inn.conf</i>, and use the <b>-H</b> flag to strip unwanted header fields. Even with that, a few articles may still be rejected. <p>The default is to behave like a feeder and use the IHAVE command. (You'll have to allow in <i>incoming.conf</i> the connections from <b>pullnews</b> so that it is recognized as a feeder.)</p> </dd> 
<dt><b>-s</b> <i>to-server</i>[:<i>port</i>][_<i>tlsmode</i>]</dt> 
<dd>Normally, <b>pullnews</b> will feed the articles it retrieves to the news server running on localhost. To connect to a different host, specify a server with the <b>-s</b> flag. You can also specify the port with this same flag or use <b>-p</b>. Default port is &quot;119&quot;. <p>The connection is by default unencrypted. To negotiate a TLS encryption layer, you can set <i>tlsmode</i> to &quot;TLS&quot; for implicit TLS (negotiated immediately upon connection on a dedicated port) or &quot;STARTTLS&quot; for explicit TLS (the appropriate command will be sent before authenticating or feeding messages). Examples of use are:</p>  <pre>    pullnews -s news.server.com
    pullnews -s news.server.com_STARTTLS
    pullnews -s news.server.com:433_TLS
    </pre> <p>Note that not all NNTP servers implement TLS for feeding articles.</p> </dd> 
<dt><b>-S</b> <i>max-run</i></dt> 
<dd>Specify the maximum time <i>max-run</i> in seconds for <b>pullnews</b> to run.</dd> 
<dt><b>-t</b> <i>retries</i></dt> 
<dd>The maximum number (<i>retries</i>) of attempts to connect to a server or reconnect to a server if the socket is unexpectedly closed (see also <b>-T</b>). The default is &quot;0&quot;.</dd> 
<dt><b>-T</b> <i>connect-pause</i></dt> 
<dd>Pause <i>connect-pause</i> seconds between connection retries (see also <b>-t</b>). The default is &quot;1&quot;.</dd> 
<dt><b>-w</b> <i>num</i></dt> 
<dd>Set each group's high water mark (last received article number) to <i>num</i>. If <i>num</i> is negative, calculate <i>Current</i>+<i>num</i> instead (i.e. get the last <i>num</i> articles). Therefore, a <i>num</i> of &quot;0&quot; will re-get all articles on the server; whereas a <i>num</i> of &quot;-0&quot; will get no old articles, setting the water mark to <i>Current</i> (the most recent article on the server).</dd> 
<dt><b>-x</b></dt> 
<dd>If the <b>-x</b> flag is used, an Xref header field is added to any article that lacks one. It can be useful for instance if articles are fed to a news server which has <i>xrefslave</i> set in <i>inn.conf</i>.</dd> 
<dt><b>-z</b> <i>article-pause</i></dt> 
<dd>Sleep <i>article-pause</i> seconds between articles. The default is &quot;0&quot;.</dd> 
<dt><b>-Z</b> <i>group-pause</i></dt> 
<dd>Sleep <i>group-pause</i> seconds between groups. The default is &quot;0&quot;.</dd>
</dl> <h2>CONFIG FILE</h2>
<p>The config file for <b>pullnews</b> is divided into blocks, one block for each remote server to connect to. A block begins with the host line (which must have no leading whitespace) and contains just the hostname of the remote server with optional port and TLS mode (with the same semantics as the <b>-s</b> flag), optionally followed by authentication details (username and password for that server). Note that authentication details can also be provided for the downstream server (a host line for &quot;localhost&quot; or the hostname specified with the <b>-s</b> flag could be added for it in the configuration file, with no newsgroup to fetch).</p>
<p>Following the host line should be one or more newsgroup lines which start with whitespace followed by the name of a newsgroup to retrieve. Only one newsgroup should be listed on each line.</p>
<p><b>pullnews</b> will update the config file to include the time the group was last checked and the highest numbered article successfully retrieved and transferred to the destination server. It uses this data to avoid doing duplicate work the next time it runs.</p>
<p>The full syntax is:</p>

<pre>    &lt;host&gt;[:&lt;port&gt;][_&lt;tlsmode&gt;] [&lt;username&gt; &lt;password&gt;]
        &lt;group&gt; [&lt;time&gt; &lt;high&gt;]
        &lt;group&gt; [&lt;time&gt; &lt;high&gt;]
</pre>
<p>where the &lt;host&gt; line must not have leading whitespace and the &lt;group&gt; lines must.</p>
<p>A typical configuration file would be:</p>

<pre>    # Format: group date high
    data.pa.vix.com
        rec.bicycles.racing 908086612 783
        rec.humor.funny 908086613 18
        comp.programming.threads
    nnrp.vix.com pull sekret
        comp.std.lisp
    news.server.com:563_TLS joe password
        news.software.nntp
</pre>
<p>Note that an earlier run of <b>pullnews</b> has filled in details about the last article downloads from the two rec.* groups. The two comp.* groups and the news.* group were just added by the user and have not yet been checked.</p>
<p>The nnrp.vix.com server requires authentication, and <b>pullnews</b> will use the username &quot;pull&quot; and the password &quot;sekret&quot; (without any encryption layer).</p>
<p>The connection to news.server.com will be encrypted with implicit TLS on port 563. Joe's password won't be sent in plaintext.</p> <h2>FILES</h2>
<dl> 
<dt><i>pathbin</i>/pullnews</dt> 
<dd>The Perl script itself used to pull news from upstream servers and feed it to another news server.</dd> 
<dt><i>pathdb</i>/pullnews.marks or ~/pullnews.marks</dt> 
<dd>The default config file. It is stored in <i>pullnews.marks</i> in <i>pathdb</i> when <b>pullnews</b> is run as the news user, or otherwise in the running user's home directory.</dd>
</dl> <h2>HISTORY</h2>
<p><b>pullnews</b> was written by James Brister for INN. The documentation was rewritten in POD by Russ Allbery &lt;eagle@eyrie.org&gt;.</p>
<p>Geraint A. Edwards greatly improved <b>pullnews</b>, adding no more than 16 new recognized flags, fixing some bugs and integrating the <b>backupfeed</b> contrib script by Kai Henningsen, adding again 6 other flags.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-incoming-conf/">incoming.conf</a>(5), <a href="/docs/linux/man/1-rnews/">rnews</a>(1).</p>
