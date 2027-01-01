---
title: "ovsqlite-util(8)"
name: "ovsqlite-util"
section: "8"
letter: "o"
url: "/docs/linux/man/8-ovsqlite-util/"
description: "ovsqlite-util – Overview manipulation utility for ovsqlite"
---

<p>ovsqlite-util – Overview manipulation utility for ovsqlite</p> <h2>SYNOPSIS</h2>
<pre><code>ovsqlite-util [-AFghioO] [-a article] [-n newsgroup] [-p path]</code></pre><h2>DESCRIPTION</h2>
<p><b>ovsqlite-util</b> is an administrative interface to the ovsqlite overview method for INN. It only works on ovsqlite overview databases, not on any other type of INN overview. (See dedicated <a href="/docs/linux/man/8-ovdb_stat/">ovdb_stat</a>(8) and <a href="/docs/linux/man/8-tdx-util/">tdx-util</a>(8) programs for ovdb and tradindexed overview methods.) It allows the administrator to dump various information about the internal state of the overview, audit it for errors, and fix these errors.</p>
<p>To audit the entire overview database for problems, use <b>-A</b>. The checks can take an extended period of time, depending on the number of newsgroups and articles present in the overview database. Any problems found will be reported to standard error. Use <b>-F</b> to correct the errors found.</p>
<p>It is safe to run this utility while the server is running. In case fixes should be made to the database (when using the <b>-F</b> flag), <b>ovsqlite-util</b> will properly pause the server before performing its operations, and then resume it.</p>
<p>The number of overview records stored in the database can be obtained with the &quot;inndf -n&quot; command.</p>
<p>As <b>ovsqlite-util</b> directly opens the ovsqlite overview database, it may take a longer time to complete when INN is running owing to the fact that <b>ovsqlite-server</b> may hold locks on certain tables, in which case <b>ovsqlite-util</b> just waits for the locks to be released. (The <i>transtimelimit</i> parameter in <i>ovsqlite.conf</i> controls the duration of a transaction, so you may check you have not set a too high value.)</p> <h2>REQUIREMENTS</h2>
<p>The &quot;DBI&quot; Perl module with the &quot;DBD::SQLite&quot; driver must be installed for this program to work. They are present in most distributions as a package named like &quot;libdbd-sqlite3-perl&quot;, &quot;perl-DBD-SQLite&quot; or &quot;p5-DBD-SQLite&quot;. They can also be directly installed from CPAN (&quot;DBI&quot; and &quot;DBD-SQLite&quot; distributions available at &lt;https://metacpan.org/dist/DBI&gt; and &lt;https://metacpan.org/dist/DBD-SQLite&gt;).</p>
<p>Naturally, an ovsqlite overview database also needs being in use, as detailed in the ovsqlite(5) manual page.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b> <i>article</i></dt> 
<dd>The article number or numbers to act on. <i>article</i> is a valid NNTP range, meaning that it can be either a single article number or a range of article numbers (like &quot;1-5&quot;). Either the start or the end (or both) of the range may be omitted, in which case they will be set to the first or last article number in the group. Passing &quot;-&quot; for <i>article</i> is therefore equivalent to not using the <b>-a</b> option at all. <p>Only useful in combination with the <b>-g</b>, <b>-o</b> and <b>-O</b> options to dump overview information.</p> </dd> 
<dt><b>-A</b></dt> 
<dd>Audit the entire overview database for problems. Currently, only one consistency check is performed: the verification that the low water mark, the high water mark and the article count of each newsgroup match the reality of articles present in overview. No changes will be made to the database, but problems will be reported to standard error.</dd> 
<dt><b>-F</b></dt> 
<dd>Audit the entire overview database for problems, fixing them as they're detected where possible. This runs the same checks as the <b>-A</b> flag, and fixes the problems found. Using this option takes care of pausing and resuming INN so that the overview data are not changed by another process during the operations. <p>To see what would be changed by <b>-F</b>, run <b>ovsqlite-util</b> with <b>-A</b> first.</p> </dd> 
<dt><b>-g</b></dt> 
<dd>Dump overall overview information for a particular group. The fields are, in order, the article number, the length of the overview data, the time (in seconds since epoch) when the article arrived on the server, the time (in seconds since epoch) when the article should expire based on its Expires header field (or 0 if there is no Expires header field), and the storage API token of the article. <p>If this option is given, the <b>-n</b> option must also be given to specify the newsgroup on which to act.</p> </dd> 
<dt><b>-i</b></dt> 
<dd>Dump newsgroup-related overview information from the database. This contains similar information to the server <i>active</i> file, such as high and low water marks and moderation status, and is the information that <b>nnrpd</b> hands out to clients. <p>The fields are, in order, the newsgroup name, the high water mark, the low water mark, the count of articles in the group, the group status, the time (in seconds since epoch) when that newsgroup was last expired (or 0 if <b>expireover</b> hasn't run on it yet), and the deletion status of that newsgroup (0 if not marked for removal during the next expiration, and a positive value otherwise).</p> <p>A particular newsgroup can be specified with the <b>-n</b> option. If <b>-n</b> is not given, the entire master index will be dumped.</p> </dd> 
<dt><b>-n</b> <i>newsgroup</i></dt> 
<dd>Specify the newsgroup on which to act, required for the <b>-g</b>, <b>-o</b>, and <b>-O</b> options, and optional for the <b>-i</b> option.</dd> 
<dt><b>-o</b></dt> 
<dd>Dump the overview information for a newsgroup, in the same format as it would be returned to clients but with one modification. Appended to the end of each entry will be four additional pieces of data: the article number according to overview information labelled with &quot;Article:&quot;, the storage API token for that article labelled with &quot;Token:&quot;, the arrival date for that article on the server in RFC 5322 date format labelled with &quot;Arrived:&quot;, and the expiration date for that article (from the Expires header field) in RFC 5322 date format if there is any, labelled with &quot;Expires:&quot;. <p>If this option is given, the <b>-n</b> option must also be given to specify the newsgroup on which to act. By default, all of the overview information for that newsgroup is dumped, but the <b>-a</b> option may be given to restrict the dump to the information for a single article or a range of article numbers.</p> </dd> 
<dt><b>-O</b></dt> 
<dd>Dump the overview information for a newsgroup in the format used by <b>overchan</b> as input. Each line will start with the storage API token, the arrival timestamp in seconds since epoch, the expires timestamp in the same format (or 0 if there is no Expires header field), and then the overview data. <p>If this option is given, the <b>-n</b> option must also be given to specify the newsgroup on which to act. By default, all of the overview information for that newsgroup is dumped, but the <b>-a</b> option may be given to restrict the dump to the information for a single article or a range of article numbers.</p> </dd> 
<dt><b>-p</b> <i>path</i></dt> 
<dd>Act on the overview database rooted in <i>path</i>, overriding the overview path specified in the <i>pathoverview</i> parameter in <i>inn.conf</i>.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Dump newsgroup-related overview information for the overview database in <i>/news/overview</i>, regardless of the overview path specified in <i>inn.conf</i>:</p>

<pre>    ovsqlite-util -i -p /news/overview
</pre>
<p>Dump overall overview information for example.test:</p>

<pre>    ovsqlite-util -g -n example.test
</pre>
<p>Dump the complete overview information for example.test:</p>

<pre>    ovsqlite-util -o -n example.test
</pre>
<p>Dump the overview information for articles 45 and higher in example.test:</p>

<pre>    ovsqlite-util -o -n example.test -a 45-
</pre>
<p>Audit the entire overview database for any problems:</p>

<pre>    ovsqlite-util -A
</pre> <h2>HISTORY</h2>
<p>Written by Julien ÉLIE for InterNetNews.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-expireover/">expireover</a>(8), <a href="/docs/linux/man/8-inndf/">inndf</a>(8), <a href="/docs/linux/man/8-makehistory/">makehistory</a>(8), <a href="/docs/linux/man/8-nnrpd/">nnrpd</a>(8), ovsqlite(5).</p>
