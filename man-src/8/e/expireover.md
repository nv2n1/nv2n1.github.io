---
title: "expireover(8)"
name: "expireover"
section: "8"
letter: "e"
url: "/docs/linux/man/8-expireover/"
description: "expireover – Expire entries from the news overview database"
---

<p>expireover – Expire entries from the news overview database</p> <h2>SYNOPSIS</h2>
<pre><code>expireover [-ekNpqs] [-f file] [-w offset] [-z rmfile] [-Z lowmarkfile]</code></pre><h2>DESCRIPTION</h2>
<p><b>expireover</b> expires old entries from the news overview database. It reads in a list of newsgroups (by default from <i>pathdb</i>/active, but a different file can be specified with the <b>-f</b> option) and then removes from the overview database mentions of any articles that no longer exist in the news spool.</p>
<p>If <i>groupbaseexpiry</i> in <i>inn.conf</i> is true, <b>expireover</b> also removes old articles from the news spool according to the expiration rules in <i>expire.ctl</i>. Otherwise it only removes overview entries for articles that have already been removed by some other process, and <b>-e</b>, <b>-k</b>, <b>-N</b>, <b>-p</b>, <b>-q</b>, <b>-w</b>, and <b>-z</b> are all ignored.</p>
<p>When <i>expiretombstone</i> and <i>groupbaseexpiry</i> are enabled in <i>inn.conf</i>, <b>expireover</b> appends each cancelled token to <i>expireover.tombstone.NEW</i> in <i>pathdb</i> under an exclusive POSIX lock, and atomically renames the file into place on a clean run. In delayrm mode (<b>-z</b>), the rename is performed by <b>expirerm</b> after <b>fastrm</b> succeeds. The next <b>expire</b> run consumes this log to skip per-article storage existence checks. See <a href="/docs/linux/man/5-inn-conf/">inn.conf</a>(5) under <i>expiretombstone</i>.</p>
<p>When <i>groupbaseexpiry</i> is set, the default behavior of <b>expireover</b> is to remove the article from the spool once it expires out of all of the newsgroups to which it was crossposted. The article is, however, removed from the overview database of each newsgroup as soon as it expires out of that individual newsgroup. The effect is that an article crossposted to several groups will be removed from the overview database from each group one-by-one as its age passes the expiration threshold for that group as set in <i>expire.ctl</i>, and then when it expires out of the last newsgroup, it will be deleted from the news spool.</p>
<p>Articles that are stored in self-expiring storage backends such as CNFS are normally treated differently and not expired until they expire out of the backend regardless of <i>expire.ctl</i>. See <b>-N</b>, however.</p>
<p>By default, <b>expireover</b> purges all overview information for newsgroups that have been removed from the server; this behavior is suppressed if <b>-f</b> is given.</p>
<p>To speed up the existence check for each article, <b>expireover</b> builds a Bloom filter from the <i>history</i> file at startup. This replaces per-article random I/O into the <i>history</i> file with a single sequential read, which is critical for large spools. The Bloom filter is a positive-only cache: if it reports an article probably exists, the slow history lookup is skipped. If it reports the article is not found, <b>expireover</b> falls back to a direct history lookup for correctness. False positives (the Bloom filter incorrectly reporting an article exists) are benign; the orphaned overview entry will be cleaned up on the next expiration run.</p>
<p>The false positive rate and memory usage of the Bloom filter are controlled by the <i>expirebloomfp</i> setting in <i>inn.conf</i>. Setting it to &quot;0&quot; disables the Bloom filter. The Bloom filter is also disabled when the <b>-s</b> flag is used.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-e</b></dt> 
<dd>Remove articles from the news spool and all overview databases as soon as they expire out of any newsgroup to which they are posted, rather than retain them until they expire out of all newsgroups. <b>-e</b> and <b>-k</b> cannot be used at the same time. This flag is ignored if <i>groupbaseexpiry</i> is false.</dd> 
<dt><b>-f</b> <i>file</i></dt> 
<dd>Use <i>file</i> as the newsgroup list instead of <i>pathdb</i>/active. <i>file</i> can be &quot;-&quot; to indicate standard input. Using this flag suppresses the normal purge of all overview information from newsgroups that have been removed from the server.</dd> 
<dt><b>-k</b></dt> 
<dd>Retain all overview information for an article, as well as the article itself, until it expires out of all newsgroups to which it was posted. This can cause articles to stick around in a newsgroup for longer than the <i>expire.ctl</i> rules indicate, when they're crossposted. <b>-e</b> and <b>-k</b> cannot be used at the same time. This flag is ignored if <i>groupbaseexpiry</i> is false.</dd> 
<dt><b>-N</b></dt> 
<dd>Apply <i>expire.ctl</i> rules to expire articles even from storage methods that have self-expire functionality. This may remove articles from self-expiring storage methods before the articles &quot;naturally&quot; expire. This flag is ignored if <i>groupbaseexpiry</i> is false.</dd> 
<dt><b>-p</b></dt> 
<dd>By default, <b>expireover</b> bases decisions on whether to remove an article on the arrival time on the server. This means that articles may be kept a little longer than if the decision were based on the article's posting date. If this option is given, expiration decisions are based on the article posting date instead. This flag is ignored if <i>groupbaseexpiry</i> is false.</dd> 
<dt><b>-q</b></dt> 
<dd><b>expireover</b> normally prints statistics at the end of the expiration process. <b>-q</b> suppresses this report. This flag is ignored if <i>groupbaseexpiry</i> is false.</dd> 
<dt><b>-s</b></dt> 
<dd><b>expireover</b> normally only checks the existence of articles in the news spool if querying the storage method for that article to see if it still exists is considered &quot;inexpensive&quot;. To always check the existence of all articles regardless of how resource-intensive this may be, use the <b>-s</b> flag. See <a href="/docs/linux/man/5-storage-conf/">storage.conf</a>(5) for more information about this metric.</dd> 
<dt><b>-w</b> <i>offset</i></dt> 
<dd>&quot;Warps&quot; time so that <b>expireover</b> thinks that it's running at some time other than the current time. This is occasionally useful to force groups to be expired or not expired without changing <i>expire.ctl</i> for the expire run. <i>offset</i> should be a signed floating point number specifying the number of days difference from the current time to use as &quot;now&quot;. This flag is ignored if <i>groupbaseexpiry</i> is false.</dd> 
<dt><b>-z</b> <i>rmfile</i></dt> 
<dd>Don't remove articles immediately but instead write the path to the article or the token of the article to <i>rmfile</i>, which is suitable input for <a href="/docs/linux/man/1-fastrm/">fastrm</a>(1). This can substantially speed up deletion of expired articles for those storage methods where each article is a single file (such as tradspool and timehash). See the description of the <i>delayrm</i> keyword in <a href="/docs/linux/man/8-news-daily/">news.daily</a>(8) for more details. This flag is ignored if <i>groupbaseexpiry</i> is false.</dd> 
<dt><b>-Z</b> <i>lowmarkfile</i></dt> 
<dd>Write the lowest article numbers for each newsgroup as it's expired to the specified file. This file is then suitable for &quot;ctlinnd lowmark&quot;. See <a href="/docs/linux/man/8-ctlinnd/">ctlinnd</a>(8) for more information.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Normally <b>expireover</b> is invoked from <a href="/docs/linux/man/8-news-daily/">news.daily</a>(8), which handles such things as processing the <i>rmfile</i> and <i>lowmarkfile</i> if necessary. Sometimes it's convenient to manually expire a particular newsgroup, however. This can be done with a command like:</p>

<pre>    echo example.test | expireover -f - -Z &lt;pathtmp in inn.conf&gt;/lowmark
    ctlinnd lowmark &lt;pathtmp&gt;/lowmark
</pre>
<p>This can be particularly useful if a lot of articles in a particular group have expired but the overview information is still present, causing some clients to see a lot of &quot;this article may have been cancelled&quot; messages when they first enter the newsgroup.</p> <h2>HISTORY</h2>
<p>Written by Rob Robertson &lt;rob@violet.berkeley.edu&gt; and Rich $alz &lt;rsalz@uunet.uu.net&gt; (with help from Dave Lawrence &lt;tale@uunet.uu.net&gt;) for InterNetNews.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-active/">active</a>(5), <a href="/docs/linux/man/8-ctlinnd/">ctlinnd</a>(8), <a href="/docs/linux/man/8-expire/">expire</a>(8), <a href="/docs/linux/man/5-expire-ctl/">expire.ctl</a>(5), <a href="/docs/linux/man/5-inn-conf/">inn.conf</a>(5), <a href="/docs/linux/man/8-news-daily/">news.daily</a>(8).</p>
