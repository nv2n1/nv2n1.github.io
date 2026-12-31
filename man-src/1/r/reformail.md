---

title: "reformail(1)"
name: "reformail"
section: "1"
letter: "r"
url: "/docs/linux/man/1-reformail/"
description: "reformail – E-mail reformatting tool"
---

<p>reformail – E-mail reformatting tool</p> <h2>SYNOPSIS</h2>
<p>reformail -s command [option...]</p><p>reformail -D len filename</p><p>reformail -x header:...</p><p>reformail -X header:...</p><p>reformail [options...]</p><p>See below for additional options</p><h2>DESCRIPTION</h2>
<p>The <b>reformail</b> program reads a message on standard input, reformats it in some way, and writes the message to standard output:</p> <h3>Splitting mailboxes into individual messages</h3>
<p>The <b>-s</b> option splits the mbox-formatted mailbox file on standard input into individual messages. An external program is executed for each message. The contents of each individual message will be provided to the external program on standard input.</p>
<p>If the <b>FILENO</b> environment variable is set to a number, <b>reformail</b> will consecutively increment <b>FILENO</b> each time the program is executed for each individual message.</p>
<p>If <b>FILENO</b> is not set, it's initial value will be &quot;000&quot;. If <b>FILENO</b> is set to a non-numeric value, <b>FILENO</b> will remain unchanged.</p> <h3>Detecting duplicate messages</h3>
<p>The <b>-D</b> option implements a simple way to delete duplicate messages in incoming mail. <i>filename</i> is a file that will be approximately '<i>len</i>' bytes long. This file will be used by <b>reformail</b> to save message IDs seen in recent mail. <b>reformail</b> reads the message on standard input. If the message has a Message-ID: header that's already in the cache file, <b>reformail</b> terminates with the exit code set to 0. Otherwise, <b>reformail</b> terminates with the exit code set to 1.</p>

<p><br/>
<b>Note</b>
</p><p>Unlike a similar feature in the <b>formail</b> command, <b>reformail</b> takes care of locking the file, so it's not necessary to implement your own locking mechanism for this option.</p>
 <h3>Extracting headers</h3>
<p>The <b>-x</b> and <b>-X</b> options extract the indicated headers from the message, and print them to standard output. Multiple <b>-x</b> and <b>-X</b> options can be specified at the same time, and may be intermixed.</p>
<p>The <b>-x</b> option extracts and prints the contents of the header. The <b>-X</b> option prints the name of the header as well.</p>
<p>In all other situations, <b>reformail</b> copies the message on its standard input to its standard output, reformatting the message as follows:</p> <h2>OPTIONS</h2>
<p>-a'header: value'</p>
<p>Append a custom header to the message if this header does not already exist. If the header is either Message-ID: or Resent-Message-ID: and the value is empty, <b>reformail</b> generates a (hopefully) unique message ID for you.</p>
<p>-A'header: value'</p>
<p>Append a custom header to the message even if this header already exists. If the header is either Message-ID: or Resent-Message-ID: and the value is empty, <b>reformail</b> generates a (hopefully) unique message ID for you.</p>
<p>-c</p>
<p>Concatenate multi-line headers. Headers split on multiple lines are combined into a single line.</p>
<p>-d<i>n</i></p>
<p>If n is 1, each line will be terminated with CRLF. If n is 0 (default), each line will be terminated with LF. <b>reformail</b> reads a message with either line terminator, and will force the message to have the specified line termination.</p>
<p>-f0</p>
<p>Any initial blank lines are removed. If the first non-blank line is a &quot;From_&quot; line, it gets converted to a &quot;Return-Path:&quot; header, and any existing &quot;Return-Path:&quot; header gets removed. If the message does not start with a &quot;From_&quot; line, the message remains unchanged.</p>
<p>-f1</p>
<p>Add the &quot;From_&quot; line to the message, if it's not there. <b>reformail</b> will attempt to generate the &quot;From_&quot; line from any Errors-To:, Return-Path:, or From: headers in the message. &quot;root&quot; will be used if <b>reformail</b> is unable to determine the return address.</p>
<p>-i'<i>header: value</i>'</p>
<p>Appends a custom header to the message. If this header already exists it is renamed by prepending &quot;Old-&quot; to the name of the header.</p>
<p>-I'<i>header: value</i>'</p>
<p>Append a custom header to the message. If this header already exists in the message, the old header is completely removed. If the value is empty, any existing header is completely removed, and nothing gets appended.</p>
<p>-R oldheader: newheader:</p>
<p>Rename the indicated header.</p>
<p>-u'header:'</p>
<p>If this header occurs multiple times in the message, remove all occurrences except the first one.</p>
<p>-U'header:'</p>
<p>If this header occurs multiple times in the message, remove all occurrences except the last one.</p> <h2>AUTOREPLIES</h2>
<p>The autoreply options from earlier versions of <b>mailbot</b> have been moved into <b></b><b><a href="/docs/linux/man/1-mailbot/">mailbot</a></b>(1)[1].</p> <h2>BUGS</h2>
<p>For the <b>-a</b>, <b>-A</b>, and <b>-I</b> options, a space after the header name and the colon is considered to be a non-empty field.</p>
<p>Do not provide the same header to more than one family of header-modifying options, such as <b>-u</b>/<b>-U</b> and <b>-a</b>/<b>-A</b>. Doing so yields unpredictable results. It's better to run <b>reformail</b> several times (use a pipe, perhaps).</p> <h2>SEE ALSO</h2>
<p><b></b><b>courier</b>(8)[2], <b>sendmail</b>(8), <b></b><b><a href="/docs/linux/man/1-mailbot/">mailbot</a></b>(1)[1], <b></b><b><a href="/docs/linux/man/1-maildrop/">maildrop</a></b>(1)[3].</p> <h2>AUTHOR</h2>
<p><b>Sam Varshavchik</b></p>
<p>Author</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd><b><a href="/docs/linux/man/1-mailbot/">mailbot</a></b>(1)</dd>
</dl>
<p>http://www.courier-mta.org/maildrop/mailbot.html</p>
<dl> 
<dt> 2.</dt> 
<dd><b>courier</b>(8)</dd>
</dl>
<p>http://www.courier-mta.org/maildrop/courier.html</p>
<dl> 
<dt> 3.</dt> 
<dd><b><a href="/docs/linux/man/1-maildrop/">maildrop</a></b>(1)</dd>
</dl>
<p>http://www.courier-mta.org/maildrop/maildrop.html</p>
