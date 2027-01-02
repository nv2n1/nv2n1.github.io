---
title: "public-inbox-config(5)"
name: "public-inbox-config"
section: "5"
letter: "p"
url: "/docs/linux/man/5-public-inbox-config/"
description: "public-inbox-config – public-inbox config file description"
---

<p>public-inbox-config – public-inbox config file description</p> <h2>SYNOPSIS</h2>
<pre><code>~/.public-inbox/config</code></pre><h2>DESCRIPTION</h2>
<p>The public-inbox config file is parseable by <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1). This is a global configuration file for mapping/discovering all public-inboxes used by a particular user.</p> <h2>CONFIGURATION FILE</h2> <h3>EXAMPLE</h3>
<pre>        [publicinbox &quot;test&quot;]
                inboxdir = /home/user/path/to/test.git
                ; multiple addresses are supported
                address = test@example.com
                ; address = alternate@example.com
                url = http://example.com/test
                newsgroup = inbox.test
                ; backwards compatibility with public-inbox pre-1.2.0,
                ; &quot;inboxdir&quot; takes precedence over &quot;mainrepo&quot;
                mainrepo = /home/user/path/to/test.git
</pre> <h3>VARIABLES</h3>
<dl> 
<dt>publicinbox.&lt;name&gt;.address</dt> 
<dd>The email address of the public-inbox. May be specified more than once for merging multiple mailing lists (or migrating to new addresses). This must be specified at least once, the first value will be considered the primary address for informational purposes. <p>Default: none, required</p> </dd> 
<dt>publicinbox.&lt;name&gt;.inboxdir</dt> 
<dd>The absolute path to the directory which hosts the public-inbox. This must be specified once. <p>This was previously known as &quot;mainrepo&quot;, which remains supported, but &quot;inboxdir&quot; takes precedence.</p> <p>Default: none, required</p> </dd> 
<dt>publicinbox.&lt;name&gt;.url</dt> 
<dd>The primary URL for hosting the HTTP/HTTPS archives. Additional HTTP/HTTPS URLs may be specified via &quot;$GIT_DIR/cloneurl&quot; as documented in <b><a href="/docs/linux/man/1-gitweb/">gitweb</a></b>(1) <p>Default: none, optional</p> </dd> 
<dt>publicinbox.&lt;name&gt;.newsgroup</dt> 
<dd>The NNTP group name for use with <b>public-inbox-nntpd</b>(1). This may be any newsgroup name with hierarchies delimited by &quot;.&quot;. For example, the newsgroup for &lt;mailto:meta@public-inbox.org&gt; is: &quot;inbox.comp.mail.public-inbox.meta&quot; <p>It also configures the folder hierarchy used by <b>public-inbox-imapd</b>(1) as well as <b>public-inbox-pop3d</b>(1)</p> <p>Omitting this for a given inbox will prevent the inbox from being served by <b>public-inbox-nntpd</b>(1), <b>public-inbox-imapd</b>(1), and/or <b>public-inbox-pop3d</b>(1)</p> <p>Default: none, optional</p> </dd> 
<dt>publicinbox.&lt;name&gt;.watch</dt> 
<dd>See <b>public-inbox-watch</b>(1)</dd> 
<dt>publicinbox.&lt;name&gt;.watchheader</dt> 
<dd>See <b>public-inbox-watch</b>(1)</dd> 
<dt>publicinbox.&lt;name&gt;.listid</dt> 
<dd>The rfc2919 &lt;https://tools.ietf.org/html/rfc2919&gt; header without angle brackets for <b>public-inbox-mda</b>(1) deliveries and <b>public-inbox-watch</b>(1). <p>For public-inbox-watch users, this is a shortcut for specifying &quot;publicinbox.$NAME.watchheader=List-Id:&lt;foo.example.com&gt;&quot;</p> <p>For public-inbox-mda users, this may be used to avoid recipient matching via &quot;ORIGINAL_RECIPIENT&quot; environment variable.</p> <p>This may be specified multiple times for merging multiple mailing lists into a single public-inbox, only one &quot;List-Id&quot; header needs to match.</p> <p>Default: none</p> </dd> 
<dt>publicinbox.&lt;name&gt;.imapmirror</dt> 
<dd>This may be the full IMAP URL of an independently-run IMAP mirror. <p>Default: none</p> </dd> 
<dt>publicinbox.&lt;name&gt;.nntpmirror</dt> 
<dd>This may be the full NNTP URL of an independently-run mirror. For example, the https://public-inbox.org/meta/ inbox is mirrored by Gmane at &quot;nntp://news.gmane.io/gmane.mail.public-inbox.general&quot; <p>Default: none</p> </dd> 
<dt>publicinbox.&lt;name&gt;.indexlevel</dt> 
<dd>The indexing level for <b>public-inbox-index</b>(1) <p>&quot;basic&quot; only requires <b>DBD::SQLite</b>(3pm) and provides all NNTP functionality along with thread-awareness in the WWW interface.</p> <p>&quot;medium&quot; requires <b>Search::Xapian</b>(3pm) to provide full-text term search functionality in the WWW UI.</p> <p>&quot;full&quot; also includes positional information used by Xapian to allow for searching for phrases using quoted text. (e.g. &quot;looking for a complete sentence&quot;)</p> <p>Default: &quot;full&quot;</p> </dd> 
<dt>publicinbox.&lt;name&gt;.boost</dt> 
<dd>Control indexing order for <b>public-inbox-extindex</b>(1), with ties broken by config file order. This only affects indexing and does not affect messages which are already indexed. <p>Default: 0</p> </dd> 
<dt>publicinbox.&lt;name&gt;.indexSequentialShard</dt> 
<dd>See &quot;publicInbox.indexSequentialShard&quot; in <b>public-inbox-index</b>(1)</dd> 
<dt>publicinbox.&lt;name&gt;.httpbackendmax</dt> 
<dd>If a digit, the maximum number of parallel <b><a href="/docs/linux/man/1-git-http-backend/">git-http-backend</a></b>(1) processes to allow for cloning this particular inbox. <p>If an alphanumeric value starting with a lowercase alphabetic character is specified, the inbox will use a &quot;NAMED LIMITER&quot; which can be shared by multiple inboxes.</p> <p>Default: 32 (using a default limiter shared by all inboxes)</p> </dd> 
<dt>publicinbox.&lt;name&gt;.coderepo</dt> 
<dd>The nickname of a &quot;coderepo&quot; section associated with the inbox. May be specified more than once for M:N mapping of code repos to inboxes. If enabled, diff hunk headers in patch emails will link to the line numbers of blobs. <p>Default: none</p> </dd> 
<dt>publicinbox.&lt;name&gt;.replyto</dt> 
<dd>May be used to control how reply instructions in the PSGI interface are displayed. <p>&quot;:none=dead inbox&quot; may be specified to denote an inactive list (&quot;dead inbox&quot; may be replaced with another phrase).</p> <p>A list of comma-delimited email addresses may be specified. This can be useful for dedicated inboxes for bot emails, but discussion happens on a separate mailing list/inbox.</p> <p>Mirrors of existing centralized mailing lists may use &quot;:list&quot; here to redirect mail only to the configured inbox address. The use of &quot;:list&quot; is discouraged for new mailing lists, as it leads to centralization.</p> <p>Default: :all</p> </dd> 
<dt>publicinbox.css</dt> 
<dd>The local path name of a CSS file for the PSGI web interface. May contain the attributes &quot;media&quot;, &quot;title&quot; and &quot;href&quot; which match the associated attributes of the HTML &lt;style&gt; tag. &quot;href&quot; may be specified to point to the URL of an remote CSS file and the path may be &quot;/dev/null&quot; or any empty file. Multiple files may be specified and will be included in the order specified.</dd> 
<dt>publicinboxmda.spamcheck</dt> 
<dd>This may be set to &quot;none&quot; to disable the use of SpamAssassin <b><a href="/docs/linux/man/1-spamc/">spamc</a></b>(1) for filtering spam before it is imported into git history. Other spam filtering backends may be supported in the future. <p>Default: spamc</p> </dd> 
<dt>publicinboxwatch.spamcheck</dt> 
<dd>See <b>public-inbox-watch</b>(1)</dd> 
<dt>publicinboxwatch.watchspam</dt> 
<dd>See <b>public-inbox-watch</b>(1)</dd> 
<dt>publicinbox.imapserver</dt> 
<dd>Set this to point to the hostname(s) of the <b>public-inbox-imapd</b>(1) instance. This is used to advertise the existence of the IMAP endpoint in the PublicInbox::WWW HTML interface. <p>Default: none</p> </dd> 
<dt>publicinbox.nntpserver</dt> 
<dd>Same as &quot;publicinbox.imapserver&quot;, but for the hostname(s) of the <b>public-inbox-nntpd</b>(1) instance. <p>Default: none</p> </dd> 
<dt>publicinbox.pop3server</dt> 
<dd>Same as &quot;publicinbox.imapserver&quot;, but for the hostname(s) of the <b>public-inbox-pop3d</b>(1) instance. <p>Default: none</p> </dd> 
<dt>publicinbox.pop3state</dt> 
<dd>See &quot;publicinbox.pop3state&quot; in <b>public-inbox-pop3d</b>(1)</dd> 
<dt>publicinbox.&lt;name&gt;.feedmax</dt> 
<dd>The size of an Atom feed for the inbox. If specified more than once, only the last value is used. Invalid values (&lt;= 0) will be treated as the default value. <p>Default: 25</p> </dd> 
<dt>publicinbox.&lt;name&gt;.hide</dt> 
<dd>A comma-delimited list of listings to hide the inbox from. <p>Valid values are currently &quot;www&quot; and &quot;manifest&quot;.</p> <p>Default: none</p> </dd> 
<dt>coderepo.&lt;nick&gt;.dir</dt> 
<dd>The path to a git repository for &quot;publicinbox.&lt;name&gt;.coderepo&quot;</dd> 
<dt>coderepo.&lt;nick&gt;.cgitUrl</dt> 
<dd>The URL of the cgit instance associated with the coderepo. <p>Default: none</p> </dd> 
<dt>publicinbox.cgitrc</dt> 
<dd>A path to a <b><a href="/docs/linux/man/5-cgitrc/">cgitrc</a></b>(5) file. &quot;repo.url&quot; directives in the cgitrc will be mapped to the nickname of a coderepo (without trailing slash), and &quot;repo.path&quot; directives map to &quot;coderepo.&lt;nick&gt;.dir&quot;. Use of this directive allows admins of existing cgit installations to skip declaring coderepo sections and map inboxes directly to code repositories known to cgit. <p>Macro expansion (e.g. $HTTP_HOST) is not yet supported.</p> </dd> 
<dt>publicinbox.cgitbin</dt> 
<dd>A path to the &quot;cgit.cgi&quot; executable. The PublicInbox::WWW interface can spawn cgit as a fallback if the publicinbox.cgitrc directive is configured. <p>Default: /var/www/htdocs/cgit/cgit.cgi or /usr/lib/cgit/cgit.cgi</p> </dd> 
<dt>publicinbox.cgitdata</dt> 
<dd>A path to the data directory used by cgit for storing static files. Typically guessed based the location of &quot;cgit.cgi&quot; (from &quot;publicinbox.cgitbin&quot;, but may be overridden. <p>Default: basename of &quot;publicinbox.cgitbin&quot;, /var/www/htdocs/cgit/ or /usr/share/cgit/</p> </dd> 
<dt>publicinbox.mailEditor</dt> 
<dd>See <b>public-inbox-edit</b>(1)</dd> 
<dt>publicinbox.indexMaxSize =item publicinbox.indexBatchSize =item publicinbox.indexSequentialShard</dt> 
<dd>See <b>public-inbox-index</b>(1)</dd> 
<dt>publicinbox.wwwlisting</dt> 
<dd>Enable a HTML listing style when the root path of the URL '/' is accessed. Valid values are:</dd>
</dl> <ul> <li>all - Show all inboxes</li> <li>404 - Return a 404 page. This is useful to allow customization with <b>Plack::App::Cascade</b>(3pm)</li> <li>match=domain - Only show inboxes with URLs which belong to the domain of the HTTP request</li>
</ul> <p>Default: 404</p> <dl> 
<dt>publicinbox.grokmanifest</dt> 
<dd>Controls the generation of a grokmirror-compatible gzipped JSON file at the top-level of the PSGI interface. You generally do not need to change this from the default. <p>Valid values are:</p> </dd>
</dl> <ul> <li>match=domain - Only include inboxes with URLs which belong to the domain of the HTTP request. This is compatible with virtual hosting where several domains come from the same host.</li> <li>all - All inboxes are present in &quot;manifest.js.gz&quot;, regardless of domain. Only use this if you're serving HTTP requests in a domain-agnostic manner.</li> <li>404 - &quot;manifest.js.gz&quot; will only contain an empty JSON array. This does NOT affect &quot;$INBOX_URL/manifest.js.gz&quot;, which will always contain all git repos used by the inbox at $INBOX_URL</li>
</ul> <p>Default: &quot;match=domain&quot;</p> <dl> 
<dt>publicinbox.&lt;name&gt;.obfuscate</dt> 
<dd>Whether to obfuscate email addresses in the PublicInbox::WWW HTML interface. <p>Default: false</p> </dd> 
<dt>publicinbox.noObfuscate</dt> 
<dd>A space-delimited list of well-known addresses and domains that should not be obfuscated when &quot;publicinbox.$NAME.obfuscate&quot; is true (e.g., &quot;public@example.com&quot; and &quot;@example.com&quot;). This may be specified more than once, in which case the values are merged. <p>Default: none</p> </dd> 
<dt>extindex.&lt;name&gt;.topdir</dt> 
<dd>The directory of an external index. See <b>public-inbox-extindex</b>(1) for more details.</dd> 
<dt>extindex.&lt;name&gt;.url</dt> 
<dd>Identical to &quot;publicinbox.&lt;name&gt;.url&quot;, but for external indices</dd> 
<dt>extindex.&lt;name&gt;.coderepo</dt> 
<dd>Identical to &quot;publicinbox.&lt;name&gt;.coderepo&quot;, but for external indices. Code repos may be freely associated with any number of public inboxes and external indices.</dd>
</dl> <h3>NAMED LIMITER (PSGI)</h3>
<p>Named limiters are useful for preventing large inboxes from monopolizing (or overloading) the server. Since serving git clones (via <b><a href="/docs/linux/man/1-git-http-backend/">git-http-backend</a></b>(1) can be memory-intensive for large inboxes, it makes sense to put large inboxes on a named limiter with a low max value; while smaller inboxes can use the default limiter.</p>
<p>&quot;RLIMIT_*&quot; keys may be set to enforce resource limits for a particular limiter (<b>BSD::Resource</b>(3pm) is required).</p>
<p>Default named-limiters are prefixed with &quot;-&quot;. Currently, the &quot;-cgit&quot; named limiter is reserved for instances spawning cgit via &quot;publicinbox.cgitrc&quot;</p>
<dl> 
<dt>publicinboxlimiter.&lt;name&gt;.max</dt> 
<dd>The maximum number of parallel processes for the given limiter.</dd> 
<dt>publicinboxlimiter.&lt;name&gt;.rlimitCore</dt> 
 
<dt>publicinboxlimiter.&lt;name&gt;.rlimitCPU</dt> 
 
<dt>publicinboxlimiter.&lt;name&gt;.rlimitData</dt> 
<dd>The maximum core size, CPU time, or data size processes run with the given limiter will use. This may be comma-separated to distinguish soft and hard limits. The word &quot;INFINITY&quot; is accepted as the RLIM_INFINITY constant (if supported by your OS). <p>See <b><a href="/docs/linux/man/2-setrlimit/">setrlimit</a></b>(2) for more info on the behavior of RLIMIT_CORE, RLIMIT_CPU, and RLIMIT_DATA for you operating system.</p> </dd>
</dl>
<p><i>EXAMPLE WITH NAMED LIMITERS</i></p>

<pre>        ; big inboxes which require lots of memory to clone:
        [publicinbox &quot;big1&quot;]
                inboxdir = /path/to/big1
                address = big1@example.com
                httpbackendmax = big
        [publicinbox &quot;big2&quot;]
                inboxdir = /path/to/big2
                address = big2@example.com
                httpbackendmax = big
        ; tiny inboxes which are easily cloned:
        [publicinbox &quot;tiny1&quot;]
                inboxdir = /path/to/tiny1
                address = tiny1@example.com
        [publicinbox &quot;tiny2&quot;]
                inboxdir = /path/to/tiny2
                address = tiny2@example.com
        [publicinboxlimiter &quot;big&quot;]
                max = 4
</pre>
<p>In the above example, the &quot;big1&quot; and &quot;big2&quot; are limited to four parallel <b><a href="/docs/linux/man/1-git-http-backend/">git-http-backend</a></b>(1) processes between them.</p>
<p>However, &quot;tiny1&quot; and &quot;tiny2&quot; will share the default limiter which means there can be 32 <b><a href="/docs/linux/man/1-git-http-backend/">git-http-backend</a></b>(1) processes between them.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt>PI_CONFIG</dt> 
<dd>Used to override the default &quot;~/.public-inbox/config&quot; value.</dd>
</dl> <h2>CONTACT</h2>
<p>Feedback welcome via plain-text mail to &lt;mailto:meta@public-inbox.org&gt;</p>
<p>The mail archives are hosted at &lt;https://public-inbox.org/meta/&gt; and &lt;http://4uok3hntl7oi7b4uf4rtfwefqeexfzil2w6kgk2jn5z2f764irre7byd.onion/meta/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright all contributors &lt;mailto:meta@public-inbox.org&gt;</p>
<p>License: AGPL-3.0+ &lt;https://www.gnu.org/licenses/agpl-3.0.txt&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-git/">git</a></b>(1), <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1), <b>public-inbox-daemon</b>(8), <b>public-inbox-mda</b>(1), <b>public-inbox-watch</b>(1), grokmirror &lt;https://git.kernel.org/pub/scm/utils/grokmirror/grokmirror.git&gt;</p>
