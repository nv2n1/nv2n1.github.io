---

title: "show(1)"
name: "show"
section: "1"
letter: "s"
url: "/docs/linux/man/1-show/"
description: "show – display nmh messages"
---

<p>show – display nmh messages</p> <h2>SYNOPSIS</h2>
<pre><code>show [-help] [-version] [+folder] [msgs] [-draft] [-showproc program] [-showmimeproc program] [-header | -noheader] [-checkmime | -nocheckmime] [-concat | -noconcat] [switches for showproc or showmimeproc]</code></pre><h2>DESCRIPTION</h2>
<p><b>show</b> lists each of the specified messages to the standard output (typically, the terminal).</p>
<p>By default, text (non-MIME) messages are filtered and displayed by the <b>nmh</b> command <b>mhl</b>. This command will display text messages in a nice, uniform format. It also allows you to configure the format of the displayed messages and which headers fields are shown. See the <i><a href="/docs/linux/man/1-mhl/">mhl</a></i>(1) manual page for the details about this command. This default can be changed by defining the <i>showproc</i> profile component. Any switches not recognized by <b>show</b>, as well as <b>-header</b> and <b>-noheader</b>, are passed along to that program. To override the default and the <i>showproc</i> profile component, use the <b>-showproc</b> <i>program</i> switch. For example, <b>-showproc</b> <i>more</i> will cause the <b>more</b> program to list the messages with no reformatting. Normally, this program is specified as the <i>showproc</i> in the user's <i>.mh_profile</i>, rather than using a command line switch.</p>
<p>By default, non-text messages (MIME messages with multi-media contents) are processed and displayed by the <b>nmh</b> command <b>mhshow</b>. See the <i><a href="/docs/linux/man/1-mhshow/">mhshow</a></i>(1) manual page for details about this command. This default can changed by defining the <i>showmimeproc</i> profile component. Any switches not recognized by <b>show</b> are passed along to that program. To override this default and the <b>showmimeproc</b> profile component, use the <b>-showmimeproc</b> <i>program</i> switch.</p>
<p>Note that in some cases, <b>show</b> may invoke the <i>showmimeproc</i> even for textual contents. This will happen for text messages that specify a transfer encoding (such as MIME quoted-printable or base64) or specify a character set that <b>show</b> doesn't believe can be displayed natively. The appropriate <i><a href="/docs/linux/man/1-locale/">locale</a></i>(1) environment variables should be set to the terminal's native character set to avoid gratuitous invocations of the <i>showmimeproc</i>. See <i><a href="/docs/linux/man/1-locale/">locale</a></i>(1) for details about these environment variables.</p>
<p>The option <b>-checkmime</b> (set by default) instructs <b>show</b> to test if any of the messages to be displayed are non-text (MIME) messages. If any are non-text, they are displayed by the program <i>showmimeproc</i>, else they are displayed by the program <i>showproc</i>. The option <b>-nocheckmime</b> disables this test and instructs <b>show</b> to use <i>showproc</i>, regardless of whether any of the messages are non-text (MIME) messages.</p>
<p>The <b>-noshowproc</b> switch will disable any formatting or paging of messages. It is equivalent to <b>-nocheckmime</b> <b>-showproc</b> <i>cat</i>. It is still accepted, but should be considered (somewhat) obsolete.</p>
<p>The <b>-header</b> switch tells <b>show</b> to display a one-line description of the message being shown. This description includes the folder and the message number.</p>
<p>By default <b>show</b> will concatenate all content under one pager. If you want each part to displayed separately, you can override the default behavior with <b>-noconcat.</b></p>
<p>If no `msgs' are specified, the current message is used. Although it depends on the specific <i>showproc</i> or <i>showmimeproc</i>, in the default setup when more than one message is specified, you will be prompted for a &lt;RETURN&gt; prior to listing each message. Each message will be listed a page at a time, and when the end of page is reached, the program will wait for a &lt;SPACE&gt; or &lt;RETURN&gt;. If a &lt;RETURN&gt; is entered, it will print the next line, whereas &lt;SPACE&gt; will print the next screenful.</p>
<p>If the standard output is not a terminal, no queries are made, and each file is listed with a one-line header and two lines of separation.</p>
<p>“<b>show -draft</b>” will list the file &lt;mh-dir&gt;/draft if it exists.</p>
<p>If the profile entry “Unseen-Sequence” is present and non-empty, then <b>show</b> will remove each of the messages shown from each sequence named by the profile entry.</p> <h2>FILES</h2>
<pre>^$HOME/.mh_profile~^The user profile</pre> <h2>PROFILE COMPONENTS</h2>
<pre>^Path:~^To determine the user's nmh directory
^Current-Folder:~^To find the default current folder
^Unseen-Sequence:~^To name sequences denoting unseen messages
^showproc:~^Program to show text (non-MIME) messages
^showmimeproc:~^Program to show non-text (MIME) messages</pre> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-mhl/">mhl</a></i>(1), <i><a href="/docs/linux/man/1-mhshow/">mhshow</a></i>(1), <i><a href="/docs/linux/man/1-next/">next</a></i>(1), <i><a href="/docs/linux/man/1-prev/">prev</a></i>(1), <i><a href="/docs/linux/man/1-scan/">scan</a></i>(1)</p> <h2>DEFAULTS</h2>
<pre>`<b>+folder</b>' defaults to the current folder
`<b>msgs</b>' defaults to cur
`<b>-checkmime</b>'
`<b>-header</b>'
`<b>-concat</b>'</pre> <h2>CONTEXT</h2>
<p>If a folder is given, it will become the current folder. The last message selected will become the current message.</p> <h2>BUGS</h2>
<p>The <b>-header</b> switch doesn't work when `msgs' expands to more than one message. If the <i>showproc</i> is <b>mhl</b>, then this problem can be circumvented by referencing the “messagename” field in the <b>mhl</b> format file.</p>
<p><b>show</b> updates the user's context before showing the message. Hence <b>show</b> will mark messages as seen prior to the user actually seeing them. This is generally not a problem, unless the user relies on the “unseen” messages mechanism, and interrupts <b>show</b> while it is showing “unseen” messages.</p>
<p>If your <i>showproc</i> is <b>mhl</b> (the default), then <b>show</b> uses a built-in <b>mhl</b>: it does not actually run the <b>mhl</b> program. Hence, if you define your own <b>showproc</b>, don't call it <b>mhl</b> since <b>show</b> won't run it.</p>
<p>If your <i>showproc</i> is the pager <b>more</b>, then avoid running <b>show</b> in the background with only its standard output piped to another process, as in</p>

<p>show | imprint &amp;</p>
<p>Due to a bug in <b>more</b>, show will go into a “tty input” state. To avoid this problem, re-direct <b>show</b>'s diagnostic output as well. For users of <b>csh</b>:</p>

<p>show |&amp; imprint &amp;</p>
<p>For users of <b>sh</b>:</p>

<p>show 2&gt;&amp;1 | imprint &amp;</p>
