---
title: "notmuch-search(1)"
name: "notmuch-search"
section: "1"
letter: "n"
url: "/docs/linux/man/1-notmuch-search/"
description: "notmuch-search – search for messages matching the given search terms"
---

<p>notmuch-search – search for messages matching the given search terms</p> <h2>SYNOPSIS</h2>
<pre><code>notmuch search [option ...] &lt;search-term&gt; ...</code></pre><h2>DESCRIPTION</h2>
<p>Search for messages matching the given search terms, and display as results the threads containing the matched messages.</p>
<p>The output consists of one line per thread, giving a thread ID, the date of the newest (or oldest, depending on the sort option) matched message in the thread, the number of matched messages and total messages in the thread, the names of all participants in the thread, and the subject of the newest (or oldest) message.</p>
<p>See notmuch-search-terms for details of the supported syntax for &lt;search-terms&gt;.</p>
<p>Supported options for <b>search</b> include</p> <dl> 
<dt><b>--format=(json|sexp|text|text0)</b></dt> 
<dd>Presents the results in either JSON, S-Expressions, newline character separated plain-text (default), or null character separated plain-text (compatible with <b><a href="/docs/linux/man/1-xargs/">xargs</a>(1) &lt;https://manpages.debian.org/xargs.1.html&gt;</b> -0 option where available).</dd>
</dl><dl> 
<dt><b>--format-version=N</b></dt> 
<dd>Use the specified structured output format version. This is intended for programs that invoke notmuch internally. If omitted, the latest supported version will be used.</dd>
</dl><dl> 
<dt><b>--output=(summary|threads|messages|files|tags)</b></dt> 

</dl> <dl> 
<dt><b>summary (default)</b></dt> 
<dd>Output a summary of each thread with any message matching the search terms. The summary includes the thread ID, date, the number of messages in the thread (both the number matched and the total number), the authors of the thread and the subject. In the case where a thread contains multiple files for some messages, the total number of files is printed in parentheses (see below for an example).</dd> 
<dt><b>threads</b></dt> 
<dd>Output the thread IDs of all threads with any message matching the search terms, either one per line (<b>--format=text</b>), separated by null characters (<b>--format=text0</b>), as a JSON array (<b>--format=json</b>), or an S-Expression list (<b>--format=sexp</b>).</dd> 
<dt><b>messages</b></dt> 
<dd>Output the message IDs of all messages matching the search terms, either one per line (<b>--format=text</b>), separated by null characters (<b>--format=text0</b>), as a JSON array (<b>--format=json</b>), or as an S-Expression list (<b>--format=sexp</b>).</dd> 
<dt><b>files</b></dt> 
<dd>Output the filenames of all messages matching the search terms, either one per line (<b>--format=text</b>), separated by null characters (<b>--format=text0</b>), as a JSON array (<b>--format=json</b>), or as an S-Expression list (<b>--format=sexp</b>). <p>Note that each message may have multiple filenames associated with it. All of them are included in the output (unless limited with the <b>--duplicate=N</b> option). This may be particularly confusing for <b>folder:</b> or <b>path:</b> searches in a specified directory, as the messages may have duplicates in other directories that are included in the output, although these files alone would not match the search.</p> </dd> 
<dt><b>tags</b></dt> 
<dd>Output all tags that appear on any message matching the search terms, either one per line (<b>--format=text</b>), separated by null characters (<b>--format=text0</b>), as a JSON array (<b>--format=json</b>), or as an S-Expression list (<b>--format=sexp</b>).</dd>
</dl>
<dl> 
<dt><b>--sort=(newest-first|oldest-first)</b></dt> 
<dd>This option can be used to present results in either chronological order (<b>oldest-first</b>) or reverse chronological order (<b>newest-first</b>). <p>Note: The thread order will be distinct between these two options (beyond being simply reversed). When sorting by <b>oldest-first</b> the threads will be sorted by the oldest message in each thread, but when sorting by <b>newest-first</b> the threads will be sorted by the newest message in each thread.</p> <p>By default, results will be displayed in reverse chronological order, (that is, the newest results will be displayed first).</p> </dd>
</dl><dl> 
<dt><b>--offset=[-]N</b></dt> 
<dd>Skip displaying the first N results. With the leading '-', start at the Nth result from the end.</dd>
</dl><dl> 
<dt><b>--limit=N</b></dt> 
<dd>Limit the number of displayed results to N.</dd>
</dl><dl> 
<dt><b>--exclude=(true|false|all|flag)</b></dt> 
<dd>A message is called &quot;excluded&quot; if it matches at least one tag in search.exclude_tags that does not appear explicitly in the search terms. This option specifies whether to omit excluded messages in the search process.</dd>
</dl> <dl> 
<dt><b>true (default)</b></dt> 
<dd>Prevent excluded messages from matching the search terms.</dd> 
<dt><b>all</b></dt> 
<dd>Additionally prevent excluded messages from appearing in displayed results, in effect behaving as though the excluded messages do not exist.</dd> 
<dt><b>false</b></dt> 
<dd>Allow excluded messages to match search terms and appear in displayed results. Excluded messages are still marked in the relevant outputs.</dd> 
<dt><b>flag</b></dt> 
<dd>Only has an effect when <b>--output=summary</b>. The output is almost identical to <b>false</b>, but the &quot;match count&quot; is the number of matching non-excluded messages in the thread, rather than the number of matching messages.</dd>
</dl>
<dl> 
<dt><b>--duplicate=N</b></dt> 
<dd>For <b>--output=files</b>, output the Nth filename associated with each message matching the query (N is 1-based). If N is greater than the number of files associated with the message, don't print anything. <p>For <b>--output=messages</b>, only output message IDs of messages matching the search terms that have at least N filenames associated with them.</p> <p>Note that this option is orthogonal with the <b>folder:</b> search prefix. The prefix matches messages based on filenames. This option filters filenames of the matching messages.</p> </dd>
</dl><h2>EXAMPLE</h2>
<p>The following shows an example of the summary output format, with one message having multiple filenames.</p> 
<pre>% notmuch search date:today.. and tag:bad-news
thread:0000000000063c10 Today [1/1] Some Persun; To the bone (bad-news inbox unread)
thread:0000000000063c25 Today [1/1(2)] Ann Other; Bears (bad-news inbox unread)
thread:0000000000063c00 Today [1/1] A Thurd; Bites, stings, sad feelings (bad-news unread)
</pre>
<h2>EXIT STATUS</h2>
<p>This command supports the following special exit status codes</p> <dl> 
<dt><b><b>20</b></b></dt> 
<dd>The requested format version is too old.</dd> 
<dt><b><b>21</b></b></dt> 
<dd>The requested format version is too new.</dd>
</dl><h2>SEE ALSO</h2>
<p>notmuch, notmuch-address notmuch-config, notmuch-count, notmuch-dump, notmuch-hooks, notmuch-insert, notmuch-new, notmuch-reply, notmuch-restore, notmuch-search-terms, notmuch-show, notmuch-tag</p> <h2>Author</h2>
<p>Carl Worth and many others</p> <h2>Copyright</h2>
<p>2009-2026, Carl Worth and many others</p>
