---
title: "nntp(3)"
name: "nntp"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nntp/"
description: "nntp – Tcl client for the NNTP protocol"
---

<p>nntp – Tcl client for the NNTP protocol</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require nntp ?0.2.3?</p><p>::nntp::nntp ?host? ?port? ?nntpName?</p><p>nntpName method ?arg arg ...?</p><p>nntpName article ?msgid?</p><p>nntpName authinfo ?user? ?pass?</p><p>nntpName body ?msgid?</p><p>nntpName configure</p><p>nntpName configure option</p><p>nntpName configure option value ...</p><p>nntpName cget option</p><p>nntpName date</p><p>nntpName group ?group?</p><p>nntpName head ?msgid?</p><p>nntpName help</p><p>nntpName last</p><p>nntpName list</p><p>nntpName listgroup ?group?</p><p>nntpName mode_reader</p><p>nntpName newgroups since</p><p>nntpName newnews</p><p>nntpName newnews since</p><p>nntpName newnews group ?since?</p><p>nntpName next</p><p>nntpName post article</p><p>nntpName slave</p><p>nntpName stat ?msgid?</p><p>nntpName quit</p><p>nntpName xgtitle ?group_pattern?</p><p>nntpName xhdr field ?range?</p><p>nntpName xover ?range?</p><p>nntpName xpat field range ?pattern_list?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The package <b>nntp</b> provides a simple Tcl-only client library for the NNTP protocol. It works by opening the standard NNTP socket on the server, and then providing a Tcl API to access the NNTP protocol commands. All server errors are returned as Tcl errors (thrown) which must be caught with the Tcl <b>catch</b> command.</p> <h2>COMMANDS</h2>
<dl> 
<dt><b>::nntp::nntp</b> ?<i>host</i>? ?<i>port</i>? ?<i>nntpName</i>?</dt> 
<dd>The command opens a socket connection to the specified NNTP server and creates a new nntp object with an associated global Tcl command whose name is <i>nntpName</i>. This command may be used to access the various NNTP protocol commands for the new connection. The default <i>port</i> number is &quot;119&quot; and the default <i>host</i> is &quot;news&quot;. These defaults can be overridden with the environment variables <b>NNTPPORT</b> and <b>NNTPHOST</b> respectively. <p>Some of the commands supported by this package are not part of the nntp rfc 977 (<i>http://www.rfc-editor.org/rfc/rfc977.txt</i>) and will not be available (or implemented) on all nntp servers.</p> <p>The access command <i>nntpName</i> has the following general form:</p> </dd>
</dl> <dl> 
<dt><i>nntpName</i> <b>method</b> ?<i>arg arg ...</i>?</dt> 
<dd><i>Option</i> and the <i>arg</i>s determine the exact behavior of the command.</dd>
</dl> <dl> 
<dt><i>nntpName</i> <b>article</b> ?<i>msgid</i>?</dt> 
<dd>Query the server for article <i>msgid</i> from the current group. The article is returned as a valid tcl list which contains the headers, followed by a blank line, and then followed by the body of the article. Each element in the list is one line of the article.</dd> 
<dt><i>nntpName</i> <b>authinfo</b> ?<i>user</i>? ?<i>pass</i>?</dt> 
<dd>Send authentication information (username and password) to the server.</dd> 
<dt><i>nntpName</i> <b>body</b> ?<i>msgid</i>?</dt> 
<dd>Query the server for the body of the article <i>msgid</i> from the current group. The body of the article is returned as a valid tcl list. Each element in the list is one line of the body of the article.</dd> 
<dt><i>nntpName</i> <b>configure</b></dt> 
 
<dt><i>nntpName</i> <b>configure</b> <i>option</i></dt> 
 
<dt><i>nntpName</i> <b>configure</b> <i>option</i> <i>value</i> ...</dt> 
 
<dt><i>nntpName</i> <b>cget</b> <i>option</i></dt> 
<dd>Query and configure options of the nntp connection object. Currently only one option is supported, <b>-binary</b>. When set articles are retrieved as binary data instead of text. The only methods affected by this are <b>article</b> and <b>body</b>. <p>One application of this option would be the download of articles containing yEnc encoded images. Although encoded the data is still mostly binary and retrieving it as text will corrupt the information.</p> <p>See package <b>yencode</b> for both encoder and decoder of such data.</p> </dd> 
<dt><i>nntpName</i> <b>date</b></dt> 
<dd>Query the server for the servers current date. The date is returned in the format <i>YYYYMMDDHHMMSS</i>.</dd> 
<dt><i>nntpName</i> <b>group</b> ?<i>group</i>?</dt> 
<dd>Optionally set the current group, and retrieve information about the currently selected group. Returns the estimated number of articles in the group followed by the number of the first article in the group, followed by the last article in the group, followed by the name of the group.</dd> 
<dt><i>nntpName</i> <b>head</b> ?<i>msgid</i>?</dt> 
<dd>Query the server for the headers of the article <i>msgid</i> from the current group. The headers of the article are returned as a valid tcl list. Each element in the list is one line of the headers of the article.</dd> 
<dt><i>nntpName</i> <b>help</b></dt> 
<dd>Retrieves a list of the commands that are supported by the news server that is currently attached to.</dd> 
<dt><i>nntpName</i> <b>last</b></dt> 
<dd>Sets the current article pointer to point to the previous message (if there is one) and returns the msgid of that message.</dd> 
<dt><i>nntpName</i> <b>list</b></dt> 
<dd>Returns a tcl list of valid newsgroups and associated information. Each newsgroup is returned as an element in the tcl list with the following format:</dd>
</dl> <pre>      group last first p
</pre> <dl> 
 
<dd>where &lt;group&gt; is the name of the newsgroup, &lt;last&gt; is the number of the last known article currently in that newsgroup, &lt;first&gt; is the number of the first article currently in the newsgroup, and &lt;p&gt; is either 'y' or 'n' indicating whether posting to this newsgroup is allowed ('y') or prohibited ('n'). <p>The &lt;first&gt; and &lt;last&gt; fields will always be numeric. They may have leading zeros. If the &lt;last&gt; field evaluates to less than the &lt;first&gt; field, there are no articles currently on file in the newsgroup.</p> </dd>
</dl>
<dl> 
<dt><i>nntpName</i> <b>listgroup</b> ?<i>group</i>?</dt> 
<dd>Query the server for a list of all the messages (message numbers) in the group specified by the argument <i>group</i> or by the current group if the <i>group</i> argument was not passed.</dd> 
<dt><i>nntpName</i> <b>mode_reader</b></dt> 
<dd>Query the server for its nntp 'MODE READER' response string.</dd> 
<dt><i>nntpName</i> <b>newgroups</b> <i>since</i></dt> 
<dd>Query the server for a list of all the new newsgroups created since the time specified by the argument <i>since</i>. The argument <i>since</i> can be any time string that is understood by <b>clock scan</b>. The tcl list of newsgroups is returned in a similar form to the list of groups returned by the <b>nntpName list</b> command. Each element of the list has the form:</dd>
</dl> <pre>      group last first p
</pre> <dl> 
 
<dd>where &lt;group&gt; is the name of the newsgroup, &lt;last&gt; is the number of the last known article currently in that newsgroup, &lt;first&gt; is the number of the first article currently in the newsgroup, and &lt;p&gt; is either 'y' or 'n' indicating whether posting to this newsgroup is allowed ('y') or prohibited ('n').</dd>
</dl>
<dl> 
<dt><i>nntpName</i> <b>newnews</b></dt> 
<dd>Query the server for a list of new articles posted to the current group in the last day.</dd> 
<dt><i>nntpName</i> <b>newnews</b> <i>since</i></dt> 
<dd>Query the server for a list of new articles posted to the current group since the time specified by the argument <i>since</i>. The argument <i>since</i> can be any time string that is understood by <b>clock scan</b>.</dd> 
<dt><i>nntpName</i> <b>newnews</b> <i>group</i> ?<i>since</i>?</dt> 
<dd>Query the server for a list of new articles posted to the group specified by the argument <i>group</i> since the time specified by the argument <i>since</i> (or in the past day if no <i>since</i> argument is passed. The argument <i>since</i> can be any time string that is understood by <b>clock scan</b>.</dd> 
<dt><i>nntpName</i> <b>next</b></dt> 
<dd>Sets the current article pointer to point to the next message (if there is one) and returns the msgid of that message.</dd> 
<dt><i>nntpName</i> <b>post</b> <i>article</i></dt> 
<dd>Posts an article of the form specified in RFC 1036 (<i>http://www.rfc-editor.org/rfc/rfc1036.txt</i>, successor to RFC 850) to the current news group.</dd> 
<dt><i>nntpName</i> <b>slave</b></dt> 
<dd>Identifies a connection as being made from a slave nntp server. This might be used to indicate that the connection is serving multiple people and should be given priority. Actual use is entirely implementation dependent and may vary from server to server.</dd> 
<dt><i>nntpName</i> <b>stat</b> ?<i>msgid</i>?</dt> 
<dd>The stat command is similar to the article command except that no text is returned. When selecting by message number within a group, the stat command serves to set the current article pointer without sending text. The returned acknowledgment response will contain the message-id, which may be of some value. Using the stat command to select by message-id is valid but of questionable value, since a selection by message-id does NOT alter the &quot;current article pointer&quot;</dd> 
<dt><i>nntpName</i> <b>quit</b></dt> 
<dd>Gracefully close the connection after sending a NNTP QUIT command down the socket.</dd> 
<dt><i>nntpName</i> <b>xgtitle</b> ?<i>group_pattern</i>?</dt> 
<dd>Returns a tcl list where each element is of the form:</dd>
</dl> <pre>newsgroup description
</pre> <dl> 
 
<dd>If a <i>group_pattern</i> is specified then only newsgroups that match the pattern will have their name and description returned.</dd>
</dl>
<dl> 
<dt><i>nntpName</i> <b>xhdr</b> <i>field</i> ?<i>range</i>?</dt> 
<dd>Returns the specified header field value for the current message or for a list of messages from the current group. <i>field</i> is the title of a field in the header such as from, subject, date, etc. If <i>range</i> is not specified or is &quot;&quot; then the current message is queried. The command returns a list of elements where each element has the form of:</dd>
</dl> <pre>    msgid value
</pre> <dl> 
 
<dd>Where msgid is the number of the message and value is the value set for the queried field. The <i>range</i> argument can be in any of the following forms:</dd>
</dl> <dl> 
<dt><b>&quot;&quot;</b></dt> 
<dd>The current message is queried.</dd> 
<dt><i>msgid1</i>-<i>msgid2</i></dt> 
<dd>All messages between <i>msgid1</i> and <i>msgid2</i> (including <i>msgid1</i> and <i>msgid2</i>) are queried.</dd> 
<dt><i>msgid1</i> <i>msgid2</i></dt> 
<dd>All messages between <i>msgid1</i> and <i>msgid2</i> (including <i>msgid1</i> and <i>msgid2</i>) are queried.</dd>
</dl> <dl> 
<dt><i>nntpName</i> <b>xover</b> ?<i>range</i>?</dt> 
<dd>Returns header information for the current message or for a range of messages from the current group. The information is returned in a tcl list where each element is of the form:</dd>
</dl> <pre>    msgid subject from date idstring bodysize headersize xref
</pre> <dl> 
 
<dd>If <i>range</i> is not specified or is &quot;&quot; then the current message is queried. The <i>range</i> argument can be in any of the following forms:</dd>
</dl> <dl> 
<dt><b>&quot;&quot;</b></dt> 
<dd>The current message is queried.</dd> 
<dt><i>msgid1</i>-<i>msgid2</i></dt> 
<dd>All messages between <i>msgid1</i> and <i>msgid2</i> (including <i>msgid1</i> and <i>msgid2</i>) are queried.</dd> 
<dt><i>msgid1</i> <i>msgid2</i></dt> 
<dd>All messages between <i>msgid1</i> and <i>msgid2</i> (including <i>msgid1</i> and <i>msgid2</i>) are queried.</dd>
</dl> <dl> 
<dt><i>nntpName</i> <b>xpat</b> <i>field</i> <i>range</i> ?<i>pattern_list</i>?</dt> 
<dd>Returns the specified header field value for a specified message or for a list of messages from the current group where the messages match the pattern(s) given in the pattern_list. <i>field</i> is the title of a field in the header such as from, subject, date, etc. The information is returned in a tcl list where each element is of the form:</dd>
</dl> <pre>    msgid value
</pre> <dl> 
 
<dd>Where msgid is the number of the message and value is the value set for the queried field. The <i>range</i> argument can be in any of the following forms:</dd>
</dl> <dl> 
<dt><i>msgid</i></dt> 
<dd>The message specified by <i>msgid</i> is queried.</dd> 
<dt><i>msgid1</i>-<i>msgid2</i></dt> 
<dd>All messages between <i>msgid1</i> and <i>msgid2</i> (including <i>msgid1</i> and <i>msgid2</i>) are queried.</dd> 
<dt><i>msgid1</i> <i>msgid2</i></dt> 
<dd>All messages between <i>msgid1</i> and <i>msgid2</i> (including <i>msgid1</i> and <i>msgid2</i>) are queried.</dd>
</dl> <h2>EXAMPLE</h2>
<p>A bigger example for posting a single article.</p>
 <pre>    package require nntp
    set n [nntp::nntp NNTP_SERVER]
    $n post &quot;From: USER@DOMAIN.EXT (USER_FULL)
    Path: COMPUTERNAME!USERNAME
    Newsgroups: alt.test
    Subject: Tcl test post -ignore
    Message-ID: &lt;[pid][clock seconds]
    @COMPUTERNAME&gt;
    Date: [clock format [clock seconds] -format &quot;%a, %d %
    b %y %H:%M:%S GMT&quot; -gmt true]
    Test message body&quot;
</pre> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>nntp</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>news, nntp, nntpclient, rfc 1036, rfc 977</p> <h2>CATEGORY</h2>
<p>Networking</p>
