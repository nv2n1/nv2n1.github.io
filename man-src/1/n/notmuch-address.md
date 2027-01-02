---
title: "notmuch-address(1)"
name: "notmuch-address"
section: "1"
letter: "n"
url: "/docs/linux/man/1-notmuch-address/"
description: "notmuch-address – output addresses from matching messages"
---

<p>notmuch-address – output addresses from matching messages</p> <h2>SYNOPSIS</h2>
<pre><code>notmuch address [option ...] &lt;search-term&gt; ...</code></pre><h2>DESCRIPTION</h2>
<p>Search for messages matching the given search terms, and display the addresses from them. Duplicate addresses are filtered out.</p>
<p>See notmuch-search-terms for details of the supported syntax for &lt;search-terms&gt;.</p>
<p>Supported options for <b>address</b> include</p> <dl> 
<dt><b>--format=(json|sexp|text|text0)</b></dt> 
<dd>Presents the results in either JSON, S-Expressions, newline character separated plain-text (default), or null character separated plain-text (compatible with <b><a href="/docs/linux/man/1-xargs/">xargs</a>(1) &lt;https://manpages.debian.org/xargs.1.html&gt;</b> -0 option where available).</dd>
</dl><dl> 
<dt><b>--format-version=N</b></dt> 
<dd>Use the specified structured output format version. This is intended for programs that invoke notmuch internally. If omitted, the latest supported version will be used.</dd>
</dl><dl> 
<dt><b>--output=(sender|recipients|count|address)</b></dt> 
<dd>Controls which information appears in the output. This option can be given multiple times to combine different outputs. When neither <b>--output=sender</b> nor <b>--output=recipients</b> is given, <b>--output=sender</b> is implied.</dd>
</dl> <dl> 
<dt><b>sender</b></dt> 
<dd>Output all addresses from the <i>From</i> header. <p>Note: Searching for <b>sender</b> should be much faster than searching for <b>recipients</b>, because sender addresses are cached directly in the database whereas other addresses need to be fetched from message files.</p> </dd> 
<dt><b>recipients</b></dt> 
<dd>Output all addresses from the <i>To</i>, <i>Cc</i> and <i>Bcc</i> headers.</dd> 
<dt><b>count</b></dt> 
<dd>Print the count of how many times was the address encountered during search. <p>Note: With this option, addresses are printed only after the whole search is finished. This may take long time.</p> </dd> 
<dt><b>address</b></dt> 
<dd>Output only the email addresses instead of the full mailboxes with names and email addresses. This option has no effect on the JSON or S-Expression output formats.</dd>
</dl>
<dl> 
<dt><b>--deduplicate=(no|mailbox|address)</b></dt> 
<dd>Control the deduplication of results.</dd>
</dl> <dl> 
<dt><b>no</b></dt> 
<dd>Output all occurrences of addresses in the matching messages. This is not applicable with <b>--output=count</b>.</dd> 
<dt><b>mailbox</b></dt> 
<dd>Deduplicate addresses based on the full, case sensitive name and email address, or mailbox. This is effectively the same as piping the <b>--deduplicate=no</b> output to <b>sort | uniq</b>, except for the order of results. This is the default.</dd> 
<dt><b>address</b></dt> 
<dd>Deduplicate addresses based on the case insensitive address part of the mailbox. Of all the variants (with different name or case), print the one occurring most frequently among the matching messages. If <b>--output=count</b> is specified, include all variants in the count.</dd>
</dl>
<dl> 
<dt><b>--sort=(newest-first|oldest-first)</b></dt> 
<dd>This option can be used to present results in either chronological order (<b>oldest-first</b>) or reverse chronological order (<b>newest-first</b>). <p>By default, results will be displayed in reverse chronological order, (that is, the newest results will be displayed first).</p> <p>However, if either <b>--output=count</b> or <b>--deduplicate=address</b> is specified, this option is ignored and the order of the results is unspecified.</p> </dd>
</dl><dl> 
<dt><b>--exclude=(true|false)</b></dt> 
<dd>A message is called &quot;excluded&quot; if it matches at least one tag in search.exclude_tags that does not appear explicitly in the search terms. This option specifies whether to omit excluded messages in the search process. <p>The default value, <b>true</b>, prevents excluded messages from matching the search terms.</p> <p><b>false</b> allows excluded messages to match search terms and appear in displayed results.</p> </dd>
</dl><h2>EXIT STATUS</h2>
<p>This command supports the following special exit status codes</p> <dl> 
<dt><b><b>20</b></b></dt> 
<dd>The requested format version is too old.</dd> 
<dt><b><b>21</b></b></dt> 
<dd>The requested format version is too new.</dd>
</dl><h2>SEE ALSO</h2>
<p>notmuch, notmuch-config, notmuch-count, notmuch-dump, notmuch-hooks, notmuch-insert, notmuch-new, notmuch-reply, notmuch-restore, notmuch-search, notmuch-search-terms, notmuch-show, notmuch-tag</p> <h2>Author</h2>
<p>Carl Worth and many others</p> <h2>Copyright</h2>
<p>2009-2026, Carl Worth and many others</p>
