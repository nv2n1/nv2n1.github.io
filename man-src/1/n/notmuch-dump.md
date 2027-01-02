---
title: "notmuch-dump(1)"
name: "notmuch-dump"
section: "1"
letter: "n"
url: "/docs/linux/man/1-notmuch-dump/"
description: "notmuch-dump – creates a plain-text dump of the tags of each message"
---

<p>notmuch-dump – creates a plain-text dump of the tags of each message</p> <h2>SYNOPSIS</h2>
<pre><code>notmuch dump [--gzip] [--format=(batch-tag|sup)] [--output=&lt;file&gt;] [--] [&lt;search-term&gt; ...]</code></pre><h2>DESCRIPTION</h2>
<p>Dump tags for messages matching the given search terms.</p>
<p>Output is to the given filename, if any, or to stdout.</p>
<p>These tags are the only data in the notmuch database that can't be recreated from the messages themselves. The output of notmuch dump is therefore the only critical thing to backup (and much more friendly to incremental backup than the native database files.)</p>
<p>See notmuch-search-terms for details of the supported syntax for &lt;search-terms&gt;. With no search terms, a dump of all messages in the database will be generated. A <b>--</b> argument instructs notmuch that the remaining arguments are search terms.</p>
<p>Supported options for <b>dump</b> include</p> <dl> 
<dt><b>--gzip</b></dt> 
<dd>Compress the output in a format compatible with <b><a href="/docs/linux/man/1-gzip/">gzip</a>(1) &lt;https://manpages.debian.org/gzip.1.html&gt;</b>.</dd>
</dl><dl> 
<dt><b>--format=(sup|batch-tag)</b></dt> 
<dd>Notmuch restore supports two plain text dump formats, both with one message-id per line, followed by a list of tags.</dd>
</dl> <dl> 
<dt><b>batch-tag</b></dt> 
<dd>The default <b>batch-tag</b> dump format is intended to more robust against malformed message-ids and tags containing whitespace or non-<b><a href="/docs/linux/man/7-ascii/">ascii</a>(7) &lt;https://manpages.debian.org/ascii.7.html&gt;</b> characters. Each line has the form:</dd>
</dl> 
<pre>+&lt;*encoded-tag*\ &gt; +&lt;*encoded-tag*\ &gt; ... -- id:&lt;*quoted-message-id*\ &gt;
</pre>
<p>Tags are hex-encoded by replacing every byte not matching the regex <b>[A-Za-z0-9@=.,_+-]</b> with <b>%nn</b> where nn is the two digit hex encoding. The message ID is a valid Xapian query, quoted using Xapian boolean term quoting rules: if the ID contains whitespace or a close paren or starts with a double quote, it must be enclosed in double quotes and double quotes inside the ID must be doubled. The astute reader will notice this is a special case of the batch input format for notmuch-tag; note that the single message-id query is mandatory for notmuch-restore.</p>
<dl> 
<dt><b>sup</b></dt> 
<dd>The <b>sup</b> dump file format is specifically chosen to be compatible with the format of files produced by <b>sup-dump(1) &lt;https://manpages.debian.org/sup-dump.1.html&gt;</b>. So if you've previously been using sup for mail, then the notmuch-restore command provides you a way to import all of your tags (or labels as sup calls them). Each line has the following form:</dd>
</dl> 
<pre>&lt;*message-id*\ &gt; **(** &lt;*tag*\ &gt; ... **)**
</pre>
<p>with zero or more tags are separated by spaces. Note that (malformed) message-ids may contain arbitrary non-null characters. Note also that tags with spaces will not be correctly restored with this format.</p>
<dl> 
<dt><b>--include=(config|properties|tags)</b></dt> 
<dd>Control what kind of metadata is included in the output.</dd>
</dl> <dl> 
<dt><b>config</b></dt> 
<dd>Output configuration data stored in the database. Each line starts with &quot;#@ &quot;, followed by a space separated key-value pair. Both key and value are hex encoded if needed.</dd> 
<dt><b>properties</b></dt> 
<dd>Output per-message (key,value) metadata. Each line starts with &quot;#= &quot;, followed by a message id, and a space separated list of key=value pairs. Ids, keys and values are hex encoded if needed. See notmuch-properties for more details.</dd> 
<dt><b>tags</b></dt> 
<dd>Output per-message boolean metadata, namely tags. See <i>format</i> above for description of the output.</dd>
</dl>
<p>The default is to include all available types of data. The option can be specified multiple times to select some subset. As of version 3 of the dump format, there is a header line of the following form:</p> 
<pre>#notmuch-dump &lt;*format*&gt;:&lt;*version*&gt; &lt;*included*&gt;
</pre>
<p>where &lt;<i>included</i>&gt; is a comma separated list of the above options.</p><dl> 
<dt><b>--output=&lt;filename&gt;</b></dt> 
<dd>Write output to given file instead of stdout.</dd>
</dl><h2>SEE ALSO</h2>
<p>notmuch, notmuch-config, notmuch-count, notmuch-hooks, notmuch-insert, notmuch-new, notmuch-properties, notmuch-reply, notmuch-restore, notmuch-search, notmuch-search-terms, notmuch-show, notmuch-tag</p> <h2>Author</h2>
<p>Carl Worth and many others</p> <h2>Copyright</h2>
<p>2009-2026, Carl Worth and many others</p>
