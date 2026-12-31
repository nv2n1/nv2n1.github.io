---

title: "rnews(1)"
name: "rnews"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rnews/"
description: "rnews – Inject individual articles and UUCP batches"
---

<p>rnews – Inject individual articles and UUCP batches</p> <h2>SYNOPSIS</h2>
<pre><code>rnews [-abdNUv] [-h host] [-P port] [-rS server] [file]</code></pre><h2>DESCRIPTION</h2>
<p><b>rnews</b> injects either individual articles or UUCP-style article batches into a local or remote news server. It submits articles via IHAVE and is suitable for injecting articles received from other sources; local postings should generally use <a href="/docs/linux/man/1-inews/">inews</a>(1) instead. It is also used to process spooled messages created by, for example, <b>nnrpd</b> while <b>innd</b> is not available.</p>
<p>If authentication credentials are present for the remote server in the <i>passwd.nntp</i> file in <i>pathetc</i>, then <b>rnews</b> will use them to authenticate.</p>
<p>The message is read from <i>file</i> if given, spooled files (with the <b>-U</b> flag) or standard input if no file is given. Articles are sent to the server given in the <b>-r</b> or <b>-S</b> command line options if given, otherwise to the server set via <i>nnrpdposthost</i> in <i>inn.conf</i>, otherwise to the local server at &quot;127.0.0.1&quot;, and finally to the server set via <i>server</i> in <i>inn.conf</i>.</p>
<p>When sent over UUCP, Usenet articles are typically collected in a single batch to reduce the UUCP overhead. Batches can also be compressed to reduce communication time. If the input to <b>rnews</b> does not begin with the characters &quot;#!&quot;, it is taken to be a single news article; otherwise, the first line of the input is interpreted as a batch command.</p>
<p>If the batch command is:</p>

<pre>    #! rnews &lt;number&gt;
</pre>
<p>then the next &lt;number&gt; bytes (starting with the next line) are read as a news article. After that article is processed, the next line is again treated as a batch command.</p>
<p>If the command is:</p>

<pre>    #! cunbatch
</pre>
<p>then the rest of the input is fed to &quot;gzip -d&quot; to uncompress it, and then the resulting uncompressed output is re-read as if it were the original input to <b>rnews</b>. A compressed batch should therefore start with this line and contain a batch of articles separated by &quot;#! rnews&quot; lines and then compressed with <a href="/docs/linux/man/1-compress/">compress</a>(1). (Batches compressed with <a href="/docs/linux/man/1-gzip/">gzip</a>(1) should instead use &quot;gunbatch&quot; as the batch command; INN just uses <b>gzip</b> rather than <b>compress</b> because it can handle <b>compress</b>-style compression but is more widely available, due to old patent issues, than <b>compress</b>.)</p>
<p>Otherwise, if the command is any other word and the <b>-a</b> flag is not given, <b>rnews</b> will try to execute a program with that name, looking for it in the directory <i>pathbin</i>/rnews.libexec. The rest of the batch will be fed to that program's standard input, and the standard output from the program will be treated as if it were the original input to <b>rnews</b>. INN comes with three such standard batch processors:</p>
<dl> 
<dt><b>bunbatch</b></dt> 
<dd>It invokes <b>bzip2</b> and should be used for batches compressed with <b>bzip2</b>.</dd> 
<dt><b>c7unbatch</b></dt> 
<dd>It undoes an ASCII encoding to recover the original binary compressed stream and then decompresses it as explained above.</dd> 
<dt><b>gunbatch</b></dt> 
<dd>It invokes <b>gzip</b> and should be used for batches compressed with <b>gzip</b>.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b></dt> 
<dd>By default, <b>rnews</b> looks for additional unpackers in the <i>rnews.libexec</i> sub-directory of <i>pathbin</i> (as set in <i>inn.conf</i>). If <b>-a</b> is given, no additional batch processor will be used; only &quot;rnews&quot; and &quot;cunbatch&quot; will be recognized as valid batch commands.</dd> 
<dt><b>-b</b></dt> 
<dd>By default, <b>rnews</b> will log and discard any articles that are rejected by the server or cannot be parsed by <b>rnews</b> for some reason (such as a missing header field). If <b>-b</b> is given, rejected articles will also be backed up in the <i>bad</i> sub-directory of <i>pathincoming</i> (as set in <i>inn.conf</i>).</dd> 
<dt><b>-d</b></dt> 
<dd>If <b>-d</b> is given, <b>rnews</b> will log via syslog the message-ID and the Path header field body of each article rejected as a duplicate by the server.</dd> 
<dt><b>-h</b> <i>host</i></dt> 
<dd>If <b>-h</b> is given, <b>rnews</b> will log the message ID and <i>host</i> via syslog for each article that it offers to the server. This is used in conjunction with a UUCP feed to get a log of the messages received via that feed. This will also be done if the environment variable UU_MACHINE is set, but will only be done if <i>host</i> is not an empty string. (You can therefore turn off logging even if UU_MACHINE will be set by passing the flag &quot;-h ''&quot; to <b>rnews</b>.)</dd> 
<dt><b>-N</b></dt> 
<dd>Normally, if unpacking the input batch fails, it is re-spooled to <i>pathincoming</i> for another attempt later. If the <b>-N</b> flag is given, no such re-spooling is done and <b>rnews</b> will instead exit with status 9 if unpacking fails.</dd> 
<dt><b>-P</b> <i>port</i></dt> 
<dd>Use <i>port</i> as the server port to connect to rather than <i>nnrpdpostport</i> (as set in <i>inn.conf</i>). Note that this value is only used if <b>rnews</b> does not connect to the local server (in other words, when <b>-r</b> or <b>-S</b> is given or <i>nnrpdposthost</i> is set).</dd> 
<dt><b>-r</b> <i>server</i>, <b>-S</b> <i>server</i></dt> 
<dd><b>-r</b> and <b>-S</b> are synonymous. If either is given, articles will be sent to <i>server</i> rather than using the local server, overriding also the setting of <i>nnrpdposthost</i> in <i>inn.conf</i>.</dd> 
<dt><b>-U</b></dt> 
<dd>If the server is not available, both <b>rnews</b> and <b>nnrpd</b> will spool posts to new files in the <i>pathincoming</i> directory (as specified in <i>inn.conf</i>). When <b>rnews</b> is invoked with the <b>-U</b> option, it scans that directory and processes all spooled messages found there whose filenames do not begin with &quot;.&quot;, attempting to send them to the server again. It's a good idea to run this periodically out of cron to pick up any articles spooled due to temporary server unavailability.</dd> 
<dt><b>-v</b></dt> 
<dd>Enable verbose mode, with more traces, notably logging the reason why articles are rejected by the server.</dd>
</dl> <h2>BUGS</h2>
<p><b>rnews</b> cannot process articles that have embedded null characters in them. (Neither can the rest of INN at present.)</p> <h2>HISTORY</h2>
<p>Written by Rich $alz &lt;rsalz@uunet.uu.net&gt; for InterNetNews. Rewritten in POD by Russ Allbery &lt;eagle@eyrie.org&gt;.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-bzip2/">bzip2</a>(1), <a href="/docs/linux/man/1-compress/">compress</a>(1), <a href="/docs/linux/man/1-gzip/">gzip</a>(1), <a href="/docs/linux/man/1-inews/">inews</a>(1), <a href="/docs/linux/man/5-inn-conf/">inn.conf</a>(5), <a href="/docs/linux/man/8-innd/">innd</a>(8), <a href="/docs/linux/man/8-nnrpd/">nnrpd</a>(8), <a href="/docs/linux/man/5-passwd-nntp/">passwd.nntp</a>(5).</p>
