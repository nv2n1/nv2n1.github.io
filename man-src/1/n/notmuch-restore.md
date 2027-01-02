---
title: "notmuch-restore(1)"
name: "notmuch-restore"
section: "1"
letter: "n"
url: "/docs/linux/man/1-notmuch-restore/"
description: "notmuch-restore – restores the tags from the given file (see notmuch dump)"
---

<p>notmuch-restore – restores the tags from the given file (see notmuch dump)</p> <h2>SYNOPSIS</h2>
<pre><code>notmuch restore [--accumulate] [--format=(auto|batch-tag|sup)] [--input=&lt;filename&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>Restores the tags from the given file (see notmuch-dump).</p>
<p>The input is read from the given filename, if any, or from stdin.</p>
<p>Supported options for <b>restore</b> include</p> <dl> 
<dt><b>--accumulate</b></dt> 
<dd>The union of the existing and new tags is applied, instead of replacing each message's tags as they are read in from the dump file.</dd>
</dl><dl> 
<dt><b>--format=(sup|batch-tag|auto)</b></dt> 
<dd>Notmuch restore supports two plain text dump formats, with each line specifying a message-id and a set of tags. For details of the actual formats, see notmuch-dump.</dd>
</dl> <dl> 
<dt><b>sup</b></dt> 
<dd>The <b>sup</b> dump file format is specifically chosen to be compatible with the format of files produced by sup-dump. So if you've previously been using sup for mail, then the <b>notmuch restore</b> command provides you a way to import all of your tags (or labels as sup calls them).</dd> 
<dt><b>batch-tag</b></dt> 
<dd>The <b>batch-tag</b> dump format is intended to more robust against malformed message-ids and tags containing whitespace or non-<b><a href="/docs/linux/man/7-ascii/">ascii</a>(7)</b> characters. See notmuch-dump for details on this format. <p><b>notmuch restore</b> updates the maildir flags according to tag changes if the <b>maildir.synchronize_flags</b> configuration option is enabled. See notmuch-config for details.</p> </dd> 
<dt><b>auto</b></dt> 
<dd>This option (the default) tries to guess the format from the input. For correctly formed input in either supported format, this heuristic, based the fact that batch-tag format contains no parentheses, should be accurate.</dd>
</dl>
<dl> 
<dt><b>--include=(config|properties|tags)</b></dt> 
<dd>Control what kind of metadata is restored.</dd>
</dl> <dl> 
<dt><b>config</b></dt> 
<dd>Restore configuration data to the database. Each configuration line starts with &quot;#@ &quot;, followed by a space separated key-value pair. Both key and value are hex encoded if needed.</dd> 
<dt><b>properties</b></dt> 
<dd>Restore per-message (key,value) metadata. Each line starts with &quot;#= &quot;, followed by a message id, and a space separated list of key=value pairs. Ids, keys and values are hex encoded if needed. See notmuch-properties for more details.</dd> 
<dt><b>tags</b></dt> 
<dd>Restore per-message metadata, namely tags. See <i>format</i> above for more details.</dd>
</dl>
<p>The default is to restore all available types of data. The option can be specified multiple times to select some subset.</p><dl> 
<dt><b>--input=&lt;filename&gt;</b></dt> 
<dd>Read input from given file instead of stdin.</dd>
</dl><h2>GZIPPED INPUT</h2>
<p><b>notmuch restore</b> will detect if the input is compressed in <b><a href="/docs/linux/man/1-gzip/">gzip</a>(1) &lt;https://manpages.debian.org/gzip.1.html&gt;</b> format and automatically decompress it while reading. This detection does not depend on file naming and in particular works for standard input.</p> <h2>SEE ALSO</h2>
<p>notmuch, notmuch-config, notmuch-count, notmuch-dump, notmuch-hooks, notmuch-insert, notmuch-new, notmuch-properties, notmuch-reply, notmuch-search, notmuch-search-terms, notmuch-show, notmuch-tag</p> <h2>Author</h2>
<p>Carl Worth and many others</p> <h2>Copyright</h2>
<p>2009-2026, Carl Worth and many others</p>
