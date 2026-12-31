---
title: "innxmit(8)"
name: "innxmit"
section: "8"
letter: "i"
url: "/docs/linux/man/8-innxmit/"
description: "innxmit – Send Usenet articles to a remote NNTP server"
---

<p>innxmit – Send Usenet articles to a remote NNTP server</p> <h2>SYNOPSIS</h2>
<pre><code>innxmit [-acdHlprsv] [-P portnum] [-T seconds] [-t seconds] host file</code></pre><h2>DESCRIPTION</h2>
<p><b>innxmit</b> connects to the NNTP server at the specified <i>host</i> (validating itself via <i>passwd.nntp</i> if authentication credentials are present for the remote server in that file) and sends it the articles specified in the batch file named <i>file</i>. It is normally invoked by a script run out of <a href="/docs/linux/man/8-cron/">cron</a>(8) that uses <b>shlock</b> to lock the host name, followed by a <b>ctlinnd</b> command to flush the batch file. If <i>file</i> is not an absolute path name, it is taken relative to the directory specified by the <i>pathoutgoing</i> parameter in <i>inn.conf</i>. It is normally written by specifying the &quot;Wnm&quot; flags in the <i>newsfeeds</i> file. Each line in the batch file should be in one of the following formats:</p>

<pre>    article Message-ID
    article
</pre>
<p>The first field is either the storage API token of an article or the name of a file holding an article. If it is not an absolute pathname or a storage API token, it is taken to be a file name relative to <i>patharticles</i> in <i>inn.conf</i>. If the second field is not specified, the message-ID will be obtained by scanning the article. The two fields, if present, are separated by a space. If a communication error such as a <a href="/docs/linux/man/2-write/">write</a>(2) failure occurs, <b>innxmit</b> will stop sending and rewrite the batch file to contain the current article and any other unsent articles.</p>
<p>An alternative to <b>innxmit</b> can be <b>innduct</b>, mentioned in the <a href="/docs/linux/man/8-innfeed/">innfeed</a>(8) man page.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b></dt> 
<dd>If all articles were sent successfully, <b>innxmit</b> will remove the batch file; otherwise it will rewrite it to contain the list of unsent articles. If no articles were sent or rejected, the file is left untouched. This can cause the batch file to grow excessively large if many articles have been expired and there are communication problems. To always rewrite the batch file, use the <b>-a</b> flag.</dd> 
<dt><b>-c</b></dt> 
<dd>In streaming mode, a check of each message-ID is made to avoid sending articles already on the remote server. After a certain number of articles accepted in a row, <b>innxmit</b> will no longer send these queries, but will switch back to sending them upon receiving a reject (which may be for another reason than a duplicate, like for instance an unwanted newsgroup). <p>The <b>-c</b> flag will, if streaming mode is supported, result in always sending articles without checking. This results in slightly greater throughput and may be appropriate when it is known that the site could not already have the articles such as in the case of a &quot;leaf&quot; site.</p> </dd> 
<dt><b>-d</b></dt> 
<dd>Use the <b>-d</b> flag to print debugging information on standard error. This will show the protocol transactions between <b>innxmit</b> and the NNTP server on the remote host.</dd> 
<dt><b>-H</b></dt> 
<dd>If the <b>-H</b> flag is given, then only headers are sent to <i>host</i> for all articles except control messages. And the Bytes header field is also included even if it does not exist in the original article. The <b>-H</b> flag is useful for Diablo reader.</dd> 
<dt><b>-l</b></dt> 
<dd>The <b>-l</b> flag is used to turn on logging of reasons the remote gives for rejecting an article.</dd> 
<dt><b>-P</b> <i>portnum</i></dt> 
<dd>To specify a port number other than the default, use the <b>-P</b> flag.</dd> 
<dt><b>-p</b></dt> 
<dd>If the <b>-p</b> flag is given, then no connection is made and the batch file is purged of entries that refer to files that no longer exist. This implies the <b>-a</b> flag.</dd> 
<dt><b>-r</b></dt> 
<dd>If the remote server sends an unexpected reply code, <b>innxmit</b> will requeue the article and proceed. Use the <b>-r</b> flag if the article should not be requeued.</dd> 
<dt><b>-s</b></dt> 
<dd><b>innxmit</b> will attempt to negotiate a streaming mode extension of the NNTP protocol with the server at connect time. If successful, it will use a slightly different protocol that enhances throughput. If the server does not recognize the streaming mode negotiation, <b>innxmit</b> will revert to normal NNTP transfer mode. Use the <b>-s</b> flag to disable the attempt to negotiate the streaming mode extension.</dd> 
<dt><b>-T</b> <i>seconds</i></dt> 
<dd>To specify the total amount of time that should be allowed for article transfers, use the <b>-T</b> flag. The default is to wait until an I/O error occurs, or all the articles have been transferred. If the <b>-T</b> flag is used, the time is checked just before each article is started; it will not abort a transfer that is in progress.</dd> 
<dt><b>-t</b> <i>seconds</i></dt> 
<dd><b>innxmit</b> normally blocks until the connection is made. To specify a timeout on how long to try to make the connection, use the <b>-t</b> flag.</dd> 
<dt><b>-v</b></dt> 
<dd>Upon exit, <b>innxmit</b> reports transfer and CPU usage statistics via syslog. If the <b>-v</b> flag is used, they will also be printed on the standard output.</dd>
</dl> <h2>HISTORY</h2>
<p>Written by Rich $alz &lt;rsalz@uunet.uu.net&gt; for InterNetNews. Converted to POD by Julien Elie.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-ctlinnd/">ctlinnd</a>(8), <a href="/docs/linux/man/5-inn-conf/">inn.conf</a>(5), <a href="/docs/linux/man/8-innd/">innd</a>(8), <a href="/docs/linux/man/5-newsfeeds/">newsfeeds</a>(5), <a href="/docs/linux/man/5-passwd-nntp/">passwd.nntp</a>(5), shlock(8).</p>
