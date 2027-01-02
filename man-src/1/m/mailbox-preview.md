---
title: "mailbox-preview(1)"
name: "mailbox-preview"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mailbox-preview/"
description: "mailbox-preview – list new email messages in an IMAP or local mailbox"
---

<p>mailbox-preview – list new email messages in an IMAP or local mailbox</p> <h2>SYNOPSIS</h2>
<pre><code>mailbox-preview [[server][:mailbox]] [ --option ... ]
mailbox-preview mail_spool_file_name [ --option ... ]
mailbox-preview [[server][:mailbox]] --check oldsize [ --option ... ]
mailbox-preview mail_spool_file_name --check oldsize [ --option ... ]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>mailbox-preview</b> program peeks at an IMAP mailbox and uses <b><a href="/docs/linux/man/1-scan/">scan</a></b>(1) to display a summary, one line per new message. It also supports local mailboxes: Maildir directories, MH folders, mbox files and MMDF files. Use <b>mailbox-preview</b> stand-alone on the command line or as the back-end of a graphical, literate new-mail notification program such as <b>xlbiff</b>(1).</p>
<p>The first argument is an optional name of an IMAP server (default “imap”), optionally followed by a colon and a mailbox name (default “inbox”). You will need this argument unless the default name <i>imap</i> resolves on your network to the name of the IMAP server of your mail provider. It is likely that the default mailbox name <i>inbox</i> will work for you.</p>
<p>Your <i>~/.netrc</i> file is consulted for the login and password for the IMAP server. See the FILES section, below, for the format of this file.</p>
<p>If the first argument to <b>mailbox-preview</b> is instead the name of a file under a top-level directory that exists, it is treated as the name of a local mail drop, and that file is used instead of doing IMAP.</p>
<p>With <b>--check</b>, the program conforms to the <i>checkCommand</i> protocol of <b>xlbiff</b>(1). The output is the new mailbox size to pass next time as the argument to <b>--check</b>. (The contents of the mailbox are not output.) The exit value of the program describes how the mailbox size has changed, as documented under the <b>-checkCommand</b> option in <b>xlbiff</b>(1).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--check</b> <i>old_size</i></dt> 
<dd>Check for mailbox change instead of scanning; see the description above and <b>xlbiff</b>(1).</dd> 
<dt><b>--width</b> <i>N</i></dt> 
<dd>Width in characters to pass to <i>scan</i>; default is $COLUMNS (from the environment).</dd> 
<dt><b>--max-messages</b> <i>N</i></dt> 
<dd>Display only the last <i>N</i> (default 20) new messages; 0 to display all.</dd> 
<dt><b>--form</b> <i>file</i></dt> 
<dd>Format file for <b>scan</b>; see <b><a href="/docs/linux/man/5-mh-format/">mh-format</a></b>(5). Default is <i>xlbiff.form</i></dd> 
<dt><b>--scanproc</b> <i>program</i></dt> 
<dd>Filename of the program to pipe the messages through; default <i>/usr/bin/mh/scan</i>. If set explicitly to an empty string, the messages will be output raw (which is probably useful only for debugging).</dd> 
<dt><b>--quiet</b></dt> 
<dd>Do not output the messages. This option is probably useful only for debugging.</dd> 
<dt><b>--client-preview</b></dt> 
<dd>Do not request a short message preview from the IMAP server and instead create our own short form of the message. Use this option if you don't like the preview the IMAP server generates. It has no effect unless the IMAP server advertises a preview capability.</dd> 
<dt><b>--imap-debug</b> <i>level</i></dt> 
<dd>Set the <i>imaplib</i> debug level; level 4 displays the IMAP protocol messages, level 5 also displays IMAP literal strings.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>~/.netrc</i></dt> 
<dd>Login information for your mail provider's IMAP server. If the IMAP server requires a password, supply it on a <i>machine</i> line matching the IMAP server name, for example</dd>
</dl> <pre>machine <i>server_name</i> login <i>account_name</i> password <i>your_pw</i>
</pre> <dl> 
 
<dd>If “login <i>account_name</i>” is omitted, <i>account_name</i> defaults to your user name.</dd>
</dl> <h2>BUG REPORTS</h2>
<p>When reporting interoperability problems with an IMAP server, include the output of</p>
 <pre>mailbox-preview <i>srvr</i> --imap-debug=4 --quiet 2&gt;&amp;1 | grep -v &quot; LOGIN &quot;
</pre> <h2>EXAMPLE</h2>
<p>Example command lines:</p>
 <pre>mailbox-preview imap.example.com
mailbox-preview imap.example.com --check 12
</pre> <h2>AUTHOR</h2>
<p>Stephen Gildea, November 2021</p> <h2>SEE ALSO</h2>
<p><b>xlbiff</b>(1), <b><a href="/docs/linux/man/1-scan/">scan</a></b>(1)</p>
