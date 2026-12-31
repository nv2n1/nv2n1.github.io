---
title: "tdx-util(8)"
name: "tdx-util"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tdx-util/"
description: "tdx-util – Overview manipulation utility for tradindexed"
---

<p>tdx-util – Overview manipulation utility for tradindexed</p> <h2>SYNOPSIS</h2>
<pre><code>tdx-util [-AFcgioO] [-a article] [-f status] [-n newsgroup] [-p path] [-R path]</code></pre><h2>DESCRIPTION</h2>
<p><b>tdx-util</b> is an administrative interface to the tradindexed overview method for INN. It only works on tradindexed overview databases, not on any other type of INN overview. (See dedicated <a href="/docs/linux/man/8-ovdb_stat/">ovdb_stat</a>(8) and ovsqlite-util(8) programs for ovdb and ovqslite overview methods.) It allows the administrator to dump various information about the internal state of the overview, audit it for errors, and rebuild portions of the overview database.</p>
<p>The tradindexed overview method should lock properly and therefore it should be safe to run this utility and perform any operation it performs, including full repairs or per-group overview rebuilds, while the server is running. However, note that some of the operations performed by this utility can take an extended period of time and will hold locks in the overview database during that period, which depending on what the server is doing may cause the server to stall until <b>tdx-util</b> completes its operation.</p>
<p>The dump operations are <b>-i</b>, which dumps the master index for the overview database, <b>-g</b>, which dumps the index for an individual group, and <b>-o</b> and <b>-O</b>, which dump the overview information for a particular group (including the additional metadata stored in the index) in two different formats. For <b>-g</b>, <b>-o</b>, and <b>-O</b>, the <b>-n</b> option must also be given to specify a newsgroup to operate on.</p>
<p>To add a new newsgroup to the overview database, use <b>-c</b>. A group must be specified with <b>-n</b>. If the group status is something other than &quot;y&quot;, it should be specified with <b>-f</b>, and the low and high article numbers may be specified with <b>-a</b>. If only one number is given rather than a range, it will be taken to be the high water mark and the low mark will be set to 1.</p>
<p>To audit the entire overview database for problems, use <b>-A</b>. Any problems found will be reported to standard error. Use <b>-F</b> to correct the errors found.</p>
<p>To rebuild the database for a particular newsgroup, use <b>-R</b>. The <b>-R</b> option takes a path to a directory which contains all of the articles for that newsgroup, one per file. The names of the files must be the numbers of the articles in that group. (In other words, this directory must be a traditional spool directory for that group.) The <b>-n</b> option must also be given to specify the newsgroup for which the overview is being rebuilt.</p>
<p>For all operations performed by <b>tdx-util</b>, a different overview database than the one specified in <i>inn.conf</i> may be specified using the <b>-p</b> option.</p>
<p>The number of overview records stored in the database can be obtained with the &quot;inndf -n&quot; command.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b> <i>article</i></dt> 
<dd>The article number or numbers to act on. <i>article</i> is a valid NNTP range, meaning that it can be either a single article number or a range of article numbers (like &quot;1-5&quot;). Either the start or the end (or both) of the range may be omitted, in which case they will be set to the first or last article number in the group. Passing &quot;-&quot; for <i>article</i> is therefore equivalent to not using the <b>-a</b> option at all. <p>Only useful in combination with the <b>-o</b> and <b>-O</b> options to dump overview information or with <b>-c</b> to specify the low and high article numbers when creating a group.</p> </dd> 
<dt><b>-A</b></dt> 
<dd>Audit the entire overview database for problems. This runs the internal consistency checks built into the tradindexed overview implementation, checking such things as the validity and reachability of all group index entries, the format of the individual overview entries, the correspondence of index entries to overview data, and similar such things. No changes will be made to the database, but problems will be reported to standard error.</dd> 
<dt><b>-c</b></dt> 
<dd>Create a new group in the overview database. The group must be specified with <b>-n</b>. The newsgroup status defaults to &quot;y&quot; but may be set with <b>-f</b>. The low and high article numbers default to 1 and 0 respectively, but may be set with <b>-a</b>. If only one number is given to <b>-a</b>, it is taken as the high article number.</dd> 
<dt><b>-F</b></dt> 
<dd>Audit the entire overview database for problems, fixing them as they're detected where possible. This runs the internal consistency checks built into the tradindexed overview implementation, checking such things as the validity and reachability of all group index entries, the format of the individual overview entries, the correspondence of index entries to overview data, and similar such things. The strategy used when fixing problems is to throw away data that's unrecoverable, so be warned that using this option may result in inaccessible articles if their overview data has been corrupted. <p>To see what would be changed by <b>-F</b>, run <b>tdx-util</b> with <b>-A</b> first.</p> </dd> 
<dt><b>-f</b> <i>status</i></dt> 
<dd>When creating a newsgroup with <b>-c</b>, set the status of the newly created group to <i>status</i> instead of &quot;y&quot;. Only useful with <b>-c</b>.</dd> 
<dt><b>-g</b></dt> 
<dd>Dump the index of a particular group. The fields are, in order, the article number, the offset of the data for that article in the overview data file for that group, the length of the overview data, the time (in seconds since epoch) when the article arrived on the server, the time (in seconds since epoch) when the article should expire based on its Expires header field (or 0 if there is no Expires header field), and the storage API token of the article. <p>If this option is given, the <b>-n</b> option must also be given to specify the newsgroup on which to act.</p> </dd> 
<dt><b>-i</b></dt> 
<dd>Dump the master index of the overview database. This contains similar information to the server <i>active</i> file, such as high and low water marks and moderation status, and is the information that <b>nnrpd</b> hands out to clients. <p>The fields are, in order, the newsgroup name, the high water mark, the low water mark, the base article number (the point at which the group index begins), the count of articles in the group, the group status, the time (in seconds since epoch) when that newsgroup was deleted or 0 if it hasn't been, and the inode of the index file for that group.</p> <p>A particular newsgroup can be specified with the <b>-n</b> option. If <b>-n</b> is not given, the entire master index will be dumped.</p> </dd> 
<dt><b>-n</b> <i>newsgroup</i></dt> 
<dd>Specify the newsgroup on which to act, required for the <b>-c</b>, <b>-g</b>, <b>-o</b>, <b>-O</b>, and <b>-R</b> options, and optional for the <b>-i</b> option.</dd> 
<dt><b>-o</b></dt> 
<dd>Dump the overview information for a newsgroup, in the same format as it would be returned to clients but with one modification. Appended to the end of each entry will be four additional pieces of data: the article number according to the index file for that group labelled with &quot;Article:&quot;, the storage API token for that article labelled with &quot;Token:&quot;, the arrival date for that article on the server in RFC 5322 date format labelled with &quot;Arrived:&quot;, and the expiration date for that article (from the Expires header field) in RFC 5322 date format if there is any, labelled with &quot;Expires:&quot;. <p>If this option is given, the <b>-n</b> option must also be given to specify the newsgroup on which to act. By default, all of the overview information for that newsgroup is dumped, but the <b>-a</b> option may be given to restrict the dump to the information for a single article or a range of article numbers.</p> </dd> 
<dt><b>-O</b></dt> 
<dd>Dump the overview information for a newsgroup in the format used by <b>overchan</b> as input. Each line will start with the storage API token, the arrival timestamp in seconds since epoch, the expires timestamp in the same format (or 0 if there is no Expires header field), and then the overview data. <p>If this option is given, the <b>-n</b> option must also be given to specify the newsgroup on which to act. By default, all of the overview information for that newsgroup is dumped, but the <b>-a</b> option may be given to restrict the dump to the information for a single article or a range of article numbers.</p> </dd> 
<dt><b>-p</b> <i>path</i></dt> 
<dd>Act on the overview database rooted in <i>path</i>, overriding the overview path specified in <i>inn.conf</i>.</dd> 
<dt><b>-R</b> <i>path</i></dt> 
<dd>Rebuild the overview for a given group from the articles stored in <i>path</i>. The articles must be in the form of a traditional spool directory; in other words, each article must be in a separate file and the name of the file must match the article number of the article. <p>If this option is given, the <b>-n</b> option must also be given to specify the newsgroup on which to act.</p> </dd>
</dl> <h2>EXAMPLES</h2>
<p>Dump the master index for the overview database in <i>/news/overview</i>, regardless of the overview path specified in <i>inn.conf</i>:</p>

<pre>    tdx-util -i -p /news/overview
</pre>
<p>Dump the group index for example.test:</p>

<pre>    tdx-util -g -n example.test
</pre>
<p>Dump the complete overview information for example.test:</p>

<pre>    tdx-util -o -n example.test
</pre>
<p>Dump the overview information for articles 45 and higher in example.test:</p>

<pre>    tdx-util -o -n example.test -a 45-
</pre>
<p>Create an entry for example.test with mode m and low and high article numbers of 4 and 23, respectively.</p>

<pre>    tdx-util -c -n example.test -f m -a 4-23
</pre>
<p>Audit the entire overview database for any problems:</p>

<pre>    tdx-util -A
</pre>
<p>Rebuild the overview information for example.test from a traditional spool directory:</p>

<pre>    tdx-util -R &lt;patharticles in inn.conf&gt;/example/test -n example.test
</pre>
<p>The last command may be useful for recovering from a bad crash or corrupted overview information for a particular group, if you are also using the tradspool article storage method.</p> <h2>HISTORY</h2>
<p>Written by Russ Allbery &lt;eagle@eyrie.org&gt; for InterNetNews.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-inndf/">inndf</a>(8), <a href="/docs/linux/man/8-makehistory/">makehistory</a>(8), <a href="/docs/linux/man/8-nnrpd/">nnrpd</a>(8).</p>
