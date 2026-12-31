---
title: "nmh(7)"
name: "nmh"
section: "7"
letter: "n"
url: "/docs/linux/man/7-nmh/"
description: "nmh – overview of the new MH message system"
---

<p>nmh – overview of the new MH message system</p> <h2>DESCRIPTION</h2>
<p><b>nmh</b> is the name of a powerful message handling system. Rather than being a single comprehensive program, <b>nmh</b> consists of a collection of fairly simple single-purpose programs to send, retrieve, save, and manipulate messages.</p>
<p>Unlike most mail clients in Unix, <b>nmh</b> is not a closed system which must be explicitly run, then exited when you wish to return to the shell. You may freely intersperse <b>nmh</b> commands with other shell commands, allowing you to read and answer your mail while you have (for example) a compilation running, or search for a file or run programs as needed to find the answer to someone's question before answering their mail.</p>
<p>The rest of this manual entry is a quick tutorial which will teach you the basics of <b>nmh</b>. You should read the manual entries for the individual programs for complete documentation (see the section on <i>COMMANDS</i> below).</p>
<p>To get started using <b>nmh</b>, put the directory “/usr/bin/mh” in your <b>$PATH</b>. Run the <b>install-mh</b> command. If you've never used <b>nmh</b> before, it will create the necessary default files and directories after asking you if you wish it to do so.</p>
<p><b>inc</b> moves mail from your system mail drop into your <b>nmh</b> “+inbox” folder, breaking it up into separate files and converting it to <b>nmh</b> format. It prints one line for each message it processes, containing the from field, the subject field and as much of the first line of the message as will fit. It leaves the first message it processes as your current message. You'll need to run <b>inc</b> each time you wish to incorporate new mail into your <b>nmh</b> file.</p>
<p><b>scan</b> prints a list of the messages in your current folder.</p>
<p>The commands <b>show</b>, <b>next</b>, and <b>prev</b> are used to read specific messages from the current folder. <b>show</b> displays the current message, or a specific message specified by its number which is passed as an argument. <b>next</b> and <b>prev</b> display, respectively, the message numerically after or before the current message. In all cases, the message displayed becomes the current message. If there is no current message, <b>show</b> may be called with an argument, or <b>next</b> may be used to advance to the first message.</p>
<p><b>rmm</b> (remove message) deletes the current message. It may be called, with message numbers passed as arguments, to delete specific messages.</p>
<p><b>repl</b> is used to respond to the current message (by default). It places you in the editor with a prototype response form. While you're in the editor, you may peruse the item you're responding to by reading the file <b>@</b>. After completing your response, type “l” to <b>list</b> (review) it, or “s” to <b>send</b> it.</p>
<p><b>comp</b> allows you to compose a message by putting you in the editor on a prototype message form, and then lets you send it via the <b>whatnow</b> command. <b>whatnow</b> also supports easy-to-use management of MIME attachments via its <b>attach</b> and related responses, as described in its man page.</p>
<p><b>nmh</b> command arguments are usually called <i>switches</i>. Some switches have a corresponding “-no” switch, which negates all previous occurrences of that switch on the command line. This allows a user to conveniently override, on the command line, a switch in their profile. Switches may be abbreviated as long as there is no ambiguity with another switch of the same command. To avoid ambiguity with any switches that may be added in the future, it is recommended that full switch names be used in durable code such as shell scripts, functions, and aliases.</p>
<p>Each <b>nmh</b> command may be run with the single switch <b>-help</b>, which causes it to print its available switches, along with any profile components that apply, and then exit.</p>
<p>All the <b>nmh</b> commands may be run with the single switch <b>-version</b>, which causes them to print the version number of the <b>nmh</b> distribution, and then exit.</p>
<p>Commands which take a message number as an argument (<b>scan</b>, <b>show</b>, <b>repl</b>, ...) also take one of the words “first”, “prev”, “cur”, “next”, or “last” to indicate (respectively) the first, previous, current, next, or last message in the current folder (assuming they are defined). As a shorthand, “.” is equivalent to “cur”.</p>
<p>Commands which take a range of message numbers (<b>rmm</b>, <b>scan</b>, <b>show</b>, ...) also take any of the abbreviations:</p>
<dl> 
<dt><i>&lt;num1&gt;</i>-<i>&lt;num2&gt;</i></dt> 
<dd>Indicates all messages in the range &lt;num1&gt; to &lt;num2&gt;, inclusive. The range must be nonempty.</dd> 
<dt>all</dt> 
<dd>Indicates all messages, i.e., <i>first</i>-<i>last</i>.</dd> 
<dt><i>&lt;num&gt;</i>:+<i>N</i></dt> 
 
<dt><i>&lt;num&gt;</i>:-N</dt> 
<dd>Up to <i>N</i>, where <i>N</i> must be a positive number, messages beginning with (or ending with) message <i>num</i>. <i>Num</i> may be any of the pre-defined symbols <b>first</b>, <b>prev</b>, <b>cur</b>, <b>next</b> or <b>last</b>. The + can be omitted.</dd> 
<dt>first:<i>N</i></dt> 
 
<dt>prev:<i>N</i></dt> 
 
<dt>next:<i>N</i></dt> 
 
<dt>last:<i>N</i></dt> 
<dd>As many of the first, previous, next, or last N messages that exist. As above, N can be preceded with - to end the listing at the specified message, or with an optional +.</dd>
</dl>
<p>Commands that take a folder name (<b>inc</b>, <b>refile</b>, <b>scan</b>, ...) accept the folder name in two formats: “+folder” or “@folder”. In both cases, “folder” can be a “/”-separated path, e.g. “foo/bar”. “+folder” specifies a directory path to a folder. If “folder” starts with “/” then it's an absolute path from the root directory. If it is “.” or “..”, or starts with “./” or “../”, then it's relative to the current working directory. Otherwise it's relative to <a href="/docs/linux/man/5-mh-profile/">mh-profile</a>(5)'s “<i>Path</i>”, i.e. as given by `<b>mhpath +</b>`. “@folder” is a shorthand for “+curfolder/folder”; it's a relative path from the current folder. “curfolder” is given by `<b>mhpath</b>`. For example, assuming a <b>Path</b> profile component of Mail,</p>
<dl> 
<dt><b>scan </b><i>+inbox</i></dt> 
<dd>scans $HOME/Mail/inbox</dd> 
<dt><b>scan </b><i>+work/todo</i></dt> 
<dd>scans $HOME/Mail/work/todo</dd> 
<dt><b>scan </b><i>@todo</i></dt> 
<dd>scans $HOME/Mail/work/todo, if current folder is +work</dd> 
<dt><b>refile </b><i>@../done</i></dt> 
<dd>refiles to $HOME/Mail/work/done, if the current folder is +work/todo</dd> 
<dt><b>scan </b><i>+/tmp</i></dt> 
<dd>scans /tmp</dd> 
<dt><b>scan </b><i>+.</i></dt> 
<dd>scans the current directory</dd> 
<dt><b>refile </b><i>@.</i></dt> 
<dd>refiles current message to end of current folder.</dd>
</dl>
<p>There are many other possibilities such as creating multiple folders for different topics, and automatically refiling messages according to subject, source, destination, or content. These are beyond the scope of this manual entry.</p> <h2>COMMANDS</h2>
<p>Following is a list of all the <b>nmh</b> commands, grouped loosely according to their role.</p> <h3>Sending</h3>
<dl> 
<dt><i><a href="/docs/linux/man/1-comp/">comp</a></i>(1)</dt> 
<dd>compose a message</dd> 
<dt><i><a href="/docs/linux/man/1-forw/">forw</a></i>(1)</dt> 
<dd>forward messages</dd> 
<dt><i><a href="/docs/linux/man/1-repl/">repl</a></i>(1)</dt> 
<dd>reply to a message</dd> 
<dt><i><a href="/docs/linux/man/1-whatnow/">whatnow</a></i>(1)</dt> 
<dd>prompting front-end for send</dd>
</dl>
<p>Note that although <b>whatnow</b> provides much of the primary <b>nmh</b> user interface for sending mail, it is almost never invoked manually, but rather is invoked indirectly by one of the above commands, after you've composed a message in your editor, and before you've decided to send it. Here you can add attachments, check the recipient list, decide to quit and send it later, etc.</p>
<p>Related utilities:</p>
<dl> 
<dt><i><a href="/docs/linux/man/1-ali/">ali</a></i>(1)</dt> 
<dd>list mail aliases</dd> 
<dt><i><a href="/docs/linux/man/1-anno/">anno</a></i>(1)</dt> 
<dd>annotate messages</dd> 
<dt><i><a href="/docs/linux/man/1-whom/">whom</a></i>(1)</dt> 
<dd>report to whom a message would go</dd> 
<dt><i><a href="/docs/linux/man/1-dist/">dist</a></i>(1)</dt> 
<dd>redistribute a message to additional addresses</dd>
</dl>
<p>Advanced commands, only sometimes invoked directly:</p>
<dl> 
<dt><i><a href="/docs/linux/man/1-mhbuild/">mhbuild</a></i>(1)</dt> 
<dd>translate MIME composition draft</dd> 
<dt><i><a href="/docs/linux/man/1-send/">send</a></i>(1)</dt> 
<dd>send a message</dd> 
<dt><i><a href="/docs/linux/man/1-sendfiles/">sendfiles</a></i>(1)</dt> 
<dd>send multiple files in a MIME message</dd>
</dl> <h3>Incorporating</h3>
<dl> 
<dt><i><a href="/docs/linux/man/1-inc/">inc</a></i>(1)</dt> 
<dd>incorporate new mail</dd>
</dl>
<p>Related utilities:</p>
<dl> 
<dt><i><a href="/docs/linux/man/1-burst/">burst</a></i>(1)</dt> 
<dd>explode digests into messages</dd> 
<dt><i><a href="/docs/linux/man/1-msgchk/">msgchk</a></i>(1)</dt> 
<dd>check for messages</dd> 
<dt><i><a href="/docs/linux/man/1-rcvdist/">rcvdist</a></i>(1)</dt> 
<dd>asynchronously redistribute new mail</dd> 
<dt><i><a href="/docs/linux/man/1-rcvpack/">rcvpack</a></i>(1)</dt> 
<dd>append message to file</dd> 
<dt><i><a href="/docs/linux/man/1-rcvstore/">rcvstore</a></i>(1)</dt> 
<dd>asynchronously incorporate new mail</dd> 
<dt><i><a href="/docs/linux/man/1-slocal/">slocal</a></i>(1)</dt> 
<dd>asynchronously filter and deliver new mail</dd>
</dl> <h3>Viewing</h3>
<dl> 
<dt><i><a href="/docs/linux/man/1-next/">next</a></i>(1)</dt> 
<dd>show the next message</dd> 
<dt><i><a href="/docs/linux/man/1-prev/">prev</a></i>(1)</dt> 
<dd>show the previous message</dd> 
<dt><i><a href="/docs/linux/man/1-show/">show</a></i>(1)</dt> 
<dd>show (display) messages</dd> 
<dt><i><a href="/docs/linux/man/1-scan/">scan</a></i>(1)</dt> 
<dd>produce a one line per message scan listing</dd> 
<dt><i><a href="/docs/linux/man/1-fnext/">fnext</a></i>(1)</dt> 
<dd>select the next folder with new messages</dd> 
<dt><i><a href="/docs/linux/man/1-fprev/">fprev</a></i>(1)</dt> 
<dd>select the previous folder with new messages</dd>
</dl>
<p>Related utilities, only sometimes invoked directly:</p>
<dl> 
<dt><i><a href="/docs/linux/man/1-mhl/">mhl</a></i>(1)</dt> 
<dd>produce formatted listings of nmh messages</dd> 
<dt><i><a href="/docs/linux/man/1-mhlist/">mhlist</a></i>(1)</dt> 
<dd>list information about content of MIME messages</dd> 
<dt><i><a href="/docs/linux/man/1-mhn/">mhn</a></i>(1)</dt> 
<dd>display/list/store MIME messages</dd> 
<dt><i><a href="/docs/linux/man/1-mhshow/">mhshow</a></i>(1)</dt> 
<dd>display MIME messages</dd> 
<dt><i><a href="/docs/linux/man/1-mhstore/">mhstore</a></i>(1)</dt> 
<dd>store contents of MIME messages into files</dd>
</dl> <h3>Searching</h3>
<p>Within a folder:</p>
<dl> 
<dt><i><a href="/docs/linux/man/1-pick/">pick</a></i>(1)</dt> 
<dd>select messages by content</dd>
</dl>
<p>Across folders:</p>
<dl> 
<dt><i><a href="/docs/linux/man/1-new/">new</a></i>(1)</dt> 
<dd>list folders with new messages</dd> 
<dt><i><a href="/docs/linux/man/1-unseen/">unseen</a></i>(1)</dt> 
<dd>list new messages in a given set of folders</dd> 
<dt><i><a href="/docs/linux/man/1-flist/">flist</a></i>(1)</dt> 
<dd>list folders with messages in given sequence(s)</dd> 
<dt><i><a href="/docs/linux/man/1-flists/">flists</a></i>(1)</dt> 
<dd>list all folders with messages in given sequence(s)</dd> 
<dt><i><a href="/docs/linux/man/1-folder/">folder</a></i>(1)</dt> 
<dd>set/list current folder/message</dd> 
<dt><i><a href="/docs/linux/man/1-folders/">folders</a></i>(1)</dt> 
<dd>list all folders</dd>
</dl> <h3>Organizing</h3>
<dl> 
<dt><i><a href="/docs/linux/man/1-mark/">mark</a></i>(1)</dt> 
<dd>mark messages</dd> 
<dt><i><a href="/docs/linux/man/1-refile/">refile</a></i>(1)</dt> 
<dd>file messages in other folders</dd> 
<dt><i><a href="/docs/linux/man/1-rmf/">rmf</a></i>(1)</dt> 
<dd>remove folder</dd> 
<dt><i><a href="/docs/linux/man/1-rmm/">rmm</a></i>(1)</dt> 
<dd>remove messages</dd> 
<dt><i><a href="/docs/linux/man/1-sortm/">sortm</a></i>(1)</dt> 
<dd>sort messages</dd>
</dl> <h3>Convenience Wrappers</h3>
<dl> 
<dt><i><a href="/docs/linux/man/1-mhmail/">mhmail</a></i>(1)</dt> 
<dd>send or read mail</dd>
</dl> <h3>Utilities</h3>
<dl> 
<dt><i><a href="/docs/linux/man/1-mhfixmsg/">mhfixmsg</a></i>(1)</dt> 
<dd>rewrite MIME messages with various transformations</dd> 
<dt><i><a href="/docs/linux/man/1-mhparam/">mhparam</a></i>(1)</dt> 
<dd>print nmh profile components</dd> 
<dt><i><a href="/docs/linux/man/1-mhpath/">mhpath</a></i>(1)</dt> 
<dd>print full pathnames of nmh messages and folders</dd> 
<dt><i><a href="/docs/linux/man/1-packf/">packf</a></i>(1)</dt> 
<dd>compress a folder into a single file</dd> 
<dt><i><a href="/docs/linux/man/1-prompter/">prompter</a></i>(1)</dt> 
<dd>prompting editor front end</dd> 
<dt><i><a href="/docs/linux/man/1-rcvtty/">rcvtty</a></i>(1)</dt> 
<dd>report new mail</dd>
</dl> <h3>Indirectly Invoked Commands</h3>
<dl> 
<dt><i><a href="/docs/linux/man/8-ap/">ap</a></i>(8)</dt> 
<dd>parse addresses RFC 822-style</dd> 
<dt><i><a href="/docs/linux/man/8-dp/">dp</a></i>(8)</dt> 
<dd>parse dates RFC 822-style</dd> 
<dt><i><a href="/docs/linux/man/8-fmtdump/">fmtdump</a></i>(8)</dt> 
<dd>decode <i><a href="/docs/linux/man/5-mh-format/">mh-format</a></i>(5) files</dd> 
<dt><i>install-mh</i>(8)</dt> 
<dd>initialize the nmh environment</dd> 
<dt><i><a href="/docs/linux/man/8-post/">post</a></i>(8)</dt> 
<dd>deliver a message</dd>
</dl> <h3>Files Used by nmh Commands</h3>
<dl> 
<dt><i><a href="/docs/linux/man/5-mh-alias/">mh-alias</a></i>(5)</dt> 
<dd>alias file for nmh message system</dd> 
<dt><i><a href="/docs/linux/man/5-mh-format/">mh-format</a></i>(5)</dt> 
<dd>format file for nmh message system</dd> 
<dt><i><a href="/docs/linux/man/5-mh-profile/">mh-profile</a></i>(5)</dt> 
<dd>user customization for nmh message system</dd> 
<dt><i><a href="/docs/linux/man/5-mh-tailor/">mh-tailor</a></i>(5)</dt> 
<dd>mail transport customization for nmh message system</dd>
</dl> <h3>Formats</h3>
<dl> 
<dt><i><a href="/docs/linux/man/5-mh-draft/">mh-draft</a></i>(5)</dt> 
<dd>draft folder facility</dd> 
<dt><i><a href="/docs/linux/man/5-mh-folders/">mh-folders</a></i>(5)</dt> 
<dd>nmh message storage format specification</dd> 
<dt><i><a href="/docs/linux/man/5-mh-mail/">mh-mail</a></i>(5)</dt> 
<dd>message format for nmh message system</dd> 
<dt><i><a href="/docs/linux/man/5-mh-sequence/">mh-sequence</a></i>(5)</dt> 
<dd>sequence specification for nmh message system</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/usr/bin/mh</dt> 
<dd>contains <b>nmh</b> commands</dd> 
<dt>/etc/nmh</dt> 
<dd>contains <b>nmh</b> format files</dd> 
<dt>/usr/lib/mh</dt> 
<dd>contains <b>nmh</b> library commands</dd> 
<dt>$HOME/.mh_profile</dt> 
<dd>The user's nmh profile</dd>
</dl> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-install-mh/">install-mh</a></i>(1), <i><a href="/docs/linux/man/5-mh-profile/">mh-profile</a></i>(5), <i><a href="/docs/linux/man/7-mh-chart/">mh-chart</a></i>(7), <i><a href="/docs/linux/man/7-mh-mime/">mh-mime</a></i>(7)</p> <h2>BUGS</h2>
<p>Send bug reports, questions, suggestions, and patches to <i>nmh-workers@nongnu.org</i>. That mailing list is relatively quiet, so user questions are encouraged. Users are also encouraged to subscribe, and view the archives, at https://lists.gnu.org/mailman/listinfo/nmh-workers .</p>
<p>If problems are encountered with an <b>nmh</b> program, they should be reported to the local maintainers of <b>nmh</b>, if any, or to the mailing list noted above. When doing this, the name of the program should be reported, along with the version information for the program.</p>
<p>To find out what version of an <b>nmh</b> program is being run, invoke the program with the <b>-version</b> switch. This prints the version of <b>nmh</b>, the host it was compiled on, and the date the program was linked.</p>
<p>New releases, and other information of potential interest, are announced at http://www.nongnu.org/nmh/</p>
