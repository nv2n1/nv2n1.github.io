---
title: "bts(1)"
name: "bts"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bts/"
description: "bts – command-line interface for Debian's Bug Tracking System (BTS)"
---

<p>bts – command-line interface for Debian's Bug Tracking System (BTS)</p> <h2>SYNOPSIS</h2>
<h3>Send Bug Change Request</h3><p>bts [options] command [#comment] [, command [#comment]] ...</p><ul> <li>Bug State <i>command</i>s: <br/> <b>done</b>|<b>close</b>, <b>reopen</b>, <b>archive</b>, <b>unarchive</b>.</li> <li>Bug Organisation <i>command</i>s: <br/> <b>reassign</b>, <b>clone</b>, <b>merge</b>, <b>forcemerge</b>, <b>unmerge</b>.</li> <li>Metadata <i>command</i>s: <br/> <b>retitle</b>, <b>summary</b>, <b>severity</b>, <br/> <b>forwarded</b>, <b>notforwarded</b>, <br/> <b>blocked</b>, <b>unblock</b>, <br/> <b>submitter</b>.</li> <li>Bug Linking <i>command</i>s: <br/> <b>affects</b>.</li> <li>Version Tracking <i>command</i>s: <br/> <b>found</b>, <b>notfound</b>, <b>fixed</b>, <b>notfixed</b>.</li> <li>Tagging <i>command</i>s: <br/> <b>tags</b>, <b>user</b>, <b>usertags</b>.</li> <li>Coordination <i>command</i>s: <br/> <b>owner</b>, <b>noowner</b>|<b>disown</b>, <b>claim</b>, <b>unclaim</b>.</li> <li>Blast radius control <i>command</i>s: <br/> <b>package</b>, <b>limit</b>.</li>
</ul><h3>Compose Quoted Reply With In-Line Bug Changes</h3><p>bts reply bug-no[#msg-no] , command [#comment] [command [#comment]]...</p><h3>Act on Bugs from MUA or Message Context</h3><p>bts context , commands ... &lt; bug-message.eml</p><h3>Read Bugs (Web or E-Mail)</h3><p>bts show|bugs bug-selection...</p><h3>Prepare to Work Offline</h3><p>bts cache|cleancache bug-selection...</p><h3>Manage $EMAIL Subscription</h3><p>bts subscribe|unsubscribe bug-number</p><h3>Contribute to Spam Fighting</h3><p>bts reportspam|spamreport bug-number...</p><h3>Scripting</h3><ul> <li>List matching bug numbers: <br/> <b>bts select</b> <i>bug-selection</i>...</li> <li>Fetch Live Bug Status: <br/> <b>bts status</b> <i>bug-number</i></li> <li>List bugs in local cache (for shell completion): <br/> <b>bts listcachedbugs</b></li>
</ul><h3>About <b>bts</b>(1)</h3><p>bts version|help</p><h2>EXAMPLE</h2> <h3>Change bugs</h3>
<pre> $ bts severity 69042 normal
 $ bts merge 69042 43233
 $ bts retitle 69042 This is a better bug description
</pre> <h3>Many changes at once (new implicit bug syntax)</h3>
<pre> $ bts severity 69042 normal , merge with 43233 , retitle Another title
</pre> <h3>Many changes at once (classic syntax)</h3>
<pre> $ bts severity 69042 normal , merge it 43233 , retitle it Another title
 $ bts severity 69042 normal , merge -1 43233 , retitle -1 Another title
</pre> <h3>Read complete bug report discussion</h3>
<pre> $ bts show 69042         # in a browser
 $ bts show --mbox 69042  # in a mailreader - all messages
</pre> <h3>List bugs</h3>
<pre> $ bts show wget          # all bugs in a package
 $ bts show from:$EMAIL   # reported by you
</pre> <h3>Read all mails for several bugs</h3>
<pre> $ bts show --mbox             # in packages maintained by you
 $ bts show --mbox deb@e.mail  # .. or someone else's
 $ bts show --mbox src:wget    # in a source package
</pre> <h3>Reply to bug</h3>
<pre> $ bts reply 43233            # reply to bug no. 43233
 $ bts reply 43233 , done     # .. and add pseudoheader to close
 $ bts done 43233 , reply     # .. other way around also works
 # Quote a message
 $ bts reply 43233#15         # reply to bug no. 43233 quoting message 15
 $ bts reply 43233#15 , done  # .. and add Control: pseudoheader to close
</pre> <h3>Reply to bug on stdin, i.e. from command-line mailreader (MUA)</h3>
<pre> | bts reply -                  # reply and quote piped bug message
 | bts reply - , close          #.. and close bug
 | bts severity normal , close  #.. 'reply -' is implied inside supported MUA
</pre>
<p>Hint: &quot;|&quot; indicates to run from (neo)mutt &lt;<b>pipe-entry</b>&gt; command (&quot;<b>|</b>&quot; key).</p> <h3>Change bug from command-line mailreader</h3>
<pre> | bts context , retitle 'flub: Does not nub!' , reassign flub
</pre> <h3>Show Bug selected from command-line mailreader</h3>
<pre> | bts context , status
 | bts context , show
 | bts show                 # 'context' is implied in supported MUA
 | bts subscribe
</pre>
<p>Hint: selecting several bugs/messages (&lt;tag-prefix&gt;&lt;pipe-message&gt; in (neo)mutt) is supported for (only) some commands. See &quot;COMMANDS&quot;.</p> <h3>Subscribe $EMAIL to a bug:</h3>
<pre> $ bts subscribe 69042
</pre> <h3>List selected bugs - for scripting:</h3>
<pre> $ bugs=$(bts select src:libc6)
 $ for bug in $bugs; do echo $bug needs fixing; done
</pre> <h2>DESCRIPTION</h2>
<p><b>bts</b> is the command-line interface for Debian's Bug Tracking System (BTS). It is intended for use by Debian contributors and if you're reading this that means <i>*you*</i>.</p>
<p><b>bts</b> helps make the many common tasks involving bugs in Debian more convenien and enhances your workflow with offline capabilities through local caching.</p> <h3>Contributing to Bugs</h3>
<p>Debian invites <i>everyone</i> to contribute by reporting, analyzing, replying to and triaging bugs -- without the need for permission or so much as an account.</p>
<p>A standard e-mail address (see <i>$EMAIL</i><i></i>) and a willingness to learn and collaborate is all that's needed to participate.</p>
<p>That being said we ask you to use <b>bts</b> and the BTS in general responsibly. Start by subscribing to packages (<b>pts-subscribe</b>(1)) or particular bugs of interest to you (&quot;bts subscribe 69042&quot;). Try to observe other Debian contributors' working conventions. The Debian Mentors community &lt;https://wiki.debian.org/DebianMentors&gt; is happy to help if you have questions.</p>
<p>You can find more on how we work at &lt;https://wiki.debian.org/BugTriage&gt; and &lt;https://wiki.debian.org/BugReport/WorkingOn&gt;.</p>
<p>Mistakes happen, but consider that other busy volunteers may have to use time they could otherwise spend fixing bugs to help you clean them up.</p>
<p>To learn from other people in an in-person setting you may find a Bug Squashing Party or more general Debian Event to attend near you: &lt;https://wiki.debian.org/BSP&gt;, &lt;https://wiki.debian.org/DebianEvents&gt;.</p> <h3>Workflows</h3>
<p><b>bts</b> supports reading bugs in a web- or e-mail-based worflow, but to make changes <b>bts</b> will always send e-mail to a BTS <i>service</i> e-mail address (<i>service</i><b>@bugs</b><b>.debian.org</b>).</p>
<p>The web-based workflow supports both graphical and command-line browsers. While graphical browsers such as firefox or chromium may be familiar, you should consider traditional command-line browsers such as <b><a href="/docs/linux/man/1-w3m/">w3m</a></b>(1) or <b><a href="/docs/linux/man/1-lynx/">lynx</a></b>(1) for allowing a more focused workflow without context switches out of your terminal.</p>
<p>The software running the Debian BTS, &quot;Debbugs&quot;, has first-class support for these browsers being from the same era of computing.</p>
<p>To make reading and changing bugs enjoyable a highly configurable command-line e-mail client (MUA) such as <b><a href="/docs/linux/man/1-mutt/">mutt</a></b>(1), <b><a href="/docs/linux/man/1-neomutt/">neomutt</a></b>(1) or <b>aerc</b>(1) is recommended. By using <b>bts reply</b> and <b>bts context</b> together with your MUA's pipe command you can make full use of <b>bts</b> without so much as leaving your MUA. WARNING: Terminal mailing can be *highly* addictive.</p> <h3>E-Mail Processing</h3>
<p>Being E-Mail BTS change requests are asynchrounous and may take considerable time to get through anti-spam measures. You should expect up to half an hour of delay when making your first change.</p>
<p>You will receive an acknowledgment mail from the BTS when the changes are accepted. You can file ACK messages into a folder for mail delivery troubleshooting purposes (check the <b>X-Debian-PR-Message:</b> header for automated filtering) or suppress them using <b>--no-ack</b> or <b>BTS_SUPPRESS_ACKS</b>=yes.</p> <h3>Sending E-Mail</h3>
<p>To get started with <b>bts</b> right now use <b>--smtp-reportbug</b> to send emails exclusively to BTS addresses without having to worry about configuration until you need more.</p>
<p>Once you want to send mail directly to wider internet destinations outside BTS mail addresses (for CC'ing people) <b>bts</b> supports the following:</p>
<ul> <li>interactive command-line E-Mail clients (MUAs): <b>mutt</b>, <b>neomutt</b> and <b>aerc</b> using <b>--mutt</b>,</li> <li>connecting directly to an SMTP server using <b>--smtp-host</b>,</li> <li>system mailer (<b>sendmail</b> compatible) (see <b>--sendmail</b>)</li>
</ul> <h3>Control Commands</h3>
<p>The commands used by <b>bts</b> mirror Debbugs control commands but with support for abbreviations, more relaxed syntax and helpful local validation and cross-checking of the current bug state on the BTS server.</p>
<p>Debbugs control reference: &lt;https://www.debian.org/Bugs/server-control&gt;</p>
<p><b>bts</b> is also less strict about what constitutes a valid bug number. For example the following are understood:</p>

<pre> $ bts severity Bug#85942 normal
 $ bts severity \#85942 normal
</pre>
<p>In the latter command a POSIX shell will interpret the hash (&quot;#&quot;) as starting a a comment since it's not in the middle of a shellword, so you need to quote or escape it it as we've done here.</p>
<p><b>bts</b> allows you to abbreviate commands to the shortest unique substring. It understands &quot;bts cl 85942&quot; as an alias for the &quot;close&quot; command.</p> <h3>Control Command Comments</h3>
<p>It is possible to add comments to BTS control commands to explain why the changes were made:</p>

<pre> $ bts severity 30321 normal \#Not as severe as claimed
</pre>
<p>Note that POSIX shells will remove these comments unless the hash &quot;#&quot; comment character is escaped with a backslash as we've done above or quoted with single '' or double quotes &quot;&quot; as below.</p>

<pre> $ bts severity 30321 normal '# Still not all that severe'
</pre>
<p>Generally speaking it's preferred to use the <b>reply</b> command to include &quot;Control&quot; pseudoheaders in your response to the bug report instead. However including comments can still be useful in that context to document what you want to achieve to other contributors in complex cases.</p> <h3>Multiple Commands</h3>
<p>You can send multiple commands in a single e-mail by separating them with a period or comma, like so:</p>

<pre> $ bts severity 95672 normal , done 96642 0.38-7 \#Fixed by fix-it.patch
</pre>
<p>It is important the commas are surrounded by whitespace so your shell passes them to <b>bts</b> as distinct arguments.</p>

<pre> $ bts severity 95672 normal , merge 95672 95673 \#they are the same!
</pre> <h3>Consistency Checks</h3>
<p>Many commands support internal and online consistency checks. For example:</p>
<ul> <li><b>fixed</b>, <b>found</b>: complain when the record that's being made already exists in the BTS,</li> <li><b>notfixed</b>, <b>notfound</b>: complain when the record being removed doesn't exist,</li> <li><b>done</b>: checks whether the bug is alread marked 'done',</li> <li><b>archive</b>, <b>unarchive</b>: check whether the bug is already/not yet archived.</li>
</ul>
<p>When multiple commands all checks must succeed before any email is sent so you may fearlessly iterate on <b>bts</b> commands.</p>
<p>Many of the checks involve fetching online information from the BTS. Use <b>--offline</b> to disable these. Purely <b>bts</b> internal consistency checks such as marking the same bug as <b>done</b> twice cannot be bypassed this way.</p> <h3>The Implicit Bug</h3>
<p>To refer to the last mentioned bug number minus one &quot;-1&quot; may be used. The deprecated alias &quot;it&quot; is also allowed. For example you could write:</p>

<pre> $ bts severity 95672 wishlist , retitle -1 bts: please add a foo option
</pre>
<p>Alternatively you can also omit the bug number entirely as long as the resulting usage is unambigous, i.e. the argument(s) don't look like bug-numbers.</p>

<pre> $ bts done 95672 , fixed 0.1-3
</pre>
<p>Every command allows at least one keyword of <b>to</b>/<b>by</b>/<b>from</b>/<b>with</b>/<b>since</b>/<b>email</b>/<b>+</b>/<b>-</b>/<b>=</b> (see <b>COMMANDS</b>) to disambiguate the meaning.</p>
<p>Commands that take multiple bug numbers (<b>assign</b>/<b>merge</b>/<b>blocked</b>) require the use of a keyword to omit the implicit bug argument, but it is optional for other commands.</p>

<pre> $ bts reopen 95672 , merge with 123456   # is equivalent to:
 $ bts reopen 95672 , merge -1 123456
 $ bts reopen 95672 , blocked by 123456   # is equivalent to:
 $ bts reopen 95672 , blocked -1 123456
</pre>
<p>When the <b>clone</b> command is involved the meaning of -1 can become confusing. Below we allocate -1 as a &quot;new ID&quot; instead of using it to refer to the previously mentioned bug number 95672. Consequently:</p>

<pre> $ bts done 95672 , clone to -1 -2        # is equivalent to:
 $ bts done 95672 , clone 95672 to -1 -2
</pre>
<p>and similarly</p>

<pre> $ bts done 95672 , clone -1 -1 -2        # expands to:
 $ bts done 95672 , clone 95672 -1 -2
</pre>
<p>Further, after the <b>clone -1</b> command '<b>-1</b>' no longer refers to the implicit bug number, but rather the number newly allocated by the BTS server. You can use '<b>it</b>' or the keyword syntax to disambiguate.</p>

<pre> $ bts clone 95672 to -1 -2 , done        # expands to:
 $ bts clone 95672 to -1 -2 , done 95672
</pre>
<p>whereas</p>

<pre> $ bts clone 95672 to -1 -2 , done -1     # is already fully expanded.
</pre> <h2>OPTIONS</h2>
<p><b>bts</b> examines the <b>devscripts</b> configuration files as described below. Command-line options override the configuration file settings as you'd expect.</p>
<dl> 
<dt>Workflow Mode Options</dt> 
<dd>See also &quot;Workflows&quot; in <b>DESCRIPTION</b>.</dd>
</dl> <dl> 
<dt><b>-o</b>, <b>--offline</b></dt> 
<dd>Make <b>bts</b> use cached bugs for the <b>show</b> and <b>bugs</b> commands, if a cache is available for the requested data. See the <b>cache</b> command, below for information on setting up a cache.</dd> 
<dt><b>--online</b>, <b>--no-offline</b></dt> 
<dd>Opposite of <b>--offline</b>; overrides any configuration file directive to work offline.</dd> 
<dt><b>-m</b>|<b>--mail</b>|<b>--mbox</b></dt> 
<dd>Use command-line e-mail workflow for reading bugs and sending change request emails. When asked to display bugs invoke a mail reader (<b>--mailreader</b>, <b>BTS_MAIL_READER</b>). When sending emails default to composing in a command-line email client (<b>--mutt</b>, <b>BTS_MUTT_COMMAND</b>).</dd> 
<dt><b>-w</b>|<b>--web</b></dt> 
<dd>Use web workflow for reading bugs. Opposite of <b>--mail</b>. When asked to display bugs use a web-browser (<i>$BROWSER</i><i></i> or <b><a href="/docs/linux/man/1-sensible-browser/">sensible-browser</a></b>(1)).</dd>
</dl> 
<dl> 
<dt><b>-n</b>, <b>--no-action</b></dt> 
<dd>Do not send emails but print them to standard output.</dd> 
<dt><b>--cache</b>, <b>--no-cache</b></dt> 
<dd>Should we attempt to cache new versions of BTS pages when performing <b>show</b>/<b>bugs</b> commands? Default is to cache.</dd> 
<dt><b>--cache-mode=</b>{<b>min</b>|<b>mbox</b>|<b>full</b>}</dt> 
<dd>When running a <b>bts cache</b> command, should we only mirror the basic bug (<b>min</b>), or should we also mirror the mbox version (<b>mbox</b>), or should we mirror the whole thing, including the mbox and the boring attachments to the BTS bug pages and the acknowledgement emails (<b>full</b>)? Default is <b>min</b>.</dd> 
<dt><b>--cache-delay=</b><i>seconds</i></dt> 
<dd>Time in seconds to delay between each download, to avoid hammering the BTS web server. Default is 0 seconds.</dd> 
<dt><b>--mailreader=</b><i>COMMAND</i></dt> 
<dd>A (shell) command invoked to read a bug mailbox. <p>The <i>COMMAND</i> must contain the replacement marker &quot;<b>%s</b><b></b>&quot; which is expanded to path to an mbox file.</p> <p>Default depends on mailreaders available on the system. See <b>BTS_MAIL_READER</b> config option.</p> </dd> 
<dt><b>--cc-addr=</b><i>CC_EMAIL_ADDRESS</i></dt> 
<dd>Send carbon copies to a list of users. <i>CC_EMAIL_ADDRESS</i> should be a comma-separated list of email addresses. Multiple options add more CCs.</dd> 
<dt><b>--use-default-cc</b></dt> 
<dd>Add the addresses specified in the configuration file option <b>BTS_DEFAULT_CC</b> to the list specified using <b>--cc-addr</b>. This is the default.</dd> 
<dt><b>--no-use-default-cc</b></dt> 
<dd>Do not add addresses specified in <b>BTS_DEFAULT_CC</b> to the carbon copy list.</dd> 
<dt><b>--sendmail=</b><i>SENDMAILCMD</i></dt> 
<dd>Specify the system mailer (<b>sendmail</b> compatible) command to use for sending email. <p>The command will be split on white space and will not be passed to a shell. Default is <i>/usr/sbin/sendmail</i>. The <b>-t</b> option will be automatically added if the command is <i>/usr/sbin/sendmail</i> or <i>/usr/sbin/exim*</i>. For other mailers, if they require a <b>-t</b> option, this must be included in the <i>SENDMAILCMD</i>, for example: <b>--sendmail=&quot;/usr/sbin/mymailer -t&quot;</b>.</p> <p>Conflicts with explicit <b>--mutt</b>, <b>--smtp-hots</b> and <b>--smtp-reportbug</b>. Overrides implicit <b>--mutt</b> and <b>BTS_SMTP_HOST</b>.</p> </dd> 
<dt><b>--mutt</b></dt> 
<dd>Use interactive command line mail client (<b>BTS_MUTT_COMMAND</b>) for sending of mails instead of SMTP (<b>--smtp-host</b>) or system mailer (<b>--sendmail</b>). <p>Note that one of <b>$DEBEMAIL</b><b></b> or <b></b><b>$EMAIL</b><b></b> must be set in the environment in order to use <b>mutt</b> to send emails.</p> <p>If <b>--mutt</b> is given <b>--interactive</b> and <b>--force-interactive</b> are ineffective.</p> <p><b>--mutt</b> is implied when <b>bts</b> is invoked from inside a command-line mail client as determined by $_ (see <b>BTS_MUTT_COMMAND</b> for detailed logic) and e-mail workflow is active (<b>--mail</b>, <b>BTS_WORKFLOW=mail</b>).</p> </dd> 
<dt><b>--no-mutt</b></dt> 
<dd>Cancel implicit or explicit <b>--mutt</b> reverting to sending with SMTP or system mailer instead.</dd> 
<dt><b>--soap-timeout=</b><i>SECONDS</i></dt> 
<dd>Timeout when fetching bug status information from the BTS in <b>--online</b> mode. <p>Defaults to 5 seconds when <b>--interactive</b> or <b>--mutt</b> are active; 30 seconds otherwise (<b>--no-interactive</b>).</p> </dd> 
<dt><b>--smtp-host=</b><i>SMTPHOST</i></dt> 
<dd>Specify an SMTP host. If given, <b>bts</b> will send mail by talking directly to this SMTP host rather than by invoking a <b>sendmail</b> command. <p>The host name may be followed by a colon (&quot;:&quot;) and a port number in order to use a port other than the default. It may also begin with &quot;ssmtp://&quot; or &quot;smtps://&quot; to indicate that SMTPS should be used.</p> <p>If SMTPS not specified, <b>bts</b> will still try to use STARTTLS if it's advertised by the SMTP host.</p> <p>Note that one of <b>$DEBEMAIL</b><b></b> or <b></b><b>$EMAIL</b><b></b> must be set in the environment in order to use direct SMTP connections to send emails.</p> <p>Conflicts with <b>--mutt</b> and <b>--sendmail</b>. Overridden by <b>--smtp-reportbug</b>.</p> </dd> 
<dt><b>--smtp-reportbug</b></dt> 
<dd>Use the the reportbug.debian.org SMTP server to send bug reports and change requests (no account registration or authentication needed). <p>Equivalent to <b>--smtp-host=reportbug.debian.org:587 --interactive</b>.</p> <p>Note that reportbug.debian.org is rate limited to a small number of mails per hour and only email destined for bugs.debian.org is accepted. Consequently using <b>--cc-addr</b>, <b>BTS_DEFAULT_CC</b>, <b>reply</b> or <b>reassign</b> commands will likeley cause mails to be rejected while sending.</p> </dd> 
<dt><b>--smtp-username=</b><i>USERNAME</i>, <b>--smtp-password=</b><i>PASSWORD</i></dt> 
<dd>Specify the credentials to use when connecting to the SMTP server specified by <b>--smtp-host</b>. If the server does not require authentication then these options should not be used. <p>If a username is specified but not a password, <b>bts</b> will prompt for the password before sending the mail.</p> </dd> 
<dt><b>--smtp-helo=</b><i>HELO</i></dt> 
<dd>Specify the name to use in the <i>HELO</i> command when connecting to the SMTP server; defaults to the contents of the file <i>/etc/mailname</i>, if it exists. <p>Note that some SMTP servers may reject the use of a <i>HELO</i> which either does not resolve or does not appear to belong to the host using it.</p> </dd> 
<dt><b>--bts-server</b></dt> 
<dd>Use a debbugs server other than the default https://bugs.debian.org.</dd> 
<dt><b>-f</b>, <b>--force-refresh</b></dt> 
<dd>Download a bug report again, even if it does not appear to have changed since the last <b>cache</b> command. Useful if a <b>--cache-mode=full</b> is requested for the first time (otherwise unchanged bug reports will not be downloaded again, even if the boring bits have not been downloaded).</dd> 
<dt><b>--no-force-refresh</b></dt> 
<dd>Suppress any configuration file <b>--force-refresh</b> option.</dd> 
<dt><b>--only-new</b></dt> 
<dd>Download only new bugs when caching. Do not check for updates in bugs we already have.</dd> 
<dt><b>--include-resolved</b></dt> 
<dd>When caching bug reports, include those that are marked as resolved. This is the default behaviour.</dd> 
<dt><b>--no-include-resolved</b></dt> 
<dd>Reverse the behaviour of the previous option. That is, do not cache bugs that are marked as resolved.</dd> 
<dt><b>--no-ack</b></dt> 
<dd>Suppress acknowledgment mails from the BTS. Note that this will only affect the copies of messages CCed to bugs, not those sent to the control bot.</dd> 
<dt><b>--ack</b></dt> 
<dd>Do not suppress acknowledgement mails. This is the default behaviour.</dd> 
<dt><b>-i</b>, <b>--interactive</b></dt> 
<dd>Before sending an e-mail, display the content and allow it to be edited, or the sending cancelled.</dd> 
<dt><b>--force-interactive</b></dt> 
<dd>Force interactive editing immediately. Similar to <b>--interactive</b>, except editor is spawned before the send/cancel/edit prompt.</dd> 
<dt><b>--no-interactive</b></dt> 
<dd>Immediately send bug change request e-mails without confirmation. <p>This is the default behaviour except if <b>--mutt</b> is implicitly active and for some commands which require composing a written reply (<b>done</b>, <b>reply</b>).</p> </dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>When running <b>bts cache</b>, only display information about newly cached pages, not messages saying already cached. If this option is specified twice, only output error messages (to stderr).</dd> 
<dt><b>--no-conf</b>, <b>--noconf</b></dt> 
<dd>Do not read any configuration files. This can only be used as the first option given on the command-line.</dd>
</dl> <h2>COMMANDS</h2>
<p>For full details about the commands, see the BTS documentation. &lt;https://www.debian.org/Bugs/server-control&gt;</p>
<dl> 
<dt><b>bugs</b> [<i>options</i>] [<i>bug_number</i> | <i>package</i> | <i>maintainer</i> | <b>:</b> ] [<i>opt</i><b>=</b><i>val</i> ...]</dt> 
 
<dt><b>show</b> [<i>options</i>] [<i>bug number</i> | <i>package</i> | <i>maintainer</i> | <b>:</b> ] [<i>opt</i><b>=</b><i>val</i> ...]</dt> 
 
<dt><b>bugs</b> [<i>options</i>] [<b>src:</b><i>package</i> | <b>from:</b><i>submitter</i>] [<i>opt</i><b>=</b><i>val</i> ...]</dt> 
 
<dt><b>show</b> [<i>options</i>] [<b>src:</b><i>package</i> | <b>from:</b><i>submitter</i>] [<i>opt</i><b>=</b><i>val</i> ...]</dt> 
 
<dt><b>bugs</b> [<i>options</i>] [<b>tag:</b><i>tag</i> | <b>usertag:</b><i>tag</i> ] [<i>opt</i><b>=</b><i>val</i> ...]</dt> 
 
<dt><b>show</b> [<i>options</i>] [<b>tag:</b><i>tag</i> | <b>usertag:</b><i>tag</i> ] [<i>opt</i><b>=</b><i>val</i> ...]</dt> 
 
<dt><b>bugs</b> [<b>release-critical</b> | <b>release-critical/</b>... | <b>RC</b>]</dt> 
 
<dt><b>show</b> [<b>release-critical</b> | <b>release-critical/</b>... | <b>RC</b>]</dt> 
<dd>Display selected bugs in a web browser (default or <b>--web</b>) or in a mail reader when <b>--mbox</b> is given. <p>Options that may be specified after the <b>bugs</b> sub-command in addition to or instead of options at the start of the command-line are: <b>-o</b>/<b>--offline</b>/<b>--online</b>, <b>-m</b>/<b>--mbox</b>, <b>--mailreader</b> and <b>--</b>[<b>no-</b>]<b>cache</b>. These are described earlier in this manpage. If either the <b>-o</b> or <b>--offline</b> option is used, or there is already an up-to-date copy in the local cache, the cached version will be used.</p> <p>When using <b>--mbox</b> reading more than one bug report's mails at once using the argument syntax described below is possible.</p> <p>The meanings of the possible arguments are as follows:</p> </dd>
</dl> <dl> 
<dt>(none)</dt> 
<dd>If nothing is specified, <b>bts bugs</b> will display your bugs, assuming that either <b>DEBEMAIL</b> or <b>EMAIL</b> (examined in that order) is set to the appropriate email address.</dd> 
<dt><i>bug_number</i></dt> 
<dd>Display bug number <i>bug_number</i>.</dd> 
<dt><i>package</i></dt> 
<dd>Display the bugs for the package <i>package</i>.</dd> 
<dt><b>src:</b><i>package</i></dt> 
<dd>Display the bugs for the source package <i>package</i>.</dd> 
<dt><i>maintainer</i></dt> 
<dd>Display the bugs for the maintainer email address <i>maintainer</i>.</dd> 
<dt><b>from:</b><i>submitter</i></dt> 
<dd>Display the bugs for the submitter email address <i>submitter</i>.</dd> 
<dt><b>tag:</b><i>tag</i></dt> 
<dd>Display the bugs which are tagged with <i>tag</i>.</dd> 
<dt><b>usertag:</b><i>tag</i></dt> 
<dd>Display the bugs which are tagged with usertag <i>tag</i>. See the BTS documentation for more information on usertags. This will require the use of a <b>users=</b><i>email</i> option.</dd> 
<dt><b>:</b></dt> 
<dd>Details of the bug tracking system itself, along with a bug-request page with more options than this script, can be found on https://bugs.debian.org/. This page itself will be opened if the command 'bts bugs :' is used.</dd> 
<dt><b>release-critical</b>, <b>RC</b></dt> 
<dd>Display the front page of the release-critical pages on the BTS. This is a synonym for https://bugs.debian.org/release-critical/index.html. It is also possible to say release-critical/debian/main.html and the like. RC is a synonym for release-critical/other/all.html.</dd>
</dl> <p>After the argument specifying what to display, you can optionally specify options to use to format the page or change what it displayed. These are passed to the BTS in the URL downloaded. For example, pass dist=stable to see bugs affecting the stable version of a package, version=1.0 to see bugs affecting that version of a package, or reverse=yes to display newest messages first in a bug log.</p>
<p>If caching has been enabled (that is, <b>--no-cache</b> has not been used, and <b>BTS_CACHE</b> has not been set to <b>no</b>), then any page requested by <b>bts show</b> will automatically be cached, and be available offline thereafter. Pages which are automatically cached in this way will be deleted on subsequent &quot;<b>bts show</b>|<b>bugs</b>|<b>cache</b>&quot; invocations if they have not been accessed in 30 days. Warning: on a filesystem mounted with the &quot;noatime&quot; option, running &quot;<b>bts show</b>|<b>bugs</b>&quot; does not update the cache files' access times; a cached bug will then be subject to auto-cleaning 30 days after its initial download, even if it has been accessed in the meantime.</p>
<p>Other <b>bts</b> commands following on the command-line will be executed after sensible-browser has quit. With most post modern graphical browsers (firefox, chromium) will exit immediately, but when using a terminal browser <b>bts</b> wait for you to quit it before continuing command execution.</p>
<p>The desired browser can be specified and configured by setting the <b>BROWSER</b> environment variable. See <b><a href="/docs/linux/man/1-sensible-browser/">sensible-browser</a></b>(1).</p>
<p>The value of <b>BROWSER</b> may consist of a colon-separated series of browser command parts. These should be tried in order until one succeeds. Each command part may optionally contain the string <b>%s</b><b></b>; if it does, the URL to be viewed is substituted there. If a command part does not contain <b></b><b>%s</b><b></b>, the browser is to be launched as if the URL had been supplied as its first argument. The string <b>%%</b> must be substituted as a single %.</p>
<p>Rationale: We need to be able to specify multiple browser commands so programs obeying this convention can do the right thing in either X or console environments, trying X first. Specifying multiple commands may also be useful for people who share files like <i>.profile</i> across multiple systems. We need <b>%s</b><b></b> because some popular browsers have remote-invocation syntax that requires it. Unless <b>%%</b> reduces to %, it won't be possible to have a literal <b></b><b>%s</b><b></b> in the string.</p> <dl> 
<dt><b>select</b> [<i>key</i><b>:</b><i>value</i> ...]</dt> 
<dd>Uses the SOAP interface to output a list of bugs which match the given selection requirements. <p>The following keys are allowed, and may be given multiple times.</p> </dd>
</dl> <dl> 
<dt><b>package</b></dt> 
<dd>Binary package name.</dd> 
<dt><b>source</b></dt> 
<dd>Source package name.</dd> 
<dt><b>maintainer</b></dt> 
<dd>E-mail address of the maintainer.</dd> 
<dt><b>submitter</b></dt> 
<dd>E-mail address of the submitter.</dd> 
<dt><b>severity</b></dt> 
<dd>Bug severity.</dd> 
<dt><b>status</b></dt> 
<dd>Completion status of the bug. One of <b>open</b>, <b>done</b>, or <b>forwarded</b>.</dd> 
<dt><b>tag</b></dt> 
<dd>Tags applied to the bug. If <b>users</b> is specified, may include usertags in addition to the standard tags.</dd> 
<dt><b>owner</b></dt> 
<dd>Bug's owner.</dd> 
<dt><b>correspondent</b></dt> 
<dd>Address of someone who sent mail to the log.</dd> 
<dt><b>affects</b></dt> 
<dd>Bugs which affect this package.</dd> 
<dt><b>bugs</b></dt> 
<dd>List of bugs to search within.</dd> 
<dt><b>users</b></dt> 
<dd>Users to use when looking up usertags.</dd> 
<dt><b>archive</b></dt> 
<dd>Whether to search archived bugs or normal bugs; defaults to <b>0</b> (i.e. only search normal bugs). As a special case, if archive is <b>both</b>, both archived and unarchived bugs are returned.</dd>
</dl> <p>For example, to select the set of bugs submitted by jrandomdeveloper@example.com and tagged <b>wontfix</b>, one would use</p>
<p>bts select submitter:jrandomdeveloper@example.com tag:wontfix</p>
<p>If a key is used multiple times then the set of bugs selected includes those matching any of the supplied values; for example</p>
<p>bts select package:foo severity:wishlist severity:minor</p>
<p>returns all bugs of package foo with either wishlist or minor severity.</p> <dl> 
<dt><b>status</b> [<i>bug</i> | <b>file:</b><i>file</i> | <b>fields:</b><i>field</i>[<b>,</b><i>field</i> ...] | <b>verbose</b>] ...</dt> 
<dd>Uses the SOAP interface to output status information for the given bugs (or as read from the listed files -- use <b>-</b> to indicate STDIN). <p>By default, all populated fields for a bug are displayed.</p> <p>If <b>verbose</b> is given, empty fields will also be displayed.</p> <p>If <b>fields</b> is given, only those fields will be displayed. No validity checking is performed on any specified fields.</p> </dd> 
<dt><b>reply</b> [<i>bug</i> | <i>bug-number</i><b>#</b><i>message-no</i> | <b>-</b>]</dt> 
<dd>Compose a reply to a bug BTS including bug changes. <p>A draft is prepared, quoting <i>message-no</i> or the latest non-automated message taken from either 1) the <i>bug-number</i>'s online MBOX message archive or 2) the MBOX or single raw email message written to standard input (<b>-</b>).</p> <p>All other bug change commands given are included in the mail as pseudoheader lines -- mostly '<b>Control:</b>' but more idiomatic headers <b>bts</b> knows about may be used instead.</p> <p>A <b>reply</b> command reading from STDIN is executed implicitly before other commands when <b>bts</b> is invoked from a supported MUA (see <b>--mutt</b>). The implicit command is cancelled when an explicit <b>reply</b>, <b>context</b>, <b>show</b>|<b>bugs</b> or <b>status</b> command is present.</p> </dd> 
<dt><b>context</b></dt> 
<dd>Read email or MBOX from stdin to establish implicit bug context. <p>Similar to <b>reply</b> but for sending plain control@ messages without including a written rationale.</p> </dd> 
<dt><b>clone</b> [<i>bug</i>] [<b>to</b>] <i>new_ID</i> [<i>new_ID</i> ...]</dt> 
<dd>The <b>clone</b> command duplicates a <i>bug</i> report. <p>It is useful in the case where a single report actually indicates that multiple distinct bugs have occurred. &quot;New IDs&quot; are negative numbers, separated by spaces, which may be used in subsequent control commands to refer to the newly duplicated bugs. A new report is generated for each new ID.</p> </dd> 
<dt><b>done</b> [<i>bug</i>] [<b>in</b>|<b>by</b>|<b>since</b>] [<i>version</i>]</dt> 
 
<dt><b>close</b> [<i>bug</i>] [<b>in</b>|<b>by</b>|<b>since</b>] [<i>version</i>]</dt> 
<dd>Indicate no further action is expected on <i>bug</i>. <p>Changes <i>bug</i>'s completion state to &quot;done&quot;, closing it for now. Optionally add a version tracking record that it was <b>fixed</b> in <i>version</i>.</p> <p>The BTS will record who completed a <i>bug</i>. You can see this in the bug status 'done' field:</p>  <pre>    $ bts status 123456 fields:done
    </pre> <p>The <b>done</b> command always asks you to compose a mail interactively. Please document why the bug is being closed in your message.</p> <p>While you should specify which <i>version</i> of the package fixed the bug if possible you can also do this later with the <b>fixed</b> command.</p> <p>Bugs which remain closed for about a month without email activity are archived (made read-only). Use <b>unarchive</b> to undo this.</p> <p>Closed, but non-archived bugs can be reopened with the <b>found</b> command.</p> </dd> 
<dt><b>reopen</b> [<i>bug</i>] [<i>submitter</i>]</dt> 
<dd>(Deprecated) Record that a <i>bug</i> previously marked <b>done</b> should be acted upon again by the maintainer. Optionally change <i>submitter</i> -- unclear why you'd want to do this here. <p>Clears all <b>fixed</b> version tracking records only if <i>bug</i> is currently closed -- not very predictable behaviour and it is somewhat rude.</p> <p>Instead prefer the more predictable <b>found</b> command (without arguments) if you really want to do this, but also consider the more respectful approach documented there.</p> </dd> 
<dt><b>archive</b> [<i>bug</i>]</dt> 
<dd>Archive a <i>bug</i> that has previously been archived but is currently not. The <i>bug</i> must fulfill all of the requirements for archiving with the exception of those that are time-based.</dd> 
<dt><b>unarchive</b> [<i>bug</i>]</dt> 
<dd>Unarchive a <i>bug</i> that is currently archived.</dd> 
<dt><b>retitle</b> [<i>bug</i>] <i>title</i></dt> 
<dd>Change the <i>title</i> of the <i>bug</i>.</dd> 
<dt><b>summary</b> [<i>bug</i>] [<i>messagenum</i>]</dt> 
<dd>Select a message number that should be used as the summary of a <i>bug</i>. <p>If no message number is given, the summary is cleared.</p> </dd> 
<dt><b>submitter</b> [<i>bug</i> ...] <i>submitter-email</i></dt> 
<dd>Change the submitter mail address of a <i>bug</i> or a number of bugs, with <b>!</b> meaning the BTS should use the mail address of the change request e-mail message.</dd> 
<dt><b>assign</b> [<i>bug</i> ...] [<b>to</b>] <i>package</i>[<b>,</b><i>package</i> ...] [<i>version</i>]</dt> 
 
<dt><b>reassign</b> [<i>bug</i> ...] [<b>to</b>] <i>package</i>[<b>,</b><i>package</i> ...] [<i>version</i>]</dt> 
<dd>Change the assigned <i>package</i> set for all <i>bug</i>s given. This indicates all the specified bugs are presumed to need fixing in one of these packages. <p>Clears all existing version tracking records (<b>found</b> and <b>fixed</b>) for each <i>bug</i>. If the optional <i>version</i> is given a 'found' record for the new packages is added. If the affected version is is not yet known use the <b>found</b> command once an analysis is available.</p> <p>If other packages are merely receiving unactionable reports use the <b>affects</b> command to make the <i>bug</i> show up in their bug listings.</p> <p>If the bug is likeley to need individual fixes across several packages you should instead <b>clone</b> the bug and <b>reassign</b> the clone to the other package(s). For example:</p>  <pre> $ bts clone 69042 to -1 , assign -1 to other-package
    </pre> <p>The command adds the maintainers of the new package to CC if <b>--mutt</b> or <b>--force-interactive</b> are active.</p> </dd> 
<dt><b>found</b> [<i>bug</i>] [in] [<i>source-package</i><b>/</b>]<i>version</i></dt> 
<dd>Add a version tracking record to indicate <i>bug</i> was found to be present in the given <i>version</i> of the binary package to which <i>bug</i> is currently assigned or <i>source-package</i> if given. <p>This implicitly changes <i>bug</i>'s completion state to not <b>done</b> indicating it should be acted upon by the maintainer unless <i>version</i> is less than the current highest fixed version on record, see:</p>  <pre>    $ bts status 123456 fields:fixed_versions
    </pre> </dd> 
<dt><b>found</b> [<i>bug</i>]</dt> 
<dd>(Expert) Clear all <b>fixed</b> version tracking records in <i>bug</i> and change it's completion state to indicate that it is not <b>done</b> and should be acted upon my the maintainer -- this is somewhat rude so you better be sure. <p>To be respectful consider using the <b>reply</b> command and appeal to the maintainer for why they should still act on the bug. You can simultaniously use additional <b>found</b> commands to record which <i>version</i>s you can demonstrate to be affected in the BTS.</p> </dd> 
<dt><b>notfound</b> [<i>bug</i>] [<b>in</b>] [<i>source-package</i><b>/</b>]<i>version</i></dt> 
<dd>Remove a mistaken record that <i>bug</i> is present in the given <i>version</i> of the binary package to which it is currently assigned or <i>source-package</i> if given. <p>Do not use this if changes were actively made in Debian to address <i>bug</i>. Use <b>done</b> or <b>fixed</b> instead as appropriate.</p> <p>Version tracking records for a bug are cleared entirely by the <b>reassign</b> command.</p> </dd> 
<dt><b>fixed</b> [<i>bug</i>] [<b>in</b>|<b>by</b>|<b>since</b>] [<i>source-package</i><b>/</b>]<i>version</i></dt> 
<dd>Add a version tracking record to indicate a closed <i>bug</i> was also fixed in <i>version</i> of the binary package <i>bug</i> is currently assigned to or <i>source-package</i> if given. <p>This does not affect <i>bug</i>'s completion state. Use the <b>done</b> command to indicate no further action is expected on a bug instead.</p> </dd> 
<dt><b>notfixed</b> [<i>bug</i>] [<b>in</b>|<b>by</b>|<b>since</b>] [<i>source-package</i><b>/</b>]<i>version</i></dt> 
<dd>Remove an erroniosly added version tracking record for <i>bug</i> being fixed in the given <i>version</i> of the binary package to which it currently assigned or <i>source-package</i> if given. <p>This does not affect <i>bug</i>'s completion state. Use the <b>found</b> command to reopen a bug that was erroniously marked <b>done</b> and <b>fixed</b> in <i>version</i>.</p> <p>If the bug is not assigned to the correct package use the <b>reassign</b> command instead which also removes all version tracking records.</p> <p>Note: <b>notfixed</b> is equivalent to the sequence of commands &quot;<b>found</b> <i>bug</i> <i>version</i>&quot;, &quot;<b>notfound</b> <i>bug</i> <i>version</i>&quot;.</p> </dd> 
<dt><b>block</b> [<i>bug</i>] [<b>by</b>|<b>with</b>] <i>blocker-bug</i> [<i>blocker-bug</i> ...]</dt> 
 
<dt><b>blocked</b> [<i>bug</i>] [<b>by</b>|<b>with</b>] <i>blocker-bug</i> [<i>blocker-bug</i> ...]</dt> 
<dd>Record that a <i>bug</i> is blocked from being fixed by a set of other blocker-bugs.</dd> 
<dt><b>unblock</b> [<i>bug</i>] [<b>from</b>|<b>with</b>|<b>by</b>] <i>blocker-bug</i> [<i>blocker-bug</i> ...]</dt> 
<dd>Remove records that <i>bug</i> is blocked from being fixed by each of the blocker bugs.</dd> 
<dt><b>merge</b> [<i>bug</i>] [<b>with</b>] <i>bug</i> [<i>bug</i> ...]</dt> 
<dd>Merge a set of bugs together.</dd> 
<dt><b>forcemerge</b> [<i>bug</i>] [<b>with</b>] <i>bug</i> [<i>bug</i> ...]</dt> 
<dd>Forcibly merge a set of bugs together. The first <i>bug</i> listed is the master bug, and its settings (those which must be equal in a normal <b>merge</b>) are assigned to the bugs listed next.</dd> 
<dt><b>unmerge</b> [<i>bug</i>]</dt> 
<dd>Unmerge a <i>bug</i>.</dd> 
<dt><b>tag</b> [<i>bug</i>] [<b>+</b>|<b>-</b>|<b>=</b>] <i>tag</i> [<i>tag</i> ...]</dt> 
 
<dt><b>tags</b> [<i>bug</i>] [<b>+</b>|<b>-</b>|<b>=</b>] <i>tag</i> [<i>tag</i> ...]</dt> 
<dd>Add or remove a <i>tag</i>s on a <i>bug</i>. The tag must be from the predefined list of valid tags below or abbreviated to a unique substring of one.</dd>
</dl> <dl> 
<dt>Abbreviations</dt> 
<dd>Using <b>fixed</b> will set the tag <b>fixed</b>, not <b>fixed-upstream</b>. However <b>fix</b> would not be acceptable.</dd> 
<dt>Multiple tags</dt> 
<dd>Operating on several tags in one command is possible. The <b>+</b> or <b>-</b> operators define whether subsequent tags are added or removed.</dd> 
<dt>Adding and removing</dt> 
<dd>The <b>tag</b> command defaults to adding tags (<b>+</b>) while the <b>tags</b> command will currently complain if none of <b>+</b>/<b>-</b>/<b>=</b> are specified. In a future release (Forky+1) the 'tags' default operation will change to overriding the tags set (<b>=</b>). <p>At least one tag must be specified, unless the <b>=</b> flag is used. The command below will remove all tags from the specified <i>bug</i>.</p>  <pre> $ bts tags &lt;bug&gt; =
    </pre> </dd> 
<dt>CCs</dt> 
<dd>Adding or removing the <b>security</b> tag will add &quot;team@security.debian.org&quot; to the CC list of the control email.</dd> 
<dt>Avaliable tags</dt> 
<dd>The list of valid tags and their significance is available at &lt;https://www.debian.org/Bugs/Developer#tags&gt;. The current valid tags are: <p>patch, wontfix, moreinfo, unreproducible, fixed, help, security, upstream, pending, d-i, confirmed, ipv6, lfs, fixed-upstream, l10n, newcomer, a11y, ftbfs</p> <p>There is also a tag for each release of Debian since &quot;potato&quot;. Note that this list may be out of date, see the website for the most up to date source.</p> </dd> 
<dt>Examples</dt> 
<dd> <pre> # Add moreinfo tag
 $ bts tag 123456 moreinfo
 $ bts tag 123456 +moreinfo
 $ bts tag 123456 + moreinfo
 # Add fixed, remove wontfix and unreproducible tags
 $ bts tag 123456 +fixed -wontfix -unreproducible
 $ bts tag 123456 +fixed -wontfix  unreproducible
 # Clear tag list
 $ bts tags 123456 =
    </pre> </dd>
</dl> 
<dl> 
<dt><b>affects</b> [<i>bug</i>] [<b>+</b>|<b>-</b>|<b>=</b>] <i>package</i> [<i>package</i> ...]</dt> 
<dd>Record that a <i>bug</i> affects a <i>package</i> other than the bug's assigned package. <p>The given <i>bug</i> will be listed in the affected <i>package</i>'s bug list. This should generally be used where the <i>bug</i> is severe enough to cause multiple reports from users to be assigned to the wrong package. At least one <i>package</i> must be specified, unless the <b>=</b> flag is used. The command</p>  <pre> $ bts affects &lt;bug&gt; =
    </pre> <p>will remove all indications that <i>bug</i> affects other packages.</p> </dd> 
<dt><b>user</b> <i>email</i></dt> 
<dd>Specify a user <i>email</i> address before using the <b>usertags</b> command.</dd> 
<dt><b>usertag</b> [<i>bug</i>] [<b>+</b>|<b>-</b>|<b>=</b>] [<i>freeform-tag</i> ...]</dt> 
 
<dt><b>usertags</b> [<i>bug</i>] [<b>+</b>|<b>-</b>|<b>=</b>] [<i>freeform-tag</i> ...]</dt> 
<dd>Mirrors <b>tags</b> command, but with freeform tags namespaced by preceding <b>user</b> command or $EMAIL/$DEBEMAIL (in that order) from the environment. <p>Add or remove freeform &quot;usertags&quot; on a <i>bug</i>. The name of <i>freeform-tag</i>s must be exact, there is no pre-defined list of valid tag names unlike with the <b>tags</b> command.</p> <p>See <b>tags</b> command for detailed usage. TODO: check usage is exactly the same regarding '+moreinfo' vs '+ moreinfo'.</p> </dd> 
<dt><b>claim</b> [<i>bug</i>] [for] [<i>claim</i>]</dt> 
<dd>Record that you have claimed a <i>bug</i> (e.g. for a bug squashing party). <i>claim</i> should be a unique token allowing the bugs you have claimed to be identified; an e-mail address is often used. <p>If no <i>claim</i> is specified, the environment variable <b>DEBEMAIL</b> or <b>EMAIL</b> (checked in that order) is used.</p> <p>See &lt;https://lists.debian.org/msgid-search/20050908170731.GA20584@cyan.localnet&gt;.</p> </dd> 
<dt><b>unclaim</b> [<i>bug</i>] [<b>for</b>] [<i>claim</i>]</dt> 
<dd>Remove the record that you have claimed a bug. <p>If no <i>claim</i> is specified, the environment variable <b>DEBEMAIL</b> or <b>EMAIL</b> (checked in that order) is used.</p> </dd> 
<dt><b>severity</b> [<i>bug</i>] <i>severity</i></dt> 
<dd>Change the <i>severity</i> of a <i>bug</i>. Available severities are: <b>wishlist</b>, <b>minor</b>, <b>normal</b>, <b>important</b>, <b>serious</b>, <b>grave</b>, <b>critical</b>. The severity may be abbreviated to any unique substring.</dd> 
<dt><b>forwarded</b> [<i>bug</i>] <i>address</i></dt> 
<dd>Mark the <i>bug</i> as forwarded to the given <i>address</i> (usually an email address or a URL for an upstream bug tracker).</dd> 
<dt><b>notforwarded</b> [<i>bug</i>]</dt> 
<dd>Mark a <i>bug</i> as not forwarded.</dd> 
<dt><b>package</b> [<i>package</i> ...]</dt> 
<dd>The following commands will only apply to bugs against the listed <i>package</i>s; this acts as a safety mechanism for the BTS. If no packages are listed, this check is turned off again.</dd> 
<dt><b>limit</b> [<i>key</i>[<b>:</b><i>value</i>]] ...</dt> 
<dd>The following commands will only apply to bugs which meet the specified criterion; this acts as a safety mechanism for the BTS. If no <i>value</i>s are listed, the limits for that <i>key</i> are turned off again. If no <i>key</i>s are specified, all limits are reset.</dd>
</dl> <dl> 
<dt><b>submitter</b></dt> 
<dd>E-mail address of the submitter.</dd> 
<dt><b>date</b></dt> 
<dd>Date the bug was submitted.</dd> 
<dt><b>subject</b></dt> 
<dd>Subject of the bug.</dd> 
<dt><b>msgid</b></dt> 
<dd>Message-id of the initial bug report.</dd> 
<dt><b>package</b></dt> 
<dd>Binary package name.</dd> 
<dt><b>source</b></dt> 
<dd>Source package name.</dd> 
<dt><b>tag</b></dt> 
<dd>Tags applied to the bug.</dd> 
<dt><b>severity</b></dt> 
<dd>Bug severity.</dd> 
<dt><b>owner</b></dt> 
<dd>Bug's owner.</dd> 
<dt><b>affects</b></dt> 
<dd>Bugs affecting this package.</dd> 
<dt><b>archive</b></dt> 
<dd>Whether to search archived bugs or normal bugs; defaults to <b>0</b> (i.e. only search normal bugs). As a special case, if archive is <b>both</b>, both archived and unarchived bugs are returned.</dd>
</dl> <p>For example, to limit the set of bugs affected by the subsequent control commands to those submitted by jrandomdeveloper@example.com and tagged <b>wontfix</b>, one would use</p>
<p>bts limit submitter:jrandomdeveloper@example.com tag:wontfix</p>
<p>If a key is used multiple times then the set of bugs selected includes those matching any of the supplied values; for example</p>
<p>bts limit package:foo severity:wishlist severity:minor</p>
<p>only applies the subsequent control commands to bugs of package foo with either <b>wishlist</b> or <b>minor</b> severity.</p> <dl> 
<dt><b>owner</b> [<i>bug</i>] <i>owner-email</i></dt> 
<dd>Change the &quot;owner&quot; address of a <i>bug</i>, with <b>!</b> meaning &quot;use the address on the current email as the new owner address&quot;. <p>The owner of a bug accepts responsibility for dealing with it.</p> </dd> 
<dt><b>noowner</b> [<i>bug</i>]</dt> 
 
<dt><b>disown</b> [<i>bug</i>]</dt> 
<dd>Mark a bug as having no &quot;owner&quot;.</dd> 
<dt><b>subscribe</b> [<i>bug</i>] [<b>email</b>] [<i>email</i>]</dt> 
<dd>Subscribe the given <i>email</i> address to the specified <i>bug</i> reports. <p>If no email address is specified, the environment variable <b>DEBEMAIL</b> or <b>EMAIL</b> (in that order) is used. If those are not set, or <b>!</b> is given as email address, your mail system will determine the address used.</p> <p>After executing this command, you will be sent a subscription confirmation to which you have to reply. When subscribed to a bug report, you receive all relevant emails and notifications.</p> <p>Use the <b>unsubscribe</b> command to undo the subscription.</p> </dd> 
<dt><b>unsubscribe</b> [<i>bug</i> ...] [<b>email</b>] [<i>email</i>]</dt> 
<dd>Unsubscribe the given email address from the specified <i>bug</i> reports. <p>As with subscribe above, if no email address is specified, the environment variables <b>DEBEMAIL</b> or <b>EMAIL</b> (in that order) is used. If those are not set, or <b>!</b> is given as email address, your mail system will determine the address used.</p> <p>You will receive an unsubscription confirmation to which you need to reply for the unsubscription to be effectiv.</p> <p>Currently there is no self-service mechanism to list all your subscriptions or to unsubscribe from all bugs. Contact the Debian Listmaster Team &lt;https://wiki.debian.org/Teams/ListMaster&gt; who are responsible for the bug subscription infrastructure.</p> </dd> 
<dt><b>spamreport</b> [<i>bug</i>] ...</dt> 
 
<dt><b>reportspam</b> [<i>bug</i>] ...</dt> 
<dd>Record that <i>bug</i> constains SPAM messages. A Debian contributor will review the bug log and remove the offending message(s).</dd> 
<dt><b>cache</b> [<i>options</i>] [<i>maint_email</i> | <i>pkg</i> | <b>src:</b><i>pkg</i> | <b>from:</b><i>submitter</i>]</dt> 
 
<dt><b>cache</b> [<i>options</i>] [<b>release-critical</b> | <b>release-critical/</b>... | <b>RC</b>]</dt> 
<dd>Generate or update a cache of bug reports for the given email address or package. By default it downloads all bugs belonging to the email address in the <b>DEBEMAIL</b> environment variable (or the <b>EMAIL</b> environment variable if <b>DEBEMAIL</b> is unset). This command may be repeated to cache bugs belonging to several people or packages. If multiple packages or addresses are supplied, bugs belonging to any of the arguments will be cached; those belonging to more than one of the arguments will only be downloaded once. The cached bugs are stored in <i>$XDG_CACHE_HOME</i><i>/devscripts/bts/</i> or, if <b>XDG_CACHE_HOME</b> is not set, in <i>~/.cache/devscripts/bts/</i>. <p>You can use the cached bugs with the <b>-o</b> switch. For example:</p>  <pre>  bts -o bugs
  bts -o show 12345
    </pre> <p>Also, <b>bts</b> will update the files in it in a piecemeal fashion as it downloads information from the BTS using the <b>show</b> command. You might thus set up the cache, and update the whole thing once a week, while letting the automatic cache updates update the bugs you frequently refer to during the week.</p> <p>Some options affect the behaviour of the <b>cache</b> command. The first is the setting of <b>--cache-mode</b>, which controls how much <b>bts</b> downloads of the referenced links from the bug page, including boring bits such as the acknowledgement emails, emails to the control bot, and the mbox version of the bug report. It can take three values: <b>min</b> (the minimum), <b>mbox</b> (download the minimum plus the mbox version of the bug report) or <b>full</b> (the whole works). The second is <b>--force-refresh</b> or <b>-f</b>, which forces the download, even if the cached bug report is up-to-date. The <b>--include-resolved</b> option indicates whether bug reports marked as resolved should be downloaded during caching.</p> <p>Each of these is configurable from the configuration file, as described below. They may also be specified after the <b>cache</b> command as well as at the start of the command-line.</p> <p>Finally, <b>-q</b> or <b>--quiet</b> will suppress messages about caches being up-to-date, and giving the option twice will suppress all cache messages (except for error messages).</p> <p>Beware of caching RC, though: it will take a LONG time! (With 1000+ RC bugs and a delay of 5 seconds between bugs, you're looking at a minimum of 1.5 hours, and probably significantly more than that.)</p> </dd> 
<dt><b>cleancache</b> <i>package</i> | <b>src:</b><i>package</i> | <i>maintainer</i></dt> 
 
<dt><b>cleancache from:</b><i>submitter</i> | <b>tag:</b><i>tag</i> | <b>usertag:</b><i>tag</i> | <i>number</i> | <b>ALL</b></dt> 
<dd>Clean the cache for the specified <i>package</i>, <i>maintainer</i>, etc., as described above for the <b>bugs</b> command, or clean the entire cache if <b>ALL</b> is specified. This is useful if you are going to have permanent network access or if the database has become corrupted for some reason. Note that for safety, this command does not default to the value of <b>DEBEMAIL</b> or <b>EMAIL</b>.</dd> 
<dt><b>listcachedbugs</b> [<i>number</i>]</dt> 
<dd>List cached bug ids (intended to support bash completion). The optional number argument restricts the list to those bug ids that start with that number.</dd> 
<dt><b>version</b></dt> 
<dd>Display version and copyright information.</dd> 
<dt><b>help</b></dt> 
<dd>Display a short summary of commands, suspiciously similar to parts of this man page.</dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><b>DEBEMAIL</b></dt> 
<dd>If this is set, the From: line in the email will be set to use this email address instead of your normal email address (as would be determined by <b>mail</b>).</dd> 
<dt><b>DEBFULLNAME</b></dt> 
<dd>If <b>DEBEMAIL</b> is set, <b>DEBFULLNAME</b> is examined to determine the full name to use; if this is not set, <b>bts</b> attempts to determine a name from your <i>passwd</i> entry.</dd> 
<dt><b>BROWSER</b></dt> 
<dd>If set, it specifies the browser to use for the <b>show</b> and <b>bugs</b> options. See <b>sensible-brower</b>(1).</dd>
</dl> <h2>CONFIGURATION VARIABLES</h2>
<p>The two configuration files <i>/etc/devscripts.conf</i> and <i>~/.devscripts</i> are sourced by a shell in that order to set configuration variables. Command-line options can be used to override configuration file settings. Environment variable settings are ignored for this purpose. The currently recognised variables are:</p>
<dl> 
<dt><b>BTS_OFFLINE</b></dt> 
<dd>If this is set to <b>yes</b>, then it is the same as the <b>--offline</b> command line parameter being used. Only has an effect on the <b>show</b> and <b>bugs</b> commands. The default is <b>no</b>. See the description of the <b>show</b> command above for more information.</dd> 
<dt><b>BTS_CACHE</b></dt> 
<dd>If this is set to <b>no</b>, then it is the same as the <b>--no-cache</b> command line parameter being used. Only has an effect on the <b>show</b> and <b>bug</b> commands. The default is <b>yes</b>. Again, see the <b>show</b> command above for more information.</dd> 
<dt><b>BTS_CACHE_MODE=</b>{<b>min</b>,<b>mbox</b>,<b>full</b>}</dt> 
<dd>How much of the BTS should we mirror when we are asked to cache something? Just the minimum, or also the mbox or the whole thing? The default is <b>min</b>, and it has the same meaning as the <b>--cache-mode</b> command-line parameter. Only has an effect on the cache. See the <b>cache</b> command for more information.</dd> 
<dt><b>BTS_FORCE_REFRESH</b></dt> 
<dd>If this is set to <b>yes</b>, then it is the same as the <b>--force-refresh</b> command-line parameter being used. Only has an effect on the <b>cache</b> command. The default is <b>no</b>. See the <b>cache</b> command for more information.</dd> 
<dt><b>BTS_WORKFLOW</b>={<b>mail</b>,<b>web</b>}</dt> 
<dd>Set the default <i>Workflow Mode</i>. Overridden by &quot;Workflow Mode Options&quot; <b>--mail</b> and <b>--web</b>, see <b>OPTIONS</b>. See also &quot;Workflows&quot; in <b>DESCRIPTION</b>. <p>When set to <b>mail</b> unlocks implicit enablement of <b>--mutt</b>.</p> </dd> 
<dt><b>BTS_MAIL_READER</b></dt> 
<dd>Interactive command-line mail client (MUA) to use for reading mailbox files when using the mail workflow (<b>--mail</b>, <b>BTS_WORKFLOW=mail</b>). <p>Default depends on mailreaders available on the system. The following are tried in order (first match wins):</p> </dd>
</dl> <ul> <li>A (supported) MUA <b>bts</b> is running inside of as determined by examining $_, the 'underscore' environment variable).</li> <li>'<b>mutt -f </b><b>%s</b>' -- if mutt is installed,</li> <li>'<b>neomutt -f </b><b>%s</b>' -- if neomutt is installed,</li> <li>'<b>aerc -I mbox:%s</b>' -- if <b>bts</b> is invoked from inside <b>aerc</b>,</li> <li>'<b>aerc mbox:%s</b>' -- if aerc is installed otherwise.</li>
</ul> <p>Can be overridden by <b>--mailreader</b> command-line option.</p>
<p>The '<b>%s</b><b></b>' is replaced by the path to an MBOX file.</p> <dl> 
<dt><b>BTS_MUTT_COMMAND</b></dt> 
<dd>Interactive command-line mail client (MUA) to use for interactively composing and sending mails when <b>--mutt</b> is active or implied. <p>Default depends on mail clients available on the system. The following are tried in order:</p> </dd>
</dl> <ul> <li>A supported MUA <b>bts</b> is running inside of as determined by examining $_, the 'underscore' environment variable).</li> <li>'<b>mutt -H </b><b>%s</b>' -- if mutt is installed,</li> <li>'<b>neomutt -H </b><b>%s</b>' -- if neomutt is installed,</li>
</ul> <p>The '<b>%s</b><b></b>' is replaced by the path to a raw draft email message file including headers.</p> <dl> 
<dt><b>BTS_SENDMAIL_COMMAND</b></dt> 
<dd>If this is set, specifies a <b>sendmail</b> command to use instead of <i>/usr/sbin/sendmail</i>. Same as the <b>--sendmail</b> command-line option.</dd> 
<dt><b>BTS_ONLY_NEW</b></dt> 
<dd>Download only new bugs when caching. Do not check for updates in bugs we already have. The default is <b>no</b>. Same as the <b>--only-new</b> command-line option.</dd> 
<dt><b>BTS_SMTP_HOST</b></dt> 
<dd>If this is set, specifies an SMTP host to use for sending mail rather than using the <b>sendmail</b> command. Same as the <b>--smtp-host</b> command-line option. <p>Note that this option takes priority over <b>BTS_SENDMAIL_COMMAND</b> if both are set, unless the <b>--sendmail</b> option is used.</p> </dd> 
<dt><b>BTS_SMTP_REPORTBUG</b></dt> 
<dd>If set to <b>yes</b> use Debian's open submission reportbug.debian.org SMTP server to send bug reports and change requests. No account registration or authentication is needed but submissions are rate-limited to a couple per hour. <p>If set to <b>yes</b> it is equivalent to setting both <b>BTS_SMTP_HOST</b>=reportbug.debian.org:587 and <b>BTS_INTERACTIVE</b>=yes.</p> </dd> 
<dt><b>BTS_SMTP_AUTH_USERNAME</b>, <b>BTS_SMTP_AUTH_PASSWORD</b></dt> 
<dd>If these options are set, then it is the same as the <b>--smtp-username</b> and <b>--smtp-password</b> options being used.</dd> 
<dt><b>BTS_SMTP_HELO</b></dt> 
<dd>Same as the <b>--smtp-helo</b> command-line option.</dd> 
<dt><b>BTS_INCLUDE_RESOLVED</b></dt> 
<dd>If this is set to <b>no</b>, then it is the same as the <b>--no-include-resolved</b> command-line parameter being used. Only has an effect on the <b>cache</b> command. The default is <b>yes</b>. See the <b>cache</b> command for more information.</dd> 
<dt><b>BTS_SUPPRESS_ACKS</b></dt> 
<dd>If this is set to <b>yes</b>, then it is the same as the <b>--no-ack</b> command line parameter being used. The default is <b>no</b>.</dd> 
<dt><b>BTS_INTERACTIVE</b></dt> 
<dd>If this is set to <b>yes</b> or <b>force</b>, then it is the same as the <b>--interactive</b> or <b>--force-interactive</b> command-line parameter being used. The default is <b>no</b>.</dd> 
<dt><b>BTS_DEFAULT_CC</b></dt> 
<dd>Specify a list of e-mail addresses to which a carbon copy of the generated e-mail to the control bot should automatically be sent.</dd> 
<dt><b>BTS_SERVER</b></dt> 
<dd>Specify the name of a debbugs server which should be used instead of https://bugs.debian.org.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Please see &lt;https://www.debian.org/Bugs/server-control&gt; for more details on how to control the BTS using emails and &lt;https://www.debian.org/Bugs/&gt; for more information about the BTS.</p>
<p><b>querybts</b>(1), <b>reportbug</b>(1), <b>pts-subscribe</b>(1), <b>devscripts.conf</b>(5)</p> <h2>COPYRIGHT</h2>
<p>This program is Copyright (C) 2001-2003 by Joey Hess &lt;joeyh@debian.org&gt;. Many modifications have been made, Copyright (C) 2002-2005 Julian Gilbey &lt;jdg@debian.org&gt; and Copyright (C) 2007 Josh Triplett &lt;josh@freedesktop.org&gt;.</p>
<p>It is licensed under the terms of the GPL, either version 2 of the License, or (at your option) any later version.</p>
