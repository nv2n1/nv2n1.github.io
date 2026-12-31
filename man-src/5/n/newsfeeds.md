---
title: "newsfeeds(5)"
name: "newsfeeds"
section: "5"
letter: "n"
url: "/docs/linux/man/5-newsfeeds/"
description: "newsfeeds – Determine where Usenet articles are sent"
---

<p>newsfeeds – Determine where Usenet articles are sent</p> <h2>IN A NUTSHELL</h2>
<p>The <i>newsfeeds</i> file configures what <b>innd</b> does with incoming accepted articles.</p>
<p>A minimalist <i>newsfeeds</i> file which parameters an outgoing NNTP feed to &quot;news.server.com&quot;, using path identity &quot;server&quot; (as it appears in Path header fields), of all the articles you receive is:</p>

<pre>    # Mandatory line, with no exclusion patterns defined.
    ME:::
    # A real-time feed through innfeed of all your articles.
    news.server.com/server\
        :*\
        :Tm:innfeed!
    # The channel feed entry for innfeed.
    # Change &quot;/usr/lib/news/bin&quot; to the directory path
    # of the innfeed program.
    innfeed!:!*:Tc,Wnm*:/usr/lib/news/bin/innfeed
</pre>
<p>In order to find an external feed, you can ask in the news.admin.peering newsgroup. Several news administrators will certainly respond and gracefully provide you with a news feed.</p>
<p>Other entries may be added in <i>newsfeeds</i> depending on your needs. See the examples below and also in the <a href="/docs/linux/man/8-archive/">archive</a>(8), <a href="/docs/linux/man/8-controlchan/">controlchan</a>(8), <a href="/docs/linux/man/8-news2mail/">news2mail</a>(8), <a href="/docs/linux/man/8-ninpaths/">ninpaths</a>(8) and <a href="/docs/linux/man/8-perl-nocem/">perl-nocem</a>(8) man pages for the most widely used.</p>
<p>If you exclude local hierarchies or newsgroups from the feed, make sure to add &quot;!control,!control.*&quot; so that cancel articles or any kind of control articles related to excluded hierarchies or newsgroups are not propagated to the remote peer. Its <i>newsfeeds</i> entry then looks like:</p>

<pre>    news.server.com/server\
        :*,!local.*,@*bina*,!control,!control.*\
        :Tm:innfeed!
</pre>
<p>After any changes, run &quot;inncheck&quot; to perform basic syntax checks, and reload this configuration file with the following command:</p>

<pre>    ctlinnd reload newsfeeds 'new peer'
</pre> <h2>DESCRIPTION</h2>
<p>The file <i>pathetc</i>/newsfeeds specifies how incoming articles should be distributed to other programs and files on the server. It is parsed by the InterNetNews server <a href="/docs/linux/man/8-innd/">innd</a>(8) when it starts up, or when directed to by <a href="/docs/linux/man/8-ctlinnd/">ctlinnd</a>(8). <b>innd</b> doesn't send articles to remote sites itself, so <i>newsfeeds</i> doesn't directly determine which remote news servers articles are sent to. Instead, it specifies what batch files should be created or which programs should be run (and what information should be sent to them), and then this information is used by programs like <a href="/docs/linux/man/8-innxmit/">innxmit</a>(8) and <a href="/docs/linux/man/8-innfeed/">innfeed</a>(8) to feed articles to remote sites.</p>
<p>Used in conjunction with delayer(8) in the configuration of the related funnel feed, <b>innfeed</b> can even send a delayed feed to remote peers or to another local instance of <b>innd</b>, notably to permit the rejection of spam before it actually arrives.</p>
<p>The <i>newsfeeds</i> file isn't used solely to set up feeding accepted articles to remote sites but also to pass them (or bits of information about them) to any local programs or files that want that data. For example, <a href="/docs/linux/man/8-controlchan/">controlchan</a>(8), a daemon that processes incoming control messages, runs out of <i>newsfeeds</i>, as could a news to mail gateway.</p>
<p>The file is interpreted as a set of lines, parsed according to the following rules: if a line ends with a backslash, the backslash, the newline, and any whitespace at the start of the next line is deleted. This is repeated until the entire &quot;logical&quot; line is collected. If the logical line is blank or starts with a number sign (&quot;#&quot;), it is ignored.</p>
<p>All other lines are interpreted as feed entries. An entry should consist of four colon-separated fields; two of the fields may have optional sub-fields, marked off by a slash. Fields or sub-fields that take multiple parameters should be separated by a comma. Extra whitespace can cause problems and should be avoided. Except for the site names, case is significant. The format of an entry is:</p>

<pre>    sitename[/exclude,exclude,...]\
        :pattern,pattern...[/distribution,distribution...]\
        :flag,flag...\
        :parameter
</pre>
<p>Each field is described below.</p>
<p>The <i>sitename</i> is the name of the site to which a news article can be sent. It is used for writing log entries and for determining if an article should be forwarded to a site. (A &quot;site&quot; is the generic term for some destination of newsfeed data; it often corresponds to a remote news peer, but doesn't have to. For example, a local archiving program run from <i>newsfeeds</i> is also a &quot;site&quot;.) If <i>sitename</i> already appears in the article's Path header field body, then the article will not be sent to the site. The name is usually whatever the remote site uses to identify itself in the Path header field body, but can be almost any word.</p>
<p>Be careful, though, to avoid having the <i>sitename</i> accidentally match a path identity in the Path header field unintentionally. For this reason, special local entries (such as archivers or gateways) should probably end with an exclamation point to make sure that they do not have the same name as any real site. For example, &quot;gateway&quot; is an obvious name for the local entry that forwards articles out to a mailing list. If a site with the name &quot;gateway&quot; posts an article, when the local site receives the article it will see the name in the Path header field and not send the article to its own &quot;gateway&quot; entry. Since &quot;gateway!&quot; can't appear as an individual path identity in the Path header field (as &quot;!&quot; is the delimiter), that would be a better thing to use for <i>sitename</i>.</p>
<p>(Another way to avoid this problem is with the &quot;Ap&quot; flag; see the description below.)</p>
<p>If an entry has an exclusion sub-field, the article will not be sent to that site if any of <i>exclude</i> appear in the Path header field body. (It's sometimes convenient to have the <i>sitename</i> be an abbreviated form of the name of the remote site, since all the <i>sitename</i>s to which an article is sent are written to the log and using shorter <i>sitename</i>s can therefore improve performance for large servers. In this case, the path identities of those sites should be given as <i>exclude</i> entries and the &quot;Ap&quot; flag used so that the abbreviated <i>sitename</i> doesn't accidentally match some other path identities in Path header fields.)</p>
<p>The same <i>sitename</i> can be used more than once and the appropriate action will be taken for each entry that should receive the article, but this is recommended only for program feeds to avoid confusion. Case is not significant in site names.</p>
<p>The comma-separated <i>pattern</i> specifies which groups to send to the site; it is interpreted to build a &quot;subscription list&quot; for the site. The default subscription is to get all groups carried by the server. It is a <i>uwildmat</i> pattern supporting poison (&quot;@&quot;) wildcards; see the libinn_uwildmat man page for full details on the pattern matching language. <i>pattern</i> will be matched against every newsgroup carried by the server and all newsgroups that match will be added to the subscription list for the site.</p>
<p>Normally, a given article (or information about it) is sent to a site if any of the newsgroups to which the article was posted are in that site's subscription list. If a newsgroup matches an &quot;@&quot; pattern in <i>pattern</i>, then not only is it not added to the subscription list, but any articles crossposted to that newsgroup also will not be sent to that site even if other newsgroups to which it was crossposted are in that site's subscription list. This is called a poison pattern (because matching groups are &quot;poisoned&quot;).</p>
<p>For example, to receive all comp.* groups, but only comp.sources.unix within the sources newsgroups, the following <i>pattern</i> can be used:</p>

<pre>    comp.*,!comp.sources.*,comp.sources.unix
</pre>
<p>Note that the trailing &quot;.*&quot; is required; the pattern has to match the whole newsgroup name. &quot;comp.sources.*&quot; could be written &quot;comp.sources*&quot; and would exclude the newsgroup comp.sources (if it exists) as well as the groups in the comp.sources.* hierarchy, but note that this would also exclude a newsgroup named comp.sources-only (whereas the above pattern would add that group to the site subscription list since it matches &quot;comp.*&quot; and none of the other patterns).</p>
<p>For another example, to feed alt.* and misc.* to a given site but not any articles posted to alt.binaries.warez (even if they're also crossposted to other alt.* or misc.* groups), the following pattern can be used:</p>

<pre>    alt.*,@alt.binaries.warez,misc.*
</pre>
<p>Note, however, that if you reversed the &quot;alt.*&quot; and &quot;@alt.binaries.warez&quot; entries, this pattern would be equivalent to &quot;alt.*,misc.*&quot;, since the last matching pattern determines whether a given newsgroup matches and the poison logic only applies if the poison entry is the last matching entry.</p>
<p>Control messages follow slightly different propagation rules than normal articles; see <a href="/docs/linux/man/8-innd/">innd</a>(8) for the details. Note that most subscriptions should have &quot;!junk,!control,!control.*&quot; in their pattern list due to those propagation rules (and since &quot;junk&quot; is a special internal newsgroup; see <i>wanttrash</i> in <a href="/docs/linux/man/5-inn-conf/">inn.conf</a>(5) for more details on what it's used for) and that the best way to keep control messages local to a site is with a distribution.</p>
<p>A subscription can be further modified by specifying distributions that the site should or should not receive. The default is to send all articles to all sites that subscribe to any of the groups where it has been posted, but if an article has a Distribution header field and any <i>distribution</i>s are specified, then they are checked according to the following rules:</p>
<dl> 
<dt>1.</dt> 
<dd>If the Distribution header field matches any of the values in the sub-field, the article is sent.</dd> 
<dt>2.</dt> 
<dd>If a <i>distribution</i> starts with an exclamation point, and it matches the Distribution header field, the article is not sent.</dd> 
<dt>3.</dt> 
<dd>If the Distribution header field does not match any <i>distribution</i> in the site's entry and no negations were used, the article is not sent.</dd> 
<dt>4.</dt> 
<dd>If the Distribution header field does not match any <i>distribution</i> in the site's entry and any <i>distribution</i> started with an exclamation point, the article is sent.</dd>
</dl>
<p>If an article has more than one distribution specified, then each one is handled according according to the above rules. If any of the specified distributions indicate that the article should be sent, it is; if none do, it is not sent. In other words, the rules are used as a logical or.</p>
<p>It is almost definitely a mistake to have a single feed that specifies distributions that start with an exclamation point along with some that don't.</p>
<p>Distributions are text words, not patterns; entries like &quot;*&quot; or &quot;all&quot; have no special meaning.</p>
<p>The <i>flag</i> field is described in &quot;FLAG VALUES&quot;. The interpretation of the <i>parameter</i> field depends on the type of feed and is explained in more detail in &quot;FEED TYPES&quot;. It can be omitted for some types of feeds.</p>
<p>The site named &quot;ME&quot; is special. There must be exactly one such entry, and it should be the first entry in the file. If the &quot;ME&quot; entry has an exclusion sub-field, incoming articles are rejected completely if any of the names specified in that exclusion sub-field appear in their Path header field bodies. If the &quot;ME&quot; entry has a subscription list, that list is prepended to the subscription list of all other entries. For example, &quot;*,!control,!control.*,!junk,!foo.*&quot; could be used to set the default subscription list for all other feeds so that local postings are not propagated unless &quot;foo.*&quot; explicitly appears in the site's subscription list. This feature tends to be somewhat confusing since the default subscription is prepended and can be overridden by other patterns.</p>
<p>If the &quot;ME&quot; entry has a distribution sub-field, only articles that match that distribution list are accepted and all other articles with a distribution are rejected. A common use for this is to put something like &quot;/!local&quot; in the &quot;ME&quot; entry to reject local postings from other misconfigured sites. The distribution sub-field of &quot;ME&quot; has no effect on the acceptance or rejection of articles that do not have a Distribution header field.</p>
<p>An empty &quot;ME&quot; entry is possible, in which case no exclusion patterns will be defined.</p>
<p>Finally, it is also possible to set variables in <i>newsfeeds</i> and use them later in the file. A line starting with &quot;$&quot; sets a variable. For example:</p>

<pre>    $LOCALGROUPS=local.*,example.*
    $CONTROLGROUPS=control,control.*
</pre>
<p>This sets the variable &quot;LOCALGROUPS&quot; to &quot;local.*,example.*&quot; and the variable &quot;CONTROLGROUPS&quot; to &quot;control,control.*&quot;. They can later be used elsewhere in the file, such as in a site entry like:</p>

<pre>    news.example.com:$LOCALGROUPS:Tf,Wnm:
</pre>
<p>which is then completely equivalent to:</p>

<pre>    news.example.com:local.*,example.*:Tf,Wnm:
</pre>
<p>Variables aren't solely simple substitution. If either &quot;!&quot; or &quot;@&quot; immediately precedes the variable and the value of the variable contains commas, that character will be duplicated before each comma. This somewhat odd-sounding behavior is designed to make it easier to use variables to construct feed patterns. The utility becomes more obvious when you observe that the line:</p>

<pre>    news.example.net:*,@$LOCALGROUPS,!$CONTROLGROUPS:Tf,Wnm:
</pre>
<p>is therefore equivalent to:</p>

<pre>    news.example.net:*,@local.*,@example.*,!control,!control.*:Tf,Wnm:
</pre>
<p>which (as explained below) excludes all of the groups in $LOCALGROUPS and unwanted control articles from the feed to that site.</p> <h2>FLAG VALUES</h2>
<p>The <i>flags</i> parameter specifies miscellaneous parameters, including the type of feed, what information should be sent to it, and various limitations on what articles should be sent to a site. They may be specified in any order and should be separated by commas. Flags that take values should have the value immediately after the flag letter with no whitespace. The valid flags are:</p>
<dl> 
<dt><b>&lt;</b> <i>size</i></dt> 
<dd>An article will only be sent to this site if it is less than <i>size</i> bytes long. The default is no limit.</dd> 
<dt><b>&gt;</b> <i>size</i></dt> 
<dd>An article will only be sent to this site if it is greater than <i>size</i> bytes long. The default is no limit.</dd> 
<dt><b>A</b> <i>checks</i></dt> 
<dd>An article will only be sent to this site if it meets the requirements specified in <i>checks</i>, which should be chosen from the following set. <i>checks</i> can be multiple letters if appropriate. Note that this flag is not effective on funnel targets; it has to be used on every funnel entry (for instance, <b>Af</b> is not effective on the <i>innfeed!</i> funnel target and therefore has to be specified on every funnelled news site).</dd>
</dl> <dl> 
<dt>c</dt> 
<dd>Exclude all kinds of control messages.</dd> 
<dt>C</dt> 
<dd>Only send control messages, not regular articles.</dd> 
<dt>d</dt> 
<dd>Only send articles with a Distribution header field. Combined with a particular distribution value in the <i>distribution</i> part of the site entry, this can be used to limit articles sent to a site to just those with a particular distribution.</dd> 
<dt>e</dt> 
<dd>Only send articles where every newsgroup listed in the Newsgroups header field body exists in the <i>active</i> file.</dd> 
<dt>f</dt> 
<dd>Don't send articles rejected by filters. This is only useful when <i>dontrejectfiltered</i> is set to true in <i>inn.conf</i>. With that variable set, this lets one accept all articles but not propagate filtered ones to some sites.</dd> 
<dt>j</dt> 
<dd>Propagate articles according to their Newsgroups header field. This is only useful when <i>wanttrash</i> is set to true in <i>inn.conf</i>. With that variable set, articles accepted and filed in &quot;junk&quot; (due to <i>wanttrash</i>) are fed to peers based on their subscription pattern applied to the Newsgroups header field as though they were accepted and all those groups were locally carried. Otherwise, they are propagated to sites that receive the &quot;junk&quot; newsgroup. <p>This variable is useful if you want to run INN with a minimal <i>active</i> file and propagate all posts.</p> </dd> 
<dt>o</dt> 
<dd>Only send articles for which overview data was stored.</dd> 
<dt>O</dt> 
<dd>Send articles to this site that don't have an Injection-Info or X-Trace header field, even if the &quot;O&quot; flag is also given.</dd> 
<dt>p</dt> 
<dd>Only check the exclusions against the Path header field of articles; don't check the site name. This is useful if your site names aren't the same as the path identities in Path header fields added by those remote sites, or for program feeds where the site name is arbitrary and unrelated to the Path header field body.</dd>
</dl> <p>If both &quot;c&quot; and &quot;C&quot; are given, the last specified one takes precedence.</p> <dl> 
<dt><b>B</b> <i>high</i>/<i>low</i></dt> 
<dd>If a site is being fed by a file, channel, or exploder (see below), the server will normally start trying to write the information as soon as possible. Providing a buffer may give better system performance and help smooth out overall load if a large batch of news comes in. The value of this flag should be two numbers separated by a slash. <i>high</i> specifies the point at which the server can start draining the feed's I/O buffer, and <i>low</i> specifies when to stop writing and begin buffering again; the units are bytes. The default is to do no buffering, sending output as soon as it is possible to do so.</dd> 
<dt><b>C</b> <i>count</i></dt> 
<dd>If this flag is specified, an article will only be sent to this site if the number of groups it is posted to, plus the square of the number of groups followups would appear in, is no more than <i>count</i>. &quot;30&quot; is a good value for this flag, allowing for instance:</dd>
</dl> <ul> <li>crossposts to only 5 groups when followups aren't set;</li> <li>crossposts to up to 26 groups when followups are set to two groups;</li> <li>crossposts to up to 29 groups when followups are set to a single group;</li> <li>crossposts to up to 30 groups when followups are set to poster.</li>
</ul> <p>Note that if an article does not contain a Followup-To header field, the number of groups followups would appear in is the number of groups it is posted to.</p> <dl> 
<dt><b>F</b> <i>name</i></dt> 
<dd>Specifies the name of the file that should be used if it's necessary to begin spooling for the site (see below). If <i>name</i> is not an absolute path, it is taken to be relative to <i>pathoutgoing</i> in <i>inn.conf</i>. If <i>name</i> is a directory, the file <i>togo</i> in that directory will be used as the file name.</dd> 
<dt><b>G</b> <i>count</i></dt> 
<dd>If this flag is specified, an article will only be sent to this site if it is posted to no more than <i>count</i> newsgroups. This has the problem of filtering out many FAQs, as well as newsgroup creation postings and similar administrative announcements. Either the <b>C</b> flag or the <b>U</b> flag is a better solution.</dd> 
<dt><b>H</b> <i>count</i></dt> 
<dd>If this flag is specified, an article will only be sent to this site if it has <i>count</i> or fewer sites in its Path header field body. This flag should only be used as a rough guide because of the loose interpretation of the Path header field; some sites put the poster's name in the header field body, and some sites that might logically be considered to be one hop become two because they put the posting workstation's name in the header field body. The default value for <i>count</i> if not specified is one. (Also see the <b>O</b> flag, which is sometimes more appropriate for some uses of this flag.)</dd> 
<dt><b>I</b> <i>size</i></dt> 
<dd>The flag specifies the size of the internal buffer for a file feed. If there are more file feeds than allowed by the system, they will be buffered internally in least-recently-used order. If the internal buffer grows bigger than <i>size</i> bytes, however, the data will be written out to the appropriate file. The default value is &quot;16&quot; KB.</dd> 
<dt><b>N</b> <i>status</i></dt> 
<dd>Restricts the articles sent to this site to those in newsgroups with the moderation status given by <i>status</i>. If <i>status</i> is &quot;m&quot;, only articles in moderated groups are sent; if <i>status</i> is &quot;u&quot;, only articles in unmoderated groups are sent.</dd> 
<dt><b>O</b> <i>originator</i></dt> 
<dd>If this flag is specified, an article will only be sent to this site if it contains an Injection-Info header field (or an X-Trace header field if no Injection-Info header field is found) and the first field of this header field matches <i>originator</i>. <i>originator</i> is a <i>uwildmat</i> expression without commas or a list of such expressions, separated by &quot;/&quot;. The article is never sent if the first character of the pattern begins with &quot;@&quot; and the rest of the pattern matches. One use of this flag is to restrict the feed to locally generated posts by using an <i>originator</i> pattern that matches the Injection-Info header field added by the local server.</dd> 
<dt><b>P</b> <i>priority</i></dt> 
<dd>The nice priority that this channel or program feed should receive. This should be a positive number between 0 and 20 and is the priority that the new process will run with. This flag can be used to raise the priority to normal if you're using the <i>nicekids</i> parameter in <i>inn.conf</i>.</dd> 
<dt><b>Q</b> <i>hashfeed</i></dt> 
<dd>Specifies the <i>hashfeed</i> match expression for this site. It must be in the form &quot;value/mod&quot; or &quot;start-end/mod&quot;. The Message-ID of the article is hashed using MD5, which results in a 128-bit hash. The lowest 32 bits are then taken by default as the hashfeed value (which is an integer). If the hashfeed value modulus &quot;mod&quot; plus one equals &quot;value&quot; or is between &quot;start&quot; and &quot;end&quot;, the article will be fed to this site. All these numbers must be integers. <p>It is a deterministic way to control the flow of articles and to split a feed. For instance:</p>  <pre>    Q1/2      Feeds about 50% of all articles to this site.
    Q2/2      Feeds the other 50% of all articles.
    </pre> <p>Another example with three sites:</p>  <pre>    Q1-3/10   Feeds about 30% of all articles.
    Q4-5/10   Feeds about 20% of all articles.
    Q6-10/10  Feeds about 50% of all articles.
    </pre> <p>If this flag is specified multiple times, the contents will be logically &quot;OR&quot;ed together (just one match is needed).</p> <p>You can use an extended syntax of the form &quot;value/mod_offset&quot; or &quot;start-end/mod_offset&quot;. As MD5 generates a 128-bit return value, it is possible to specify from which byte-offset the 32-bit integer used by hashfeed starts. The default value for &quot;offset&quot; is &quot;_0&quot; and thirteen overlapping values from &quot;_0&quot; to &quot;_12&quot; can be used. Only up to four totally independent values exist: &quot;_0&quot;, &quot;_4&quot;, &quot;_8&quot; and &quot;_12&quot;.</p> <p>Therefore, it allows generating a second level of deterministic distribution. Indeed, if a news server is fed &quot;Q1/2&quot;, it can go on splitting thanks to &quot;Q1-3/9_4&quot; for instance. Up to four levels of deterministic distribution can be used.</p> <p>The algorithm is compatible with the one used by Diablo 5.1 and up. If you want to use the legacy quickhashing method used by Diablo before 5.1, you can put an &quot;@&quot; sign just after the <b>Q</b> flag (for instance &quot;Q@1-3/10&quot;, but the distribution of the messages is not perfect with this legacy method whose use is discouraged and for which offsets cannot be used).</p> </dd> 
<dt><b>S</b> <i>size</i></dt> 
<dd>If the amount of data queued for the site gets to be larger than <i>size</i> bytes, the server will switch to spooling, appending to a file specified by the <b>F</b> flag, or <i>pathoutgoing</i>/<i>sitename</i> if <b>F</b> is not specified. Spooling usually happens only for channel or exploder feeds, when the spawned program isn't keeping up with its input.</dd> 
<dt><b>T</b> <i>type</i></dt> 
<dd>This flag specifies the type of feed for this site. <i>type</i> should be a letter chosen from the following set:  <pre>    c        Channel
    f        File
    l        Log entry only
    m        Funnel (multiple entries feed into one)
    p        Program
    x        Exploder
    </pre> <p>Each feed is described below in &quot;FEED TYPES&quot;. The default is <b>Tf</b>, for a file feed.</p> </dd> 
<dt><b>U</b> <i>count</i></dt> 
<dd>If this flag is specified, an article will only be sent to this site if followups to this article would be posted to no more than <i>count</i> newsgroups. (Also see <b>C</b> for a more complex way of handling this.)</dd> 
<dt><b>W</b> <i>items</i></dt> 
<dd>For a file, channel, or exploder feed, this flag controls what information will be sent to this site. For a program feed, only the asterisk (&quot;*&quot;) has any effect. <i>items</i> should be chosen from the following set:</dd>
</dl> <dl> 
<dt>b</dt> 
<dd>Size of the article (in wire format, meaning with CRLF at the end of each line, periods doubled at the beginning of lines, and ending in a line with a single period) in bytes.</dd> 
<dt>e</dt> 
<dd>The time the article will expire as seconds since epoch if it has an Expires header field, &quot;0&quot; otherwise.</dd> 
<dt>f</dt> 
<dd>The storage API token of the article (the same as &quot;n&quot;). The article can be retrieved given the storage API token by using <a href="/docs/linux/man/8-sm/">sm</a>(8).</dd> 
<dt>g</dt> 
<dd>The newsgroup the article is in; if cross-posted, then the first of the groups to which the article was posted that this site gets. (The difference from &quot;G&quot; is that this sends the newsgroup to which the article was posted even if it is a control message.)</dd> 
<dt>h</dt> 
<dd>The history hash key of the article (derived from the message ID).</dd> 
<dt>m</dt> 
<dd>The message ID of the article.</dd> 
<dt>n</dt> 
<dd>The storage API token of the article. The article can be retrieved given the storage API token by using <a href="/docs/linux/man/8-sm/">sm</a>(8).</dd> 
<dt>p</dt> 
<dd>The time the article was posted a seconds since epoch.</dd> 
<dt>s</dt> 
<dd>The site that fed the article to the server. This is taken from either the Path header field body or the IP address of the sending site depending on the value of <i>logipaddr</i> in <i>inn.conf</i>. If <i>logipaddr</i> is true and the IP address is &quot;0.0.0.0&quot; (meaning that the article was fed from localhost by a program like <a href="/docs/linux/man/1-rnews/">rnews</a>(1)), the Path header field body will be sent instead.</dd> 
<dt>t</dt> 
<dd>The time the article was received as seconds since epoch.</dd>
</dl>
<dl> 
<dt>*</dt> 
<dd>The names of the appropriate funnel entries, or all sites that get the article (see below for more details).</dd>
</dl>
<dl> 
<dt>D</dt> 
<dd>The body of the Distribution header field of the article, or &quot;?&quot; if there is no such header field in the article.</dd> 
<dt>G</dt> 
<dd>Where the article is stored. If the newsgroup is crossposted, this is generally the first of the groups to which it was posted that this site receives; however, control messages are filed in control or control.* (which is the difference between this item and &quot;g&quot;).</dd> 
<dt>H</dt> 
<dd>All of the headers, followed by a blank line. The Xref header field will already be present, and a Bytes header field containing the article's size in bytes as in the &quot;b&quot; item will be added to the headers. If used, this should be the only item in the list.</dd> 
<dt>N</dt> 
<dd>The body of the Newsgroups header field.</dd> 
<dt>P</dt> 
<dd>The body of the Path header field.</dd> 
<dt>O</dt> 
<dd>Overview data for the article.</dd> 
<dt>R</dt> 
<dd>Information needed for replication (the Xref header field without the site name).</dd>
</dl> <p>More than one letter can be given. If multiple items are specified, they will be written in the order specified separated by spaces. (&quot;H&quot; should be the only item if given, but if it's not a newline will be sent before the beginning of the headers.) The default is <b>Wn</b>.</p>
<p>The &quot;H&quot; and &quot;O&quot; items are intended for use by programs that create news overview databases or require similar information. <b>WnteO</b> is the flag to generate input needed by the <a href="/docs/linux/man/8-overchan/">overchan</a>(8) program.</p>
<p>The asterisk (&quot;*&quot;) has special meaning. Normally it expands to a space-separated list of all sites that received the current article. If, however, this site is a target of a funnel feed (in other words, if it is named by other sites which have the <b>Tm</b> flag), then the asterisk expands to the names of the funnel feeds that received the article. Similarly, if the site is a program feed, an asterisk in the <i>parameter</i> field will be expanded into the list of funnel feeds that received the article. A program feed cannot get the site list unless it is the target of other <b>Tm</b> feeds.</p> <h2>FEED TYPES</h2>
<p><b>innd</b> provides four basic types of feeds: log, file, program, and channel. An exploder is a special type of channel. In addition, several entries can feed into the same feed; these are funnel feeds, which refer to an entry that is one of the other types. Funnel feeds are partially described above with the description of the <b>W*</b> flag. A funnel feed gets every article that would be sent to any of the feeds that funnel into it and normally include the <b>W*</b> flag in their flags so that the program processing that feed knows which sites received which articles. The most common funnel feed is <a href="/docs/linux/man/8-innfeed/">innfeed</a>(8).</p>
<p>Note that the term &quot;feed&quot; is technically a misnomer, since the server doesn't transfer articles itself and only writes data to a file, program, or log telling another program to transfer the articles.</p>
<p>The simplest feed is a log feed (<b>Tl</b>). Other than a mention in the news log file, <i>pathlog</i>/news, no data is written out. This is equivalent to a <b>Tf</b> entry writing to <i>/dev/null</i>, except that no file is ever opened. Flushing a log feed does nothing.</p>
<p>A file feed (<b>Tf</b>) is the next simplest type of feed. When the site should receive an article, the specified data is written out to the file named by the <i>parameter</i> field. If <i>parameter</i> is not an absolute path, it is taken to be relative to <i>pathoutgoing</i> in <i>inn.conf</i>. If <i>parameter</i> is not given, it defaults to <i>pathoutgoing</i>/<i>sitename</i>. The file name should be unique (two file feeds should not ever point to the same file).</p>
<p>File feeds are designed for use by external programs that periodically process the written data. To cooperate with <b>innd</b> properly, such external programs should first rename the batch file and then send a flush command for that site to <b>innd</b> using <a href="/docs/linux/man/8-ctlinnd/">ctlinnd</a>(8). <b>innd</b> will then write out any buffered data, close the file, and reopen it (under the original name), and the program can process the data in the renamed file at its leisure. File feeds are most frequently used in combination with <a href="/docs/linux/man/8-nntpsend/">nntpsend</a>(8).</p>
<p>A program feed (<b>Tp</b>) spawns a given program for every article that the site receives. The <i>parameter</i> field must be the command line to execute, and should contain one instance of &quot;%s&quot;, which will be replaced by the storage API token of the article (the actual article can be retrieved by the program using <a href="/docs/linux/man/8-sm/">sm</a>(8)). The program will not receive anything on standard input (unlike earlier versions of INN, where the article is sent to the program on stdin), and standard output and error from the program will be set to the error log (<i>pathlog</i>/errlog). <b>innd</b> will try to avoid spawning a shell if the command has no shell meta-characters; this feature can be defeated if necessary for some reason by appending a semi-colon to the end of the command. The full path name of the program to be run must be specified unless the command will be run by the shell (and it is strongly recommended that the full path name always be specified regardless).</p>
<p>If a program feed is the target of a funnel, and if <b>W*</b> appears in the flags of the site, a single asterisk may be present in the <i>parameter</i> and will be replaced by a space-separated list of names of the sites feeding into the funnel which received the relevant article. If the site is not the target of a funnel, or if the <b>W*</b> flag is not used, the asterisk has no special meaning.</p>
<p>Flushing a program feed does nothing.</p>
<p>For a channel (<b>Tc</b>) or exploder (<b>Tx</b>) feed, the <i>parameter</i> field again names the process to start. As with program feeds, the full path to the program must be specified. However, rather than spawning the program for every article, it is spawned once and then whenever the site receives an article, the data specified by the site flags is written to the standard input of the spawned program. Standard output and error are set as with program feeds. If the process exits, it will be restarted automatically. If the process cannot be started, the server will spool input to a file named <i>pathoutgoing</i>/<i>sitename</i> and will try to start the process again later.</p>
<p>When a channel or exploder feed is flushed, the server closes its end of the pipe to the program's standard input. Any pending data that has not been written will be spooled; see the description of the <b>S</b> flag above. The server will then spawn a new instance of the program. No signal is sent to the program; it is up to the program handling a channel or exploder feed to notice end of file on its standard input and exit appropriately.</p>
<p>Exploders are a special type of channel feed. In addition to the channel feed behavior described above, exploders can also be sent command lines. These lines start with an exclamation point and their interpretation is up to the exploder. The following commands are generated automatically by the server:</p>

<pre>    !newgroup group
    !rmgroup group
    !flush
    !flush site
</pre>
<p>These commands are sent whenever the <a href="/docs/linux/man/8-ctlinnd/">ctlinnd</a>(8) command of the same name is received by the server. In addition, the <a href="/docs/linux/man/8-ctlinnd/">ctlinnd</a>(8) &quot;send&quot; command can be used to send an arbitrary command line to an exploder. The primary exploder is <a href="/docs/linux/man/8-buffchan/">buffchan</a>(8).</p>
<p>Finally, <b>Tm</b> feeds are the input to a funnel. The <i>parameter</i> field of the site should name the site handling articles for all of the funnel inputs.</p> <h2>EXAMPLES</h2>
<p>The syntax of the <i>newsfeeds</i> file is so complex because you can specify a staggering variety of feeds. INN is capable of interacting with a wide variety of programs that do various things with news articles. Far and away the most common two entries in <i>newsfeeds</i>, however, are file feeds for <a href="/docs/linux/man/8-nntpsend/">nntpsend</a>(8) and funnel feeds for <a href="/docs/linux/man/8-innfeed/">innfeed</a>(8).</p>
<p>The former look like this:</p>

<pre>    feed.example.com:*,!control,!control.*,!junk:Tf,Wnm:
</pre>
<p>which generates a file named <i>pathoutgoing</i>/feed.example.com containing one line per article consisting of the storage API token, a space, and the message ID.</p>
<p>The latter look like this:</p>

<pre>    feed.example.com:*,!control,!control.*,!junk:Tm:innfeed!
</pre>
<p>Very similar, except that this is the input to a funnel feed named &quot;innfeed!&quot;. One could also write this as:</p>

<pre>    example/feed.example.com:*,!control,!control.*,!junk:Ap,Tm:innfeed!
</pre>
<p>(note the <b>Ap</b> so that articles that contain just &quot;example&quot; in the Path header field body will still be sent), which is completely equivalent except that this will be logged in <i>pathlog</i>/news as going to the site &quot;example&quot; rather than &quot;feed.example.com&quot;.</p>
<p>The typical feed entry for <a href="/docs/linux/man/8-innfeed/">innfeed</a>(8) is a good example of a channel feed that's the target of various funnel feeds (make sure the path to <b>innfeed</b> is properly set):</p>

<pre>    innfeed!:!*:Tc,Wnm*:&lt;pathbin in inn.conf&gt;/innfeed -y
</pre>
<p>Note that the <i>pattern</i> for this feed is just &quot;!*&quot; so that it won't receive any articles directly. The feed should only receive those articles that would go to one of the funnel feeds that are feeding into it. <a href="/docs/linux/man/8-innfeed/">innfeed</a>(8) will receive one line per article on its standard input containing the storage API token, the message ID, and a space-separated list of sites that should receive that article.</p>
<p>Here's a more esoteric example of a channel feed:</p>

<pre>    watcher!:*:Tc,Wbnm\
        :exec awk '$1 &gt; 1000000 { print &quot;BIG&quot;, $2, $3 }' \
         &gt;&gt; &lt;pathlog&gt;/bigart
</pre>
<p>This receives the byte size of each article along with the storage API token and Message-ID, and appends to a <i>bigart</i> log file a line for every article that's over a million bytes. This is actually rather a strange way to write this since INN can do the size check itself; the following is equivalent:</p>

<pre>    watcher!:*:Tc,&gt;1000000,Wbnm\
        :exec awk '{ print &quot;BIG&quot;, $2, $3}' &gt;&gt; &lt;pathlog&gt;/bigart
</pre>
<p>Here's a cute, really simple news to mail gateway that also serves as an example of a fairly fancy program feed:</p>

<pre>    mailer!:!*:W*,Tp\
        :sm %s | innmail -s &quot;News article&quot; *
</pre>
<p>Remember that &quot;%s&quot; is replaced by the storage API token, so this retrieves the article and pipes it into <b>innmail</b> (which is safer than programs like <a href="/docs/linux/man/1-mail/">Mail</a>(1) because it doesn't parse the body for tilde commands) with a given subject line. Note the use of &quot;*&quot; in the command line and <b>W*</b> in the flags; this entry is designed to be used as the target of funnel feeds such as:</p>

<pre>    peter@example.com:news.software.nntp:Tm:mailer!
    sue@example.com:news.admin.misc:Tm:mailer!
</pre>
<p>Suppose that the server receives an article crossposted between news.admin.misc and news.software.nntp. The server will notice that the article should be sent to the site &quot;peter@example.com&quot; and the site &quot;bob@example.com&quot;, both of which funnel into &quot;mailer!&quot;, so it will look at the &quot;mailer!&quot; site and end up executing the command line:</p>

<pre>    sm @...@ | innmail -s &quot;News article&quot; \
        peter@example.com sue@example.com
</pre>
<p>which will mail the article to both Peter and Sue.</p>
<p>Finally, another very useful example of a channel feed: the standard entry for <a href="/docs/linux/man/8-controlchan/">controlchan</a>(8). Make sure its path is properly set.</p>

<pre>    controlchan!\
        :!*,control,control.*,!control.cancel\
        :AC,Tc,Wnsm:&lt;pathbin in inn.conf&gt;/controlchan
</pre>
<p>This program only wants information about articles posted to a control newsgroup other than control.cancel, which due to the sorting of control messages described in <a href="/docs/linux/man/8-innd/">innd</a>(8) will send it all control messages except for cancel messages. <b>controlchan</b> gets the storage API token, the name of the sending site (for processing old-style ihave and sendme control messages, be sure to read about <i>logipaddr</i> in <a href="/docs/linux/man/8-controlchan/">controlchan</a>(8)), and the message ID for each article.</p>
<p>For many other examples, including examples of the special &quot;ME&quot; site entry, see the example <i>newsfeeds</i> file distributed with INN. Also see the install documentation that comes with INN for information about setting up the standard newsfeeds entries used by most sites.</p> <h2>HISTORY</h2>
<p>Written by Rich $alz &lt;rsalz@uunet.uu.net&gt; for InterNetNews. Reformatted and rewritten in POD by Russ Allbery &lt;eagle@eyrie.org&gt;.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-active/">active</a>(5), <a href="/docs/linux/man/8-buffchan/">buffchan</a>(8), <a href="/docs/linux/man/8-controlchan/">controlchan</a>(8), <a href="/docs/linux/man/8-ctlinnd/">ctlinnd</a>(8), delayer(8), <a href="/docs/linux/man/5-inn-conf/">inn.conf</a>(5), <a href="/docs/linux/man/8-innd/">innd</a>(8), <a href="/docs/linux/man/8-innfeed/">innfeed</a>(8), <a href="/docs/linux/man/8-innxmit/">innxmit</a>(8), libinn_uwildmat(3), <a href="/docs/linux/man/8-nntpsend/">nntpsend</a>(8), <a href="/docs/linux/man/8-sm/">sm</a>(8).</p>
