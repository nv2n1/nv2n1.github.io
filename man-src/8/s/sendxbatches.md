---
title: "sendxbatches(8)"
name: "sendxbatches"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sendxbatches/"
description: "innxbatch, sendxbatches – Send xbatched Usenet articles to a remote NNTP server"
---

<p>innxbatch, sendxbatches – Send xbatched Usenet articles to a remote NNTP server</p> <h2>SYNOPSIS</h2>
<p>innxbatch [-Dv] [-t timeout] [-T timeout] host file [file ...]</p><p>innxbatch -i [-Dv] [-t timeout] [-T timeout] host</p><p>sendxbatches sitename host file [file ...]</p><h2>DESCRIPTION</h2>
<p><b>innxbatch</b> connects to port 119 of the NNTP server at the specified <i>host</i>, and sends it the specified xbatch files, using the XBATCH extension to the NNTP protocol. These files are specified either from the command line or from standard input if <b>i</b> is used.</p>
<p>Each file is removed after it has been successfully transferred.</p>
<p>If a communication error such as a <a href="/docs/linux/man/2-write/">write</a>(2) failure, or an unexpected reply from the remote server occurs, <b>innxbatch</b> will stop sending and leave all remaining files untouched for later retry.</p>
<p>If authentication credentials are present for the remote server in the <i>passwd.nntp</i> file in <i>pathetc</i>, then <b>innxbatch</b> will use them to authenticate.</p>
<p><b>innxbatch</b> does not use itself any file locking. At worst, a batch could be transmitted twice in parallel by two independent invocations of <b>innxbatch</b>. To prevent this, it should be invoked by a script run out of <a href="/docs/linux/man/8-cron/">cron</a>(8) that uses shlock(8) to lock the host name, followed by a &quot;ctlinnd flush&quot; command to flush the batch file. <b>sendxbatches</b> is such a wrapper around <b>innxbatch</b>. It will ensure only one instance is run, flush <i>sitename</i> (as used in the <i>newsfeeds</i> entry) and send to <i>host</i> the files given as arguments.</p>
<p>As the XBATCH extension is not a standardized NNTP command, some news servers do not recognize it. Moreover, to accept batches from remote peers via XBATCH, you have to explicitly enable the capability with the <i>xbatch</i> setting in <i>incoming.conf</i>. Instead of using <b>innxbatch</b>, you may consider <b>innfeed</b>, or if that is not possible, <b>nntpsend</b>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-D</b></dt> 
<dd>Prints debugging information on standard error. This will show the protocol transactions between <b>innxbatch</b> and the NNTP server on the remote host.</dd> 
<dt><b>-i</b></dt> 
<dd>Reads batch file names from standard input. For each successfully transmitted batch, an &quot;OK&quot; is printed on stdout to indicate that another file name is expected.</dd> 
<dt><b>-t</b> <i>timeout</i></dt> 
<dd>Specifies a timeout in seconds on how long to try to make the connection. Otherwise, <b>innxbatch</b> normally blocks until the connection is made.</dd> 
<dt><b>-T</b> <i>timeout</i></dt> 
<dd>Specifies the total amount of time in seconds that should be allowed for article transfers. <p>The default is to wait until an I/O error occurs, or all the articles have been transferred. If this flag is used, the time is checked just before each article is started; it will not abort a transfer that is in progress.</p> </dd> 
<dt><b>-v</b></dt> 
<dd>Upon exit, <b>innxbatch</b> reports transfer and CPU usage statistics via <a href="/docs/linux/man/3-syslog/">syslog</a>(3). If this flag is used, they will also be printed on the standard output.</dd>
</dl> <h2>EXAMPLES</h2>
<p>A sample <i>newsfeeds</i> entry to produce appropriate xbatch files is:</p>

<pre>    nase\
        :*\
        :Tc,Wnb\
        :&lt;pathbin&gt;/batcher -p &quot;(&lt;$COMPRESS in &lt;pathlib&gt;/innshellvars&gt;\
            &gt; &lt;pathoutgoing&gt;/nase.\$\$)&quot; nase.do.main
</pre>
<p>A sample script to invoke <a href="/docs/linux/man/8-innxbatch/">innxbatch</a>(8) is:</p>

<pre>    #! /bin/sh
    #  Send xbatches for a site, wrapped around innxbatch.
    if [ $# -lt 3 ]
    then
        echo &quot;usage: $0 &lt;sitename&gt; &lt;hostname&gt; &lt;xbatch file name&gt; ...&quot;
        exit 1
    fi
    . &lt;pathlib&gt;/innshellvars
    site=&quot;$1&quot;; host=&quot;$2&quot;; shift; shift
    ctlinnd flush &quot;$site&quot; \
    &amp;&amp; sleep 5 \
    &amp;&amp; exec ${NEWSBIN}/innxbatch -v -D &quot;$host&quot; $*
</pre>
<p>You can use <b>sendxbatches</b>, already shipped with INN, doing locking. An example of call is:</p>

<pre>    sendxbatches nase remote.news.server.name &lt;pathoutgoing&gt;/nase*
</pre> <h2>HISTORY</h2>
<p>Written by Stefan Petri &lt;petri@ibr.cs.tu-bs.de&gt;, modelled after <b>innxmit</b> and the XBATCH patch for the NNTP reference implementation. Examples from Karsten Leipold &lt;poldi@dfn.de&gt;. Rewritten into POD by Julien Elie.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-ctlinnd/">ctlinnd</a>(8), <a href="/docs/linux/man/5-incoming-conf/">incoming.conf</a>(5), <a href="/docs/linux/man/8-innxmit/">innxmit</a>(8), <a href="/docs/linux/man/5-newsfeeds/">newsfeeds</a>(5), <a href="/docs/linux/man/8-nntpsend/">nntpsend</a>(8), <a href="/docs/linux/man/5-passwd-nntp/">passwd.nntp</a>(5), shlock(8).</p>
