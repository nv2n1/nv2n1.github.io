---

title: "incm(1)"
name: "incm"
section: "1"
letter: "i"
url: "/docs/linux/man/1-incm/"
description: "incm – Incorporating new mails for Mew"
---

<p>incm – Incorporating new mails for Mew</p> <h2>SYNOPSIS</h2>
<pre><code>incm [options]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>incm</b> utility incorporates new mails from the mbox or the maildir to Mew's inbox folder.</p>
<p>The options are as follows:</p>
<dl> 
<dt><b>-a</b></dt> 
<dd>Retrieve all mails from maildir/{cur,new} for maildir.</dd> 
<dt><b>-b</b></dt> 
<dd>Backup mails. mbox: No truncate mbox file. maildir: To maildir/cur directory.</dd> 
<dt><b>-c</b></dt> 
<dd>Use the Content-Length: field, instead of the &quot;From &quot; line, as a mail separator for mbox.</dd> 
<dt><b>-d</b><i> path</i></dt> 
<dd>Path to mbox/maildir. If <i>path</i> is a file, mbox is assumed. If <i>path</i> is a directory, maildir is assumed.</dd> 
<dt><b>-m</b><i> path</i></dt> 
<dd>The same as the <b>-d</b> option.</dd> 
<dt><b>-s</b></dt> 
<dd>Read one mail from stdin instead of mbox/maildir.</dd> 
<dt><b>-i</b><i> inboxdir</i></dt> 
<dd>A path to the inbox directory.</dd> 
<dt><b>-u</b></dt> 
<dd>Don't touch &quot;.mew-mtime&quot;.</dd> 
<dt><b>-f</b></dt> 
<dd>Preserve Unix From (Envelope Sender) line in mbox case.</dd> 
<dt><b>-p</b><i> mode</i></dt> 
<dd>Specify file mode that creates in mbox case.</dd> 
<dt><b>-o</b></dt> 
<dd>Use the suffix when creating messages.</dd> 
<dt><b>-x</b><i> suffix</i></dt> 
<dd>Use this <i>suffix</i>.</dd> 
<dt><b>-h</b></dt> 
<dd>Display this help message.</dd> 
<dt><b>-v</b></dt> 
<dd>Display the version.</dd>
</dl> <h3>mbox</h3>
<p>For mbox, the mail separator is &quot;From &quot; in the beginning of lines. The <b>incm</b> utility does not convert &quot;&gt;From &quot; to &quot;From &quot; in the beginning of lines in the body. On Solaris, Content-Length: should be used with the <b>-c</b> option to tell the end of mail.</p>
<p>To lock mbox, a lock file(&quot;&lt;user&gt;.lock&quot;), flock() or lockf(), and open(O_EXLOCK) are used.</p> <h3>maildir</h3>
<p>For maildir, no lock and no separator are necessary.</p>
<p>Consider the following situation:</p>
<pre>        cur/{1,2}
        new/{3,4}</pre>
<p>Executing <b>incm</b> without the options results in:</p>
<pre>        cur/{1,2}
        new/{}
        to inbox: {3,4}</pre>
<p>Executing <b>incm</b> with the <b>-a</b> option results in:</p>
<pre>        cur/{}
        new/{}
        to inbox: {1,2,3,4}</pre>
<p>Executing <b>incm</b> with the <b>-b</b> option results in:</p>
<pre>        cur/{1,2,3,4}
        new/{}
        to inbox: {3,4}</pre>
<p>Executing <b>incm</b> with the <b>-a</b> option and the <b>-b</b> option results in:</p>
<pre>        cur/{1,2,3,4}
        new/{}
        to inbox: {1,2,3,4}</pre><p>So, if both options are specified, messages are retrieved multiple times.</p>
