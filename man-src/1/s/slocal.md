---

title: "slocal(1)"
name: "slocal"
section: "1"
letter: "s"
url: "/docs/linux/man/1-slocal/"
description: "slocal – asynchronously filter and deliver new mail to nmh"
---

<p>slocal – asynchronously filter and deliver new mail to nmh</p> <h2>SYNOPSIS</h2>
<pre><code>/usr/lib/mh/slocal [-help] [-version] [-addr address] [-info data] [-sender sender] [-user username] [-mailbox mbox] [-file file] [-maildelivery deliveryfile] [-verbose | -noverbose] [-suppressdup | -nosuppressdup] [-debug]</code></pre><h2>DESCRIPTION</h2>
<p><b>slocal</b> is a program designed to allow you to have your inbound mail processed according to a complex set of selection criteria. You do not normally invoke <b>slocal</b> yourself, rather <b>slocal</b> is invoked on your behalf by your system's Message Transfer Agent (such as <b>sendmail</b>) when the message arrives.</p>
<p>The message selection criteria used by <b>slocal</b> is specified in the file “<i>.maildelivery</i>” in the user's home directory. You can specify an alternate file with the <b>-maildelivery</b> <i>file</i> option. The syntax of this file is specified below.</p>
<p>The message delivery address and message sender are determined from the Message Transfer Agent envelope information, if possible. Under <b>sendmail</b>, the sender will obtained from the UUCP “From:” line, if present. The user may override these values with the <b>-addr</b> and <b>-sender</b> switches.</p>
<p>The message is normally read from the standard input. The <b>-file</b> switch sets the name of the file from which the message should be read, instead of reading stdin. This is useful when debugging a “<i>.maildelivery</i>” file.</p>
<p>The <b>-user</b> switch tells <b>slocal</b> the name of the user for whom it is delivering mail. It must exist on the local system. The <b>-mailbox</b> switch tells <b>slocal</b> the name of the user's mail drop file.</p>
<p><b>slocal</b> is able to detect and suppress duplicate messages. To enable this, use the option <b>-suppressdup</b>. <b>slocal</b> will keep a database containing the Message-ID's of incoming messages, in order to detect duplicates. Depending on your configuration, this database will be in either ndbm or Berkeley db format.</p>
<p>The <b>-info</b> switch may be used to pass an arbitrary argument to sub-processes which <b>slocal</b> may invoke on your behalf.</p>
<p>The <b>-verbose</b> switch causes <b>slocal</b> to give information on stdout about its progress. The <b>-debug</b> switch produces more verbose debugging output on stderr. These flags are useful when creating and debugging your “<i>.maildelivery</i>” file, as they allow you to see the decisions and actions that <b>slocal</b> is taking, as well as check for syntax errors in your “<i>.maildelivery</i>” file.</p> <h3>Message Transfer Agents</h3>
<p>Most modern MTAs including <b>sendmail</b>, <b>postfix</b>, and <b>exim</b> support a .forward file for directing incoming mail. You should include the line</p>
<p> <br/> “| /usr/lib/mh/slocal -user username” <br/>
</p>
<p>in your .forward file in your home directory. This will cause your MTA to invoke <b>slocal</b> on your behalf when a message arrives.</p> <h3>The Maildelivery File</h3>
<p>The “<i>.maildelivery</i>” file controls how <b>slocal</b> filters and delivers incoming mail. Each line of this file consists of five fields, separated by whitespace or comma. Since double-quotes are honored, these characters may be included in a single argument by enclosing the entire argument in double-quotes. A double-quote can be included by preceding it with a backslash. Lines beginning with `#' and blank lines are ignored.</p>
<p>The format of each line in the “<i>.maildelivery</i>” file is:</p>

<p><b>header	pattern	action	result	string</b></p>
<p><b>header</b>:</p>
<p>The name of a header field (such as To, Cc, or From) that is to be searched for a pattern. This is any field in the headers of the message that might be present.</p><p>The following special fields are also defined:</p>
<dl> 
<dt><i>source</i></dt> 
<dd>the out-of-band sender information</dd> 
<dt><i>addr</i></dt> 
<dd>the address that was used to cause delivery to the recipient</dd> 
<dt><i>default</i></dt> 
<dd>this matches <i>only</i> if the message hasn't been delivered yet</dd> 
<dt><i>*</i></dt> 
<dd>this always matches</dd>
</dl> <p><b>pattern</b>:</p>
<p>The sequence of characters to match in the specified header field. Matching is case-insensitive, but does not use regular expressions.</p>
<p><b>action</b>:</p>
<p>The action to take to deliver the message. When a message is delivered, a “Delivery-Date: date” header is added which indicates the date and time that message was delivered.</p><dl> 
<dt><i>destroy</i></dt> 
<dd>This action always succeeds.</dd> 
<dt><i>file</i>, <i>mbox</i>, or <i>&gt;</i></dt> 
<dd>Append the message to the file named by <i>string</i>. The message is appended to the file in mbox (uucp) format. This is the format used by most other mail clients (such as mailx, elm). If the message can be appended to the file, then this action succeeds.</dd> 
<dt><i>mmdf</i></dt> 
<dd>Identical to <i>file</i>, but always appends the message using the MMDF mailbox format.</dd> 
<dt><i>pipe</i> or <i>|</i></dt> 
<dd>Pipe the message as the standard input to the command named by <i>string</i>, using the Bourne shell <b>sh</b> to interpret the string. Prior to giving the string to the shell, it is expanded with the following built-in variables:</dd>
</dl> <dl> 
<dt>$(sender)</dt> 
<dd>the out-of-band sender information</dd> 
<dt>$(address)</dt> 
<dd>the address that was used to cause delivery to the recipient</dd> 
<dt>$(size)</dt> 
<dd>the size of the message in bytes</dd> 
<dt>$(reply-to)</dt> 
<dd>either the “Reply-To:” or “From:” field of the message</dd> 
<dt>$(info)</dt> 
<dd>the out-of-band information specified</dd>
</dl> <dl> 
<dt><i>qpipe</i> or <i>^</i></dt> 
<dd>Similar to <i>pipe</i>, but executes the command directly, after built-in variable expansion, without assistance from the shell. This action can be used to avoid quoting special characters which your shell might interpret.</dd> 
<dt><i>folder</i> or <i>+</i></dt> 
<dd>Store the message in the <b>nmh</b> folder named by <i>string</i> by piping the message to the <b>nmh</b> program <b>rcvstore</b>.</dd>
</dl> <p><b>result</b>:</p>
<p>Indicates how the action should be performed:</p><dl> 
<dt><i>A</i></dt> 
<dd>Perform the action. If the action succeeds, then the message is considered delivered.</dd> 
<dt><i>R</i></dt> 
<dd>Perform the action. Regardless of the outcome of the action, the message is not considered delivered.</dd> 
<dt><i>?</i></dt> 
<dd>Perform the action only if the message has not been delivered. If the action succeeds, then the message is considered delivered.</dd> 
<dt><i>N</i></dt> 
<dd>Perform the action only if the message has not been delivered and the previous action succeeded. If this action succeeds, then the message is considered delivered.</dd>
</dl>
<p>The delivery file is always read completely, so that several matches can be made and several actions can be taken.</p> <h3>Security of Delivery Files</h3>
<p>In order to prevent security problems, the “<i>.maildelivery</i>” file must be owned either by the user or by root, and must be writable only by the owner. If this is not the case, the file is not read.</p>
<p>If the “<i>.maildelivery</i>” file cannot be found, or does not perform an action which delivers the message, then <b>slocal</b> will check for a global delivery file at <i>/etc/nmh/maildelivery</i>. This file is read according to the same rules. This file must be owned by root and must be writable only by root.</p>
<p>If a global delivery file cannot be found or does not perform an action which delivers the message, then standard delivery to the user's mail drop is performed.</p> <h3>Example Delivery File</h3>
<p>To summarize, here's an example delivery file:</p>

<pre>#
# .maildelivery file for nmh's slocal
#
# Blank lines and lines beginning with a '#' are ignored
#
# FIELD   PATTERN   ACTION  RESULT  STRING
#
# File mail with foobar in the “To:” line into file foobar.log
To        foobar    file    A       foobar.log
# Pipe messages from coleman to the program message-archive
From      coleman   pipe    A       /bin/message-archive
# Anything to the “nmh-workers” mailing list is put in
# its own folder, if not filed already
To        nmh-workers  folder ?     nmh-workers
# Anything with Unix in the subject is put into
# the file unix-mail
Subject   unix      file    A       unix-mail
# I don't want to read mail from Steve, so destroy it
From      steve     destroy A       -
# Put anything not matched yet into mailbox
default   -        file    ?       mailbox
# always run rcvtty
*         -        pipe    R       /usr/lib/mh/rcvtty</pre> <h3>Sub-process environment</h3>
<p>When a process is invoked, its environment is: the user/group-ids are set to recipient's ids; the working directory is the recipient's home directory; the umask is 0077; the process has no /dev/tty; the standard input is set to the message; the standard output and diagnostic output are set to /dev/null; all other file-descriptors are closed; the environment variables <b>$USER</b>, <b>$HOME</b>, <b>$SHELL</b> are set appropriately, and no other environment variables exist.</p>
<p>The process is given a certain amount of time to execute. If the process does not exit within this limit, the process will be terminated with extreme prejudice. The amount of time is calculated as ((size / 60) + 300) seconds, where size is the number of bytes in the message (with 30 minutes the maximum time allowed).</p>
<p>The exit status of the process is consulted in determining the success of the action. An exit status of zero means that the action succeeded. Any other exit status (or abnormal termination) means that the action failed.</p>
<p>In order to avoid any time limitations, you might implement a process that began by <i>fork</i>()-ing. The parent would return the appropriate value immediately, and the child could continue on, doing whatever it wanted for as long as it wanted. This approach is somewhat risky if the parent is going to return an exit status of zero. If the parent is going to return a non-zero exit status, then this approach can lead to quicker delivery into your mail drop.</p> <h2>FILES</h2>
<pre>^/etc/nmh/mts.conf~^nmh mts configuration file
^$HOME/.maildelivery~^The file controlling local delivery
^/etc/nmh/maildelivery~^Rather than the standard file
^/var/mail/$USER~^The default mail drop</pre> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-rcvdist/">rcvdist</a></i>(1), <i><a href="/docs/linux/man/1-rcvpack/">rcvpack</a></i>(1), <i><a href="/docs/linux/man/1-rcvstore/">rcvstore</a></i>(1), <i><a href="/docs/linux/man/1-rcvtty/">rcvtty</a></i>(1), <i><a href="/docs/linux/man/5-mh-format/">mh-format</a></i>(5)</p> <h2>DEFAULTS</h2>
<pre>`<b>-noverbose</b>'
`<b>-nosuppressdup</b>'
`<b>-maildelivery</b>' defaults to $HOME/.maildelivery
`<b>-mailbox</b>' defaults to /var/mail/$USER
`<b>-file</b>' defaults to stdin
`<b>-addr</b>' defaults to the current user
`<b>-user</b>' defaults to the current user</pre>
<p><b>-addr</b> and <b>-user</b> will be set the the user part of the Local-Mailbox profile entry, if set.</p> <h2>CONTEXT</h2>
<p>None</p> <h2>HISTORY</h2>
<p><b>slocal</b> was originally designed to be backward-compatible with the <b>maildelivery</b> facility provided by <b>MMDF-II</b>. Thus, the “<i>.maildelivery</i>” file syntax is somewhat limited. But <b>slocal</b> has been modified and extended, so that is it no longer compatible with <b>MMDF-II</b>.</p>
<p>In addition to an exit status of zero, the <b>MMDF</b> values <b>RP_MOK</b> (32) and <b>RP_OK</b> (9) mean that the message has been fully delivered. Any other non-zero exit status, including abnormal termination, is interpreted as the <b>MMDF</b> value <b>RP_MECH</b> (200), which means “use an alternate route” (deliver the message to the mail drop).</p> <h2>BUGS</h2>
<p>Only two return codes are meaningful, others should be.</p>
<p><b>slocal</b> was originally designed to be backwards-compatible with the <b>maildelivery</b> functionality provided by <b>MMDF-II</b>.</p>
