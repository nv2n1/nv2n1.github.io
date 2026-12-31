---

title: "maildrop(1)"
name: "maildrop"
section: "1"
letter: "m"
url: "/docs/linux/man/1-maildrop/"
description: "maildrop – mail delivery filter/agent"
---

<p>maildrop – mail delivery filter/agent</p> <h2>SYNOPSIS</h2>
<p>maildrop [option...] [-d user] [arg...]</p><p>maildrop [option...] [filename] [arg...]</p><h2>DESCRIPTION</h2>
<p><b>maildrop</b> is a replacement local mail delivery agent that includes a mail filtering language. The system administrator can either replace the existing mail delivery agent with <b>maildrop</b>, or users may run <b>maildrop</b> using the 'forward to program' mechanism of the existing mail delivery agent.</p>
<p><b>maildrop</b> first reads the E-mail message on standard input. Trailing carriage return characters are automatically stripped. An E-mail message consists of header lines, followed by a blank line, followed by the contents of the message.</p>
<p><b>maildrop</b> does not accept an mbox-style From_ line before the first header line. <b>maildrop</b> does not accept leading empty lines before the first non-blank header line. If the message can possibly start with empty lines, and a From_ line, use <b>reformail -f0</b> to remove any initial empty lines, and replace a From_ line with a proper “Return-Path:” header; then pipe it to <b>maildrop</b>.</p>
<p>If the file /etc/maildroprc exists, mail delivery or mail filtering instructions are read from that file. <b>maildrop</b>'s delivery/filtering instructions may direct <b>maildrop</b> to save the message in specific mailbox, discard it, return it to sender, or forward it to a different E-mail address.</p>
<p>If /etc/maildroprc does not exist, or its mail delivery instructions do not completely dispose of this message, <b>maildrop</b> then reads the mail delivery instructions from $HOME/.mailfilter. If it doesn't exist, or its mail delivery instructions do not completely dispose of the message, <b>maildrop</b> then saves the E-mail message in the default mailbox.</p>
<p><b>maildrop</b> knows how to deliver mail to an standard mailbox files; it also knows how to deliver to maildirs. A maildir is a directory-based mail format used by the <b>Courier</b>[1] and Qmail mail servers. Many other mail servers also know how to read maildirs. When delivering to mailbox files, <b>maildrop</b> will lock the mailbox for the duration of the delivery.</p>
<p>This is the general mail delivery behavior. There are minor differences in behavior depending on <b>maildrop</b> delivery mode, which is determined based on how <b>maildrop</b> was started. <b>maildrop</b> uses three different primary operating modes:</p>
<p>Manual mode</p>
<p>A file containing filtering instructions - <i>filename</i> is specified as an argument to the <b>maildrop</b> command. <b>maildrop</b> reads this <i>filename</i> and follows the instructions in it. Unless the message is explicitly forwarded, bounced, deleted, or delivered to a specific mailbox, it will be delivered to the user's system mailbox.</p>
<p>Delivery mode</p>
<p><b>maildrop</b> is the mail server's mail delivery agent. <b>maildrop</b> runs in delivery mode when no <i>filename</i> is specified on the command line. <b>maildrop</b> changes the current directory to the user's home directory, then reads /etc/maildroprc, then $HOME/.mailfilter.</p>
<p>Embedded mode</p>
<p><b>maildrop</b> functions as a part of another application. The embedded mode is used by the <b>Courier</b>[1] mail server to integrate mail filtering directly into the process of receiving mail from a remote mail relay, thus rejecting unwanted mail before it is even accepted for local mail delivery. Embedded mode is used when either the -m, or the -M, option is specified, and is described below. See below for a more extensive description of the embedded mode.</p> <h2>SECURITY</h2>
<p>It is safe to install <b>maildrop</b> as a root setuid program. <b>The Courier mail server</b>[1] installs <b>maildrop</b> as a root setuid program by default, in order to be able to use <b>maildrop</b> in embedded mode. If root runs <b>maildrop</b> (or it is setuided to root) the <b>-d</b> option may be used to specify the message's recipient. <b>maildrop</b> immediately resets its userid to the one specified by the <b>-d</b> option. The user's $HOME/.mailfilter is read (if it exists), and the message is delivered to the indicated user.</p>
<p>The system administrator can configure <b>maildrop</b> to restrict the <b>-d</b> option for everyone except the mail system itself.</p>
<p>If in delivery mode the user's home directory has the sticky bit set, <b>maildrop</b> immediately terminates with an exit code of <b>EX_TEMPFAIL</b>, without doing anything. Mail servers interpret the <b>EX_TEMPFAIL</b> exit code as a request to reschedule the message for another delivery attempt later. Setting the sticky bit allows $HOME/.mailfilter to be edited while temporarily holding all incoming mail.</p>
<p><b>maildrop</b> also terminates with <b>EX_TEMPFAIL</b> if the user's home directory has world write permissions.</p>
<p><b>maildrop</b> immediately terminates with <b>EX_TEMPFAIL</b> if the filename is not owned by the user, or if it has any group or world permissions. This includes read permissions. The permissions on $HOME/.mailfilter may only include read and write privileges to the user.</p>
<p>When using the special embedded mode (see below) <b>maildrop</b> immediately terminates with the exit code set to <b>EX_TEMPFAIL</b> if $HOME/.mailfilters is not owned by the user, or if it has any group or world permissions.</p> <h2>TEMPORARY FILES</h2>
<p><b>maildrop</b> is heavily optimized and tries to use as little resources as possible. <b>maildrop</b> reads small messages into memory, then filters and/or delivers the message directly from memory. For larger messages, <b>maildrop</b> accesses the message directly from the file. If the standard input is not a file, <b>maildrop</b> writes the message to a temporary file, then accesses the message from the temporary file. The temporary file is automatically removed when the message is delivered.</p> <h2>OPTIONS</h2>
<p>-a</p>
<p>Makes the Courier Authentication Library usage mandatory, i.e. maildrop will throw a temporary error code if the call to the authlib mechanism fails for some reason, such as authdaemon being inaccessible.</p>
<p><br/>
<b>Note</b>
<br/>
This setting may already be the default, depending on maildrop's configuration.</p> <p>-A &quot;<i>Header: value</i>&quot;</p>
<p>Adds an additional header to the message. Specifying <i>-A &quot;Foo: Bar&quot;</i> effectively adds this header to the message being delivered.</p><p>The mail transport agent usually adds additional headers when delivering a message to a local mailbox. The way it's usually done is by the mail transport agent sending the message using a pipe to the local delivery agent - such as <b>maildrop</b> - and adding some additional headers in the process. Because <b>maildrop</b> receives the message from a pipe, <b>maildrop</b> must either save the message in memory or write the message into a temporary file.</p>
<p>The <b>-A</b> option enables the file containing the message to be provided to <b>maildrop</b> directly, as standard input, and the additional headers specified on the command line. Because the standard input is a file, <b>maildrop</b> will not need a temporary file. Multiple <b>-A</b> options may be specified.</p> <p>-d <i>user</i></p>
<p>Run <b>maildrop</b> in delivery mode for this user ID.</p><p>The system administrator may optionally restrict the <b>-d</b> option to be available to the mail system only, so it may not be available to you. In all cases, the <b>-d</b> option is allowed if <i>user</i> is the same user who is running <b>maildrop</b>. Also, for the <b>-d</b> option to work at all, <b>maildrop</b> must be executed by root, or <b>maildrop</b> must be a root-owned program with the setuid bit set. Absence of a filename on <b>maildrop</b>'s command line implies the <b>-d</b> option for the user running <b>maildrop</b>.</p>
<p>If <b>-d</b> is not specified, the first argument following all the options is a name of the file containing filtering instructions. The remaining arguments, if any, are assigned to the variables <i>$1</i>, <i>$2</i>, and so on (see <b>&quot;Environment&quot;</b>[2] and <b>&quot;Variable substitution&quot;</b>[3]).</p> <p>-f <i>address</i></p>
<p>Sets the FROM variable (message envelope sender) to <i>address</i>. The system administrator may optionally disable the <b>-f</b> option for users, so it may not be available to you.</p>
<p>-m</p>
<p>Run <b>maildrop</b> in embedded mode. It's possible to use both the <b>-m</b>, and the <b>-d</b> options, but it doesn't make much sense to do so. Even if you really wanted to run your message through someone else's .mailfilter, that .mailfilter probably has at least one instruction which is not allowed in the embedded mode.</p><p>The filename argument to <b>maildrop</b> should be specified. filename is a file that includes filtering instructions to be processed in embedded mode. The -m option is used for debugging filter files which are later placed in $HOME/.mailfilters, and used with the <b>-M</b> option.</p> <p>-M <i>filterfile</i></p>
<p>Run <b>maildrop</b> in a special embedded mode. The <b>-d</b> option is implied when <b>-M</b> is used, and if absent it defaults to the userid running <b>maildrop</b>.</p><p>All the requirements for the <b>-d</b> option apply. <b>maildrop</b> must either be executed by root, or the <b>maildrop</b> program must be owned by root with the setuid bit set. <b>maildrop</b> immediately gives up root privileges by changing its user ID to the one specified by <b>-d</b>, then reads $HOME/.mailfilters/<i>filterfile</i>. For security reasons the name of the file may not begin with a slash or include periods. <b>maildrop</b> is very paranoid: both $HOME/.mailfilters, and $HOME/.mailfilters/<i>filterfile</i> must be owned by the user, and may not have any group or world permissions.</p>
<p>The <b>-M</b> option allows for some friendly cooperation between the user running the application, and the user who provides a filter for the embedded mode. The user running the application can use someone else's canned filter and be assured that the filter is not going to run amok and start sending mail or create files all over the place. The user who provides the filter can be assured that the environment variables are clean, and that there are no surprises.</p>
<p><b>maildrop</b> supports the concept of &quot;default&quot; filter files. If the file specified by the <b>-M</b> option cannot be found in $HOME/.mailfilters, <b>maildrop</b> will try to open $HOME/.mailfilters/<i>filterfileprefix</i>-default. <i>filterfileprefix</i> is the initial part of <i>filterfile</i> up until the last '-' character in <i>filterfile</i>.</p>
<p>If $HOME/.mailfilters/<i>filterfileprefix</i>-default does not exist, and there are any other dashes left in <i>filterfileprefix</i>, maildrop removes the last dash and everything following it, then tries again.</p>
<p>As a last resort <b>maildrop</b> tries to open $HOME/.mailfilters/default.</p>
<p>For example, if the parameter to the <b>-M</b> option is <i>mailfilter-lists-maildrop</i>, <b>maildrop</b> will try to open the following files, in order:</p>

<p>Note that <b>maildrop</b> looks for -default files ONLY if <b>-M</b> is used.</p> <p>-D <i>uuu/ggg</i></p>
<p>This option is reserved for use by the version of <b>maildrop</b> that comes integrated with the <b>Courier mail server</b>[1].</p>
<p>-V <i>level</i></p>
<p>Initialize the <i>VERBOSE</i> variable to <i>level</i>. Because <b>maildrop</b> parses the entire file before running it, this option is used to produce debugging output in the parsing phase. Otherwise, if filename has syntax errors, then no debugging output is possible because the <i>VERBOSE</i> variable is not yet set.</p><p><b>-V</b> is ignored when <b>maildrop</b> runs in delivery mode.</p> <p>-w <i>N</i></p>
<p>The <b>-w N</b> option places a warning message into the maildir if the maildir has a quota setting, and after the message was successfully delivered the maildir was at least <i>N</i> percent full.</p>
<p>-W <i>filename</i></p>
<p>Copy the warning message from <i>filename</i>, or from /etc/quotawarnmsg if this option is not specified, with the addition of the &quot;Date:&quot; and &quot;Message-Id:&quot; headers. The warning is repeated every 24 hours (at least), until the maildir drops below <i>N</i> percent full.</p>
<p>-t <i>socket</i></p>
<p>This option is available if maildrop is compiled with optional Dovecot authentication support. <i>socket</i> specifies the location of Dovecot master authentication socket, for example /var/run/dovecot/auth-master.</p> <h2>DELIVERY MODE</h2>
<p>If a filename is not specified on the command line, or if the <b>-d</b> option is used, <b>maildrop</b> will run in delivery mode. In delivery mode, <b>maildrop</b> changes to the home directory of the user specified by the <b>-d</b> option (or the user who is running <b>maildrop</b> if the <b>-d</b> option was not given) and reads $HOME/.mailfilter for filtering instructions. $HOME/.mailfilter must be owned by the user, and have no group or global permissions (<b>maildrop</b> terminates if it does).</p>
<p>If $HOME/.mailfilter does not exist, <b>maildrop</b> will simply deliver the message to the user's mailbox.</p>
<p>If the file /etc/maildroprc exists, <b>maildrop</b> reads filtering instructions from this file first, before reading $HOME/.mailfilter. This allows the system administrator to provide global filtering instructions for all users.</p>

<p><br/>
<b>Note</b>
</p><p>/etc/maildroprc is read only in delivery mode.</p>
 <h2>VIRTUAL ACCOUNTS</h2>
<p>The <b>-d</b> option can also specify a name of a virtual account or mailbox. See the <b>makeuserdb</b>(1) manual page in the Courier Authentication library's documentation for more information.</p> <h2>EMBEDDED MODE</h2>
<p>The embedded mode is used when <b>maildrop</b>'s filtering abilities are desired, but no actual mail delivery is needed. In embedded mode <b>maildrop</b> is executed by another application, and <b>is passed the ‐m or the ‐M option.</b>[4] <b>maildrop</b> reads the message, then runs the filtering rules specified in filename.</p>
<p>filename may contain any filtering instructions EXCEPT the following:</p>
<p>` ... `</p>
<p>Text strings delimited by back-tick characters (run shell command) are not allowed.</p>
<p><b>cc</b>[5]</p>
<p>The <b>cc</b> command is not allowed in embedded mode.</p>
<p><b>dotlock</b>[6]</p>
<p>The <b>dotlock</b> command is not allowed in embedded mode.</p>
<p><b>flock</b>[7]</p>
<p>The <b>flock</b> command is not allowed in embedded mode.</p>
<p><b>gdbmopen</b>[8]</p>
<p>In embedded mode, GDBM databases may be opened only for reading.</p>
<p><b>log</b>[9]</p>
<p>The <b>log</b> command is not allowed in embedded mode.</p>
<p><b>logfile</b>[9]</p>
<p>The <b>logfile</b> command is not allowed in embedded mode.</p>
<p><b>system</b>[10]</p>
<p>The <b>system</b> command is not allowed in embedded mode.</p>
<p><b>to</b>[11]</p>
<p>The <b>to</b> command is not allowed in embedded mode.</p>
<p><b>xfilter</b>[12]</p>
<p>The <b>xfilter</b> command is not allowed in embedded mode.</p>
<p>Normally when the filename does not explicitly delivers a message, <b>maildrop</b> will deliver the message to the user's default mailbox. This is also disabled in embedded mode.</p>
<p>The filename may communicate with the parent application by using the <b>echo</b>[13] statement and the <i>EXITCODE</i> environment variable.</p> <h3>/etc/maildroprcs</h3>
<p>If <b>maildrop</b> encounters an <b>include</b>[14] statement where the filename starts with /etc/maildroprcs/, the normal restrictions for the embedded mode are suspended while executing the filter file in the /etc/maildroprcs directory. The restrictions are also suspended for any additional filter files that are included from /etc/maildroprcs. The restrictions resume once <b>maildrop</b> finishes executing the file from /etc/maildroprcs.</p>
<p>This allows the system administrator to have a controlled environment for running external commands (via the backticks, the <b>system</b>[10] or the <b>xfilter</b>[12] commands).</p>
<p>The name of the file may not contain any periods (so that a creative individual can't write <i>include &quot;/etc/maildroprcs/../../home/user/recipe&quot;</i>).</p>
<p>Before executing the commands in the /etc/maildroprcs file, <b>maildrop</b> automatically resets the following variables to their initial values: <i>DEFAULT</i>, <i>HOME</i>, <i>LOCKEXT</i>, <i>LOCKSLEEP</i>, <i>LOCKTIMEOUT</i>, <i>LOCKREFRESH</i>, <i>LOGNAME</i>, <i>PATH</i>, <i>SENDMAIL</i>, and <i>SHELL</i>. Please note that the previous values of these variables (if they were changed) will NOT be restored once <b>maildrop</b> finishes executing the commands from /etc/maildroprcs.</p> <h2>WATCHDOG TIMER</h2>
<p><b>maildrop</b> has a watchdog timer that attempts to abort runaway filtering. If filtering is not complete within a predefined time interval (defined by the system administrator, usually five minutes), <b>maildrop</b> terminates.</p> <h2>FILES</h2>
<p>/etc/passwd</p>
<p>Sets user's home directory, and related variables. If NIS/YP is install, that will be used as well.</p>
<p>/etc/maildroprc</p>
<p>Global filtering instructions for delivery mode.</p>
<p>/var/mail</p>
<p>System mailbox (actual directory defined by the system administrator).</p>
<p>/usr/sbin/sendmail</p>
<p>Program to forward mail (exact program defined by the system administrator).</p>
<p>$HOME/.mailfilter</p>
<p>Filtering instructions in delivery mode.</p>
<p>$HOME/.mailfilters</p>
<p>Directory containing files used in special embedded mode.</p> <h2>SEE ALSO</h2>
<p><b></b><b><a href="/docs/linux/man/1-lockmail/">lockmail</a></b>(1)[15], <b></b><b><a href="/docs/linux/man/7-maildropfilter/">maildropfilter</a></b>(7)[16], <b></b><b><a href="/docs/linux/man/1-makedat/">makedat</a></b>(1)[17], <b></b><b><a href="/docs/linux/man/7-maildropgdbm/">maildropgdbm</a></b>(7)[8], <b></b><b><a href="/docs/linux/man/7-maildropex/">maildropex</a></b>(7)[18], <b></b><b><a href="/docs/linux/man/1-reformail/">reformail</a></b>(1)[19], <b></b><b><a href="/docs/linux/man/1-makemime/">makemime</a></b>(1)[20], <b></b><b><a href="/docs/linux/man/1-reformime/">reformime</a></b>(1)[21], <b><a href="/docs/linux/man/1-egrep/">egrep</a></b>(1), <b><a href="/docs/linux/man/1-grep/">grep</a></b>(1), , <b></b><b>courier</b>(8)[22], <b>sendmail</b>(8).</p> <h2>AUTHOR</h2>
<p><b>Sam Varshavchik</b></p>
<p>Author</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Courier</dd>
</dl>
<p>https://www.courier-mta.org</p>
<dl> 
<dt> 2.</dt> 
<dd>&quot;Environment&quot;</dd>
</dl>
<p>http://www.courier-mta.org/maildrop/maildropfilter.html#environment</p>
<dl> 
<dt> 3.</dt> 
<dd>&quot;Variable substitution&quot;</dd>
</dl>
<p>http://www.courier-mta.org/maildrop/maildropfilter.html#varsubst</p>
<dl> 
<dt> 4.</dt> 
<dd>is passed the ‐m or the ‐M option.</dd>
</dl>
<p>http://www.courier-mta.org/maildrop/#options</p>
<dl> 
<dt> 5.</dt> 
<dd>cc</dd>
</dl>
<p>http://www.courier-mta.org/maildrop/maildropfilter.html#cc</p>
<dl> 
<dt> 6.</dt> 
<dd>dotlock</dd>
</dl>
<p>http://www.courier-mta.org/maildrop/maildropfilter.html#dotlock</p>
<dl> 
<dt> 7.</dt> 
<dd>flock</dd>
</dl>
<p>http://www.courier-mta.org/maildrop/maildropfilter.html#flock</p>
<dl> 
<dt> 8.</dt> 
<dd>gdbmopen</dd>
</dl>
<p>http://www.courier-mta.org/maildrop/maildropgdbm.html</p>
<dl> 
<dt> 9.</dt> 
<dd>log</dd>
</dl>
<p>http://www.courier-mta.org/maildrop/maildropfilter.html#log</p>
<dl> 
<dt>10.</dt> 
<dd>system</dd>
</dl>
<p>http://www.courier-mta.org/maildrop/maildropfilter.html#system</p>
<dl> 
<dt>11.</dt> 
<dd>to</dd>
</dl>
<p>http://www.courier-mta.org/maildrop/maildropfilter.html#to</p>
<dl> 
<dt>12.</dt> 
<dd>xfilter</dd>
</dl>
<p>http://www.courier-mta.org/maildrop/maildropfilter.html#xfilter</p>
<dl> 
<dt>13.</dt> 
<dd>echo</dd>
</dl>
<p>http://www.courier-mta.org/maildrop/maildropfilter.html#echo</p>
<dl> 
<dt>14.</dt> 
<dd>include</dd>
</dl>
<p>http://www.courier-mta.org/maildrop/maildropfilter.html#include</p>
<dl> 
<dt>15.</dt> 
<dd><b><a href="/docs/linux/man/1-lockmail/">lockmail</a></b>(1)</dd>
</dl>
<p>http://www.courier-mta.org/maildrop/lockmail.html</p>
<dl> 
<dt>16.</dt> 
<dd><b><a href="/docs/linux/man/7-maildropfilter/">maildropfilter</a></b>(7)</dd>
</dl>
<p>http://www.courier-mta.org/maildrop/maildropfilter.html</p>
<dl> 
<dt>17.</dt> 
<dd><b><a href="/docs/linux/man/1-makedat/">makedat</a></b>(1)</dd>
</dl>
<p>http://www.courier-mta.org/maildrop/makedat.html</p>
<dl> 
<dt>18.</dt> 
<dd><b><a href="/docs/linux/man/7-maildropex/">maildropex</a></b>(7)</dd>
</dl>
<p>http://www.courier-mta.org/maildrop/maildropex.html</p>
<dl> 
<dt>19.</dt> 
<dd><b><a href="/docs/linux/man/1-reformail/">reformail</a></b>(1)</dd>
</dl>
<p>http://www.courier-mta.org/maildrop/reformail.html</p>
<dl> 
<dt>20.</dt> 
<dd><b><a href="/docs/linux/man/1-makemime/">makemime</a></b>(1)</dd>
</dl>
<p>http://www.courier-mta.org/maildrop/makemime.html</p>
<dl> 
<dt>21.</dt> 
<dd><b><a href="/docs/linux/man/1-reformime/">reformime</a></b>(1)</dd>
</dl>
<p>http://www.courier-mta.org/maildrop/reformime.html</p>
<dl> 
<dt>22.</dt> 
<dd><b>courier</b>(8)</dd>
</dl>
<p>http://www.courier-mta.org/maildrop/courier.html</p>
