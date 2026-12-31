---
title: "sm(8)"
name: "sm"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sm/"
description: "sm – Command-line interface to the INN storage manager"
---

<p>sm – Command-line interface to the INN storage manager</p> <h2>SYNOPSIS</h2>
<pre><code>sm [-cdHiqRrSs] [token ...]</code></pre><h2>DESCRIPTION</h2>
<p>The INN storage manager is the subsystem that stores and keeps track of all of the articles and what storage backend they're in. All stored articles are assigned a storage API token. <b>sm</b> is a command-line interface to that storage manager, primarily used to retrieve articles by those tokens but also to perform other operations on the storage subsystem.</p>
<p><i>token</i> is the token of an article (the same thing that's returned by <b>grephistory</b> or stored in the <i>history</i> file). It looks something like:</p>

<pre>    @0502000005A4000000010000000000000000@
</pre>
<p>Any number of tokens can be given on the command-line for any function other than <b>-s</b>. If none are, <b>sm</b> normally reads tokens from standard input, one per line. The default operation is to retrieve and write to standard output the corresponding article for each token given.</p>
<p>If <b>-s</b> is given, <b>sm</b> instead stores the article given on standard input (in native format, unless <b>-R</b> is given, in which case wire format is expected) using the standard rules of the storage subsystem. If the article is stored successfully, the token of the article is printed to standard output. Please note that this does not make any attempt to write a history entry or any overview data, and is therefore only useful under very specific circumstances.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b></dt> 
<dd>Show a clear, decoded form of the storage API token. Each part of the token is explained, in a human-readable string. Amongst other elements, this command gives the path to where the corresponding article is supposed to be stored.</dd> 
<dt><b>-d</b>, <b>-r</b></dt> 
<dd>Rather than retrieving the specified article, remove the article. This will delete the article out of the news spool and it will not subsequently be retrievable by any part of INN. It's equivalent to &quot;ctlinnd cancel&quot; except it takes a storage API token instead of a message-ID. <p>When the <i>expiretombstone</i> setting in <i>inn.conf</i> is true, <b>sm -r</b> also appends the cancelled token to <i>cancels.tombstone</i> in <i>pathdb</i> so that a later <b>expire</b> run can drop the corresponding history entry without a per-article storage check. Append failures are logged but do not affect the cancellation itself. See <a href="/docs/linux/man/5-inn-conf/">inn.conf</a>(5) under <i>expiretombstone</i> for the full mechanism.</p> </dd> 
<dt><b>-H</b></dt> 
<dd>Retrieve only the headers of the article rather than the entire article. This option cannot be used with <b>-d</b>, <b>-r</b>, <b>-i</b>, or <b>-S</b>.</dd> 
<dt><b>-i</b></dt> 
<dd>Show the newsgroup name and article number associated with the token rather than the article itself. Note that for crossposted articles, only the first newsgroup and article number to which the article is associated will be returned.</dd> 
<dt><b>-q</b></dt> 
<dd>Suppress all error messages except usage errors.</dd> 
<dt><b>-R</b></dt> 
<dd>Display the raw article. This means that line endings won't be converted to native line endings and will be left as CRLF sequences; leading periods will still be escaped for sending over NNTP, and the article will end in a CRLF.CRLF sequence. <p>When used with <b>-s</b>, read articles in wire format.</p> </dd> 
<dt><b>-S</b></dt> 
<dd>Write the article to standard output in the format used by <b>rnews</b> spool files. Multiple articles can be written in this format, and the resulting output can be fed to <b>rnews</b> (on another system, for example) to inject those articles into INN. This option cannot be used with <b>-d</b>, <b>-r</b>, <b>-H</b>, <b>-i</b>, or <b>-R</b>.</dd> 
<dt><b>-s</b></dt> 
<dd>Store the article given on standard input using the normal storage rules for articles as configured in <a href="/docs/linux/man/5-storage-conf/">storage.conf</a>(5). Print the new token for the message to standard output if it is stored successfully. If this option is given, no other options except <b>-R</b> and possibly <b>-q</b> should be given. When <b>-R</b> is given, any number of articles in wire format are read on standard input and stored.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>If all operations were successful, <b>sm</b> exits with status 0. If an operation on any of the provided tokens fails, <b>sm</b> will exit with status 1, even if the operations on other tokens were successful. In other words, if twenty tokens are fed to &quot;sm -r&quot; on stdin, 19 articles were successfully removed, but the sixth article couldn't be found, <b>sm</b> will still exit with status 1.</p>
<p>This means that if you need to be sure whether a particular operation succeeded, you should run <b>sm</b> on one token at a time.</p> <h2>HISTORY</h2>
<p>Written by Katsuhiro Kondou &lt;kondou@nec.co.jp&gt; for InterNetNews. Rewritten in POD by Russ Allbery &lt;eagle@eyrie.org&gt;.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-ctlinnd/">ctlinnd</a>(8), <a href="/docs/linux/man/1-grephistory/">grephistory</a>(1), <a href="/docs/linux/man/5-history/">history</a>(5), <a href="/docs/linux/man/1-rnews/">rnews</a>(1), <a href="/docs/linux/man/5-storage-conf/">storage.conf</a>(5).</p>
