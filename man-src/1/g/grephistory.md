---

title: "grephistory(1)"
name: "grephistory"
section: "1"
letter: "g"
url: "/docs/linux/man/1-grephistory/"
description: "grephistory – Query the INN history database"
---

<p>grephistory – Query the INN history database</p> <h2>SYNOPSIS</h2>
<pre><code>grephistory [-eilnqsv] [-f db] [message-id]</code></pre><h2>DESCRIPTION</h2>
<p><b>grephistory</b> queries the INN history database for information about the specified message-ID. If no flags are given, the program prints the storage API token of the corresponding article, or &quot;/dev/null&quot; if the article is listed in the history database but not stored on the server. If the message-ID cannot be found in the database, <b>grephistory</b> will print &quot;grephistory: not found&quot; and exit with a non-zero status.</p>
<p>Be sure to escape any special characters in the message ID from the shell. Single quotes are recommended for this purpose since many message-IDs contain dollar signs.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-e</b></dt> 
<dd>Only print the storage token if the article is stored on the system. (In other words, suppress the &quot;/dev/null&quot; or &quot;not found&quot; output for missing or remembered articles.)</dd> 
<dt><b>-f</b> <i>db</i></dt> 
<dd>Query the history database <i>db</i> rather than the default history database.</dd> 
<dt><b>-i</b></dt> 
<dd>Rather than expecting a message-ID on the command line, <b>grephistory</b> will read a list of message-IDs on standard input, one per line. Leading and trailing whitespace is ignored, as are any malformed lines. It will print on standard output those message-IDs which are not found in the history database. This is used when processing &quot;ihave&quot; control messages.</dd> 
<dt><b>-l</b></dt> 
<dd>Display the entire line from the history database, rather than just the storage API token. If the message-ID is present in the history database but has no storage API token, <b>grephistory</b> does not print anything.</dd> 
<dt><b>-n</b></dt> 
<dd>If the message-ID is present in the history database but has no storage API token, print &quot;/dev/null&quot; and exit successfully. This can happen if an article has been cancelled or expired, but history information has still been retained. This is the default behavior.</dd> 
<dt><b>-q</b></dt> 
<dd>Don't print any message, but still exit with the appropriate status.</dd> 
<dt><b>-s</b></dt> 
<dd>Rather than expecting a message-ID on the command line, <b>grephistory</b> will read a list of message-IDs on standard input, one per line. Leading and trailing whitespace is ignored, as are any malformed lines. It will print on standard output the storage API tokens for any articles that are still available, one per line. This flag is used when processing &quot;sendme&quot; control messages.</dd> 
<dt><b>-v</b></dt> 
<dd>Print out the hash of the message-ID for diagnostic purposes, as well as any other requested information. This flag is not useful with <b>-i</b> or <b>-s</b>.</dd>
</dl> <h2>EXAMPLES</h2>
<p>In case the requested article is not listed in the history database:</p>

<pre>    % grephistory '&lt;unknown.article@news.example.com&gt;'
    grephistory: not found
    % grephistory -v '&lt;unknown.article@news.example.com&gt;'
    grephistory: not found (hash is 501C66C22932BA91131186D7218201EB)
</pre>
<p>In case the requested article is listed in the history database but not stored on the server:</p>

<pre>    % grephistory '&lt;remembered.article@news.example.com&gt;'
    /dev/null
</pre>
<p>In case the requested article is stored on the server:</p>

<pre>    % grephistory '&lt;87fxeaay1z.fsf@windlord.stanford.edu&gt;'
    @02014A2DD6231FCC00000000000000000000@
    % grephistory -l '&lt;87fxeaay1z.fsf@windlord.stanford.edu&gt;'
    [B6DDF69376E3CC199246CEC949B3ACAC]  1244517923~-~1244517912
      @02014A2DD6231FCC00000000000000000000@
</pre>
<p>With <b>sm</b>, we can retrieve the article, and get its posting date:</p>

<pre>    % grephistory '&lt;87fxeaay1z.fsf@windlord.stanford.edu&gt;' \
        | sm | grep Date
    Date: Mon, 08 Jun 2009 20:25:12 -0700
    % convdate -dc 1244517912
    Tue, 9 Jun 2009 03:25:12 -0000 (UTC)
</pre>
<p>It matches the number recorded in history as for its posting date.</p> <h2>HISTORY</h2>
<p>Written by Rich $alz &lt;rsalz@uunet.uu.net&gt; for InterNetNews. Rewritten in POD by Russ Allbery &lt;eagle@eyrie.org&gt;.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-history/">history</a>(5), <a href="/docs/linux/man/5-inn-conf/">inn.conf</a>(5), <a href="/docs/linux/man/8-sm/">sm</a>(8).</p>
