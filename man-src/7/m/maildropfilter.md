---

title: "maildropfilter(7)"
name: "maildropfilter"
section: "7"
letter: "m"
url: "/docs/linux/man/7-maildropfilter/"
description: "maildropfilter – maildrop's filtering language"
---

<p>maildropfilter – maildrop's filtering language</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/maildroprc, $HOME/.mailfilter, $HOME/.mailfilters/*, and friends...</code></pre><h2>DESCRIPTION</h2>
<p>This manual page describes the language used by <b>maildrop</b> to filter E-mail messages. The mail filtering instructions are read from a file. The language is loosely structured, it is based on pattern matching. The language has a distinct lexical and syntactical structure, very similar to Perl's, but it is important to note that it is not Perl, and is very different from Perl, in certain cases.</p>
<p>If the filtering instructions do not exist, <b>maildrop</b> delivers the message to the default mailbox without doing any additional processing, making it indistinguishable from the usual mail delivery agent.</p>
<p>It is important to note that <b>maildrop</b> reads and parses the filter file before doing anything. If there are any errors <b>maildrop</b> prints an error message, and terminates with the exit code set to <b>EX_TEMPFAIL</b>. A compliant mail transport agent should re-queue the message for a later delivery attempt. Hopefully, most simple syntax errors will not cause mail to be bounced back if the error is caught and fixed quickly.</p> <h3>Environment</h3>
<p><b>maildrop</b> uses variables to access and manipulate messages. Variables are arbitrary text accessed by referring to the name of the variable, such as <i>HOME</i>, or <i>DEFAULT</i>. Text is placed into a variable by using an assignment statement, such as:</p>
 <pre>FILE=&quot;IN.junk&quot;
	  </pre> <p>This statement puts the text &quot;IN.junk&quot; (without the quotes) into a variable whose name is <i>FILE</i>. Later, the contents of a variable are accessed by using the $ symbol and the name for the variable. For example:</p>
 <pre>to $FILE
	  </pre> <p>This will deliver the current message to the mailbox file (or a maildir directory) named &quot;IN.junk&quot;.</p>
<p><b>maildrop</b> initially creates variables from the environment variables of the operating system, UNLESS <b>maildrop</b> runs in delivery mode. Each operating system environment variable becomes a <b>maildrop</b> variable. When running in delivery mode, <b>maildrop</b> does not import the environment for security reasons, except for the environment variables that define the process locale (<i>LANG</i>, <i>LANGUAGE</i>, and <i>LC_</i><i></i><i>*</i>), which are still imported.</p>
<p>In all cases <b>maildrop</b> resets the following variables to their default values: <i>HOME</i>, <i>DEFAULT</i>, <i>SHELL</i>, <i>PATH</i>, <i>LOCKEXT</i>, <i>LOCKREFRESH</i>, <i>LOCKSLEEP</i>, <i>LOCKTIMEOUT</i>, <i>MAILDIRQUOTA</i>, <i>SENDMAIL</i> and <i>LOGNAME</i>.</p>
<p>There's one exception to this rule which applies to the version of <b>maildrop</b> that comes with the <b>Courier mail server</b>[1]. The following does not apply to the standalone version of <b>maildrop</b>: when running in delivery mode, if the <b>-d</b> flag was not used, or if it specifies the same userid as the one that's running <b>maildrop</b>: the following variables are automatically imported from the environment: <i>HOME</i>, <i>SHELL</i>, <i>LOGNAME</i> and <i>MAILDIRQUOTA</i>. These environment variables are initialized by the Courier mail server prior to running <b>maildrop</b>. Additionally, the initial value for the <i>DEFAULT</i> maildrop variable is imported from the <i>MAILDROPDEFAULT</i> environment variable. This is because the Courier mail server overloads the DEFAULT environment variable to store the defaulted portion of the local mailbox address. See the <b></b><b>dot-courier</b>(5)[2] man page in the Courier mail server distribution. You can get the Courier mail server's <i>DEFAULT</i> value by using the <b>import</b> command. Note, however, that this will clobber the old contents of <i>DEFAULT</i>, which is probably not what you want. The right way to do this would be something like this:</p>
 <pre>SAVEDEFAULT=$DEFAULT
import DEFAULT
LOCALDEFAULT=$DEFAULT
DEFAULT=$SAVEDEFAULT
	  </pre> <p>All internal variables are exported back as environment variables when <b>maildrop</b> runs an external command. Changes to internal variables, made by the filter file, are reflected in the exported environment.</p> <h3>Lexical structure</h3>
<p>Most whitespace is generally ignored. The # character introduces a comment running to the end of the line, which is also ignored. Unlike other mail filters, <b>maildrop</b> parses the filter file before taking any action with the message. If there are syntax errors in the file, <b>maildrop</b> displays an error message, and returns <b>EX_TEMPFAIL</b>. That should cause the mail message to remain in the queue, and, hopefully allow the problem to be corrected, without bouncing any mail.</p>

<p><br/>
<b>Note</b>
</p><p>In <b>maildrop</b>, the end of line is a lexical token. In order to continue a long statement on the next line, terminate the line with a backslash character.</p>
 <h3>Literal text</h3>
<p>Literal text in the <b>maildrop</b> filtering language is surrounded by either single or double quotes. In order to enter a single quote into a text literal surrounded by single quotes, or a double quote into a literal surrounded by double quotes, prefix it with a backslash character. Use two backslash characters characters to enter one backslash character in the text literal.</p>

<p><br/>
<b>Note</b>
</p><p>A backslash followed by either a backslash, or a matching quote, is the only situation where the backslash character is actually removed, leaving only the following character in the actual text literal. If a backslash character is followed by any other character, the backslash is NOT removed.</p>
 <p>Multiple text literals in a row are automatically concatenated, even if they use different quotes. For example:</p>
 <pre>FOOBAR=&quot;Foo&quot;'bar'
	  </pre> <p>This sets the variable <i>FOOBAR</i> to the text &quot;Foobar&quot;.</p> <h3>Variable substitution</h3>
<p>Variable substitution is performed on text literals that's surrounded by double quotation marks. The &quot;$&quot; character, followed by a variable name, is replaced by that variable's contents.</p>
 <pre>MAILBOX=&quot;$HOME/Mailbox&quot;
	  </pre> <p>This sets the variable <i>MAILBOX</i> to the contents of the variable <i>HOME</i> followed by &quot;/Mailbox&quot;. Variable names must begin with an uppercase letter, a lowercase letter, or an underscore. Following that, all letters, digits, and underscores are taken as a variable name, and its contents replace the $ sign, and the variable name. It is possible to access variables whose name includes other characters, by using braces as follows:</p>
 <pre>MAILBOX=&quot;${HOME-WORD}/Mailbox&quot;
	  </pre> <p>Inserts the contents of the <i>HOME-WORD</i> variable. If the variable does not exist, the empty text literal is used to replace the variable name. It is not possible to access variables whose names include the } character.</p>
<p>If the $ character is not followed by a left brace, letter, or an underscore, the $ character remains unmolested in the text literal. A backslash followed by the $ character results in a $ character in the text literal, without doing any variable substitution.</p>
<p>Variable substitution is not done in text literals which are surrounded by single quotes (apostrophes).</p> <h3>Command line arguments</h3>
<p><b>maildrop</b> initializes special variables: <i>$1</i>, <i>$2</i>, and so on, with additional parameters specified on the <b>maildrop</b> command line. A filter file may use those variables just like any other variables.</p> <h3>Predefined variables</h3>
<p>The following variables are automatically defined by <b>maildrop</b>. The default values for the following variables may be changed by the system administrator. For security reasons, the values of the following variables are always reset to their default values, and are never imported from the environment:</p>
<p><i>DEFAULT</i></p>
<p>The default mailbox to deliver the message to. If the filter file does not indicate a mailbox to deliver this message to, the message is delivered to this mailbox. The default mailbox is defined by the system administrator.</p>
<p><i>FROM</i></p>
<p>Message envelope sender. This is usually the same address as what appears in the From: header, but may not be. This information may or may not be available to <b>maildrop</b> on your system. The message envelope sender is usually specified with the <b>-f</b> option to <b>maildrop</b>. If the <b>-f</b> option is not given, <b>maildrop</b> looks for the Return-Path: header in the message. As the last resort, FROM defaults to “MAILER-DAEMON”. Note that <i>FROM</i> may be empty - the message envelope sender is empty for bounce messages.</p>
<p><i>HOME</i></p>
<p>Home directory of the user running <b>maildrop</b>.</p>
<p><i>HOSTNAME</i></p>
<p>Network name of the machine running maildrop. Obtained from <b><a href="/docs/linux/man/3-gethostname/">gethostname</a></b>(3).</p>
<p><i>LOCKEXT</i></p>
<p>Extension for dot-lock files (default: .lock).</p>
<p><i>LOCKREFRESH</i></p>
<p>Refresh interval, in seconds, for dot-locks (default: 15). When <b>maildrop</b> dot-locks a mailbox, <b>maildrop</b> tries to refresh the lock periodically in order to keep other programs from removing a stale dot-lock. This is only required if a dot-lock exists for a prolonged period of time, which should be discouraged anyway.</p>
<p><i>LOCKSLEEP</i></p>
<p>Number of seconds to wait to try again to create a dot-lock file, if one already exists (default: 5).</p>
<p><i>LOCKTIMEOUT</i></p>
<p>Number of seconds to wait before removing a stale dot-lock file (default: 60). If a dot-lock file still exists after <i>LOCKTIMEOUT</i> seconds, <b>maildrop</b> assumes that the process holding the lock no longer exists, and the dot-lock file can be safely removed. After removing the dot-lock file, <b>maildrop</b> waits <i>LOCKSLEEP</i> seconds before trying to create its own dot-lock file, in order to avoid a race condition with another process which is also trying to remove the same stale dot-lock, at the same time.</p>
<p><i>LOGNAME</i></p>
<p>Name of the user to who the message is being delivered.</p>
<p><i>MAILFILTER</i></p>
<p>This is the name of the original filter file that was given to <b>maildrop</b> on the command line. This is mostly useful to -default filter files, it allows them to obtain the <b>value of the -M option</b>[3] specified on the command line.</p>
<p><i>PATH</i></p>
<p>Command execution path. <b>maildrop</b> resets PATH to the system default (usually /bin:/usr/bin:/usr/local/bin).</p>
<p><i>SENDMAIL</i></p>
<p>The mail delivery agent. When <b>maildrop</b> is instructed to deliver the message to a mailbox whose name begins with the ! character, this is interpreted as a request to forward the message. The <i>SENDMAIL</i> command is executed to forward the message.</p>
<p><i>SHELL</i></p>
<p>The login shell. The shell is used to execute all commands invoked by <b>maildrop</b>.</p>
<p><i>VERBOSE</i></p>
<p>Current Debug level (default: 0). Setting <i>VERBOSE</i> to progressive higher values, between 1 and 9, produces debugging output on standard error. <b>maildrop</b> ignores the <i>VERBOSE</i> variable in delivery mode (in order not to confuse the mail transport agent).</p>
<p><i>UMASK</i></p>
<p>The file creation mode mask, in octal. The default setting of 077 creates mailboxes that are readable and writable by the owner only. Use 007 to create mailboxes that are readable/writable by both owner and the group. Use 037 to create mailboxes that are readable by both owner and group, but writable by owner only. Permissions on existing mailboxes are not changed, this setting affects only new mailboxes. When delivering to maildirs this setting sets the permissions on new messages only. Access permissions on messages in maildirs are also affected by the permissions on the maildir directories.</p> <h3>Other special variables</h3>
<p>The following variables are automatically used by <b>maildrop</b> when the filter file is being processed:</p>
<p><i>EXITCODE</i></p>
<p>Return code for <b>maildrop</b>. When <b>maildrop</b> successfully delivers a message, it terminates with this exit code, which defaults to 0. When the <b>to</b> or the <b>cc</b> command is used to deliver the message to an external process, via a pipe, <b>maildrop</b> will set this variable to the exit code of the external process. Since <b>maildrop</b> immediately terminates after completing the <b>to</b> command this means that <b>maildrop</b>'s exit code will be the exit code of the external process. If the <b>to</b> command does not deliver the message to a process you must set <i>EXITCODE</i> before the <b>to</b> command, since <b>maildrop</b> terminates immediately after finishing the delivery.</p>
<p><i>FLAGS</i></p>
<p>The <i>FLAGS</i> variable is used only when delivering a message to a maildir, and may contain only the following letters: “D”, “F”, “R”, and “S”. They may appear in any order. When the message gets delivered to the maildir, the message will be marked with a draft, flag, replied, or seen, attribute, correspondingly.</p><p><i>FLAGS</i> must be set before the message is delivered to a maildir. The contents of <i>FLAGS</i> are ignored, when delivering on an mbox folder.</p> <p><i>KEYWORDS</i></p>
<p>The <i>KEYWORDS</i> variable is used only when delivering a message to a maildir, and implements the optional IMAP keyword extension as implemented in the <b>Courier IMAP server</b>[1]. It may be optionally initialized to contain a comma-separate list of keywords. The <b>to</b>, or the <b>cc</b> command, delivers the message to the maildir normally, but also associated the list of keywords in <i>KEYWORDS</i> with the newly delivered message.</p><p><i>KEYWORDS</i> must be set before the message is delivered to a maildir. The contents of <i>KEYWORDS</i> are ignored, when delivering on an mbox folder.</p> <p><i>LINES</i></p>
<p>Number of lines in the current message. Note that this may be an approximation. It may or may not take into account the -A option. Use this as criteria for filtering, nothing more.</p>
<p><i>MAILDIRQUOTA</i></p>
<p>Set this variable in order to manually enforce a maximum size on ANY maildir where the message is delivered. This is an optional feature that must be enabled by the system administrator, see <b></b><b>maildirquota</b>(8)[4] for more information.</p>
<p><i>RETURNCODE</i></p>
<p>This variable is set when <b>maildrop</b> runs the <b>system</b>[5] command, <b>xfilter</b>[6] command, or a command that's specified within a pair of backtick characters ( command substitution ). The <i>RETURNCODE</i> variable will be set to the exit code of the command, after it completes.</p>
<p><i>SIZE</i></p>
<p>Number of bytes in the message. This may or may not include the -A option. Use this as a criteria for filtering, nothing more.</p> <h3>Unquoted text</h3>
<p>All text strings in filter files should be in single, or double quotes. However, for convenience sake, quotes can be omitted under certain circumstances.</p>
<p>Text that includes ONLY letters, digits, and the following characters: _-.:/${}@ may appear without quotes. Note that this does not allow spaces, or backslashes to be entered, however the text is still variable-substituted, and the substituted text may contain other characters.</p>
<p>Also, note that patterns (see below) begin with the slash character. Normally, anything that begins with the slash is interpreted as a pattern. However, text immediately after “VARIABLE=” is interpreted as a string even if it begins with a slash. This is why something like:</p>
 <pre>MAILDIR=/var/mail
	  </pre> <p>works as expected. Using quotes, though, is highly recommended. You must use quotes to set a variable to a lone slash, because an unquoted slash is interpreted as a division sign.</p>
<p>Long double or singly-quoted text can be broken across multiple lines by ending the line with a lone backslash character, like this:</p>
 <pre>TEXT=&quot;This is a long \
   text string&quot;
	  </pre> <p>The backslash, the newline, and all leading whitespace on the next line is removed, resulting in &quot;This is a long text string&quot;.</p> <h3>Command substitution</h3>
<p>Text enclosed in back-tick characters is interpreted as a shell command. The shell command is executed as a child process by <b>maildrop</b>. Its output is used in place of the command. For example:</p>
 <pre>DIR=`ls`
	  </pre> <p>places the names of the files in the current directory into the DIR variable.</p>
<p>The output of the command will have all newline characters replaced by spaces, and leading and trailing spaces will be stripped (multiple spaces are not removed, though). Also, the contents of the message being delivered is made available to the command on standard input.</p> <h3>Patterns</h3>
<p>The pattern syntax in <b>maildrop</b> is similar to the <b>grep</b> command's syntax, with some minor differences. A pattern takes the following form in the filter file:</p>
 <pre>/<i>pattern</i>/:<i>options</i>
	  </pre> <p><i>pattern</i> specifies the text to look for in the message, in the UTF-8 codeset. <i>pattern</i> must not begin with a space, otherwise the leading slash will then be interpreted as a division sign. If you must search for text that starts with a space, use something like &quot;/[ ] ... /&quot;.</p>
<p>The general syntax of <b>maildrop</b>'s patterns is described in the <b><a href="/docs/linux/man/3-pcrepattern/">pcrepattern</a></b>(3) manual page, with certain exceptions noted below. <b>maildrop</b> uses the <b>PCRE</b>[7] library to implement pattern matching. Not all features in PCRE are available in <b>maildrop</b>, and the “options” part, which follows the pattern specification, changes the pattern matching further. Consult the <b><a href="/docs/linux/man/3-pcrepattern/">pcrepattern</a></b>(3) manual page for more information, but note the following exceptions:</p>

<p>•Internal options settings are not supported (but see the “D” maildrop option, below). Do not include option settings in the <i>pattern</i>, doing so will lead to undefined results.</p>

<p>•Named subpatterns are not implemented. Numbered subpatterns are implemented, see the section called “Pattern Match Results”, below.</p>

<p>•The search pattern gets executed not against the raw message text, but the message transcoded into a canonical UTF-8-based format. This process involves transcoding any non-UTF-8 message content into UTF-8. Additionally, message headers get converted into a canonical format before the search pattern gets executed.</p><p>For structured headers with email addresses, the process involves removing extraneous punctuation, or adding missing ones (in situations where a missing punctuation character can be deduced). Additionally certain pre-RFC822 obsolete header formats get converted to canonical form.</p>
<p>This means that header search patterns that include punctuation character may appear not to work against obviously-matching message text. Use “reformime -u &lt;message.txt”, with message.txt containing the sample message, to see exactly the actual text that gets searched by patterns.</p> <h3>Pattern options</h3>
<p>Following /<i>pattern</i>/, there may be an optional colon, followed by one. or more options. The following options may be specified in any order:</p>
<p>h</p>
<p>Match this pattern in the message's header, and the header of any attachments in the message.</p>
<p>H</p>
<p>Match this pattern in the message's main header. Do not match this pattern in the headers of the message's attachments.</p>
<p>b</p>
<p>Match this pattern against the message body.</p>
<p>D</p>
<p>This is a case sensitive match. Normally the patterns match either uppercase or lowercase text. /john/ will match &quot;John&quot;, &quot;john&quot;, or &quot;JOHN&quot;. Specify the D option for a case-sensitive search: lowercase letters in the pattern must match lowercase letters in the message; ditto for uppercase.</p>
<p>If neither 'h', 'H', or 'b' is specified, 'h' is the default, matching the pattern in the message's header, and all attachments' headers. Specifying the 'b' option causes the pattern to be matched against the message body. Specifying 'b' and 'h' causes the pattern to be matched against the entire message.</p>
<p>Normally, each line in the message gets matched against the pattern individually. When applying patterns to a header, multi-line headers (headers split on several lines by beginning each continuation line with whitespace) are silently combined into a single line, before the pattern is applied.</p> <h3>MIME encoding</h3>
<p>The pattern must be a valid text string in the UTF-8 codeset, and <b>maildrop</b> should handle messages that use MIME encodings in other known character sets. Options that specify a message header search result in <b>maildrop</b> searching the initial message headers, and any headers of additional MIME sections, in a multipart MIME message. Options that specify a message body search will search through all &quot;text&quot; MIME content.</p>
<p>For a MIME search to succeed, the message must be a well-formed MIME message (with a Mime-Version: 1.0 header).</p> <h3>Weighted scoring</h3>
<p>Patterns are evaluated by <b>maildrop</b> as any other numerical expression. If a pattern is found, <b>maildrop</b>'s filter interprets the results of the pattern match as number 1, or true, for filtering purposes. If a pattern is not found the results of the pattern search is zero. Once a pattern is found, the search stops. Second, and subsequent occurrences of the same pattern are NOT searched for.</p>
<p><b>maildrop</b> can also do weighted scoring. In weighted scoring, multiple occurrences of the same pattern are used to calculate a numerical score.</p>
<p>To use a weighted search, specify the pattern as follows:</p>
 <pre>/<i>pattern</i>/:<i>options</i>,<i>xxx</i>,<i>yyy</i>
	  </pre> <p>where <i>xxx</i> and <i>yyy</i> are two numbers. <i>yyy</i> is optional -- it will default to 1, if missing.</p>
<p>The first occurrence of the pattern is evaluated as xxx. The second occurrence of the pattern is evaluated as xxx*yyy, the third as xxx*yyy*yyy, etc... All occurrences of the pattern are added up to calculate the final score.</p>

<p><br/>
<b>Note</b>
</p><p><b>maildrop</b> does not recognize multiple occurrences of the same pattern in the same line. Multiple occurences of the same pattern in one line count as one occurence.</p>
 <h3>Pattern Match Results</h3>
<p>After a pattern is successfully matched, the actual text that is matched is placed in the <i>MATCH</i> variable. For example:</p>
 <pre>/^From:.*/
	  </pre> <p>matches a line of the form:</p>
 <pre>From: postmaster@localhost
	  </pre> <p>Here the variable <i>MATCH</i> will be set to &quot;From: postmaster@localhost&quot;, which can be used in subsequent statements.</p>
<p>If the pattern contains subpatterns, the portions of the text that match the first subpattern is placed in the <i>MATCH1</i> variable. The second subpattern, if any, is placed in <i>MATCH2</i>, and so on:</p>
 <pre>/^From:\s+(.*)@(.*)/
	  </pre> <p>matched against the same line will set <i>MATCH</i> to “From: postmaster@localhost”, <i>MATCH1</i> to “postmaster”, and <i>MATCH2</i> to “localhost”. Of course, in real world the “From:” header is usually much more complicated, and can't be handled that easily. This is just an illustrative example.</p>

<p><br/>
<b>Note</b>
</p><p>The contents of all <i>MATCH</i> variables use UTF-8 encoding. As explained in the section called “Patterns” the message gets transcoded into a canonical UTF-8 format, replacing MIME-encoded headers with their UTF-8 equivalent. Consequently, <i>MATCH</i> variables that represent matched text are in UTF-8. For example:</p>
 <pre>if (/^Subject: *(.*)/)</pre> <p>This sets <i>MATCH</i> to what's in the “Subject” header, which could possibly use MIME-encoding, for example: “Subject: =?UTF-8?B?SMOzbGEh?=”. The resulting <i>MATCH</i> shows “Hóla!”.</p>
 <h3>Conversion of maildrop 1.x patterns to 2.0</h3>
<p>Although the new PCRE-based pattern matching code in <b>maildrop</b> is completely different from the built-in pattern matching code in <b>maildrop</b> 1.x, very few changes will be required to convert recipes to the new syntax. The only major differences are:</p>

<p>•The subexpression format has changed. Any pattern that uses subexpression needs to be converted. Additionally, references to <i>MATCH2</i> must be replaced with <i>MATCH1</i>, <i>MATCH3</i> to <i>MATCH2</i>, and so on. References to plain old <i>MATCH</i> will remain the same.</p>

<p>•The “w” pattern option is no longer possible, with PCRE. The very few recipes that use this option, if any actually exist, will have to be rewritten in some other fashion.</p> <h3>Expressions</h3>
<p>Although <b>maildrop</b> evaluates expressions numerically, results of expressions are stored as text literals. When necessary, text literals are converted to numbers, then the results of a mathematical operation is converted back into a text literal.</p>
<p><b>Operators</b></p> <p>The following operators carry their usual meaning, and are listed in order from lowest precedence, to the highest:</p>
 <pre>||
&amp;&amp;
&lt;  &lt;=  &gt;  &gt;=  ==  !=  lt  le  gt  ge  eq  ne
|
&amp;
+  -
*  /
=~ /<i>pattern</i>/
/<i>pattern</i>/  !  ~  <i>function()</i>
	    </pre> <p><b>Variable assignment</b></p>  <pre>VARIABLE=<i>expression</i>
	    </pre> <p>Assigns the result of the expression to <i>VARIABLE</i> (note no leading $ in front of variable).</p>

<p><br/>
<b>Note</b>
</p><p>If <i>VARIABLE</i> is NOT surrounded by quotes, then it may contain only letters, numbers, underscores, dashes, and a selected few other characters. In order to initialize a variable whose name contains non-standard punctuation marks, surround the name of the variable with quotes.</p>
 <p><b>cc - deliver a copy of the message</b></p>  <pre>cc <i>expression</i>
	    </pre> <p>The <b>cc</b> statement is very similar to the <b>to</b> statement, except that after delivering the message <b>maildrop</b> continues to process the filter file, unlike the <b>to</b> statement which immediately terminates <b>maildrop</b> after the delivery is complete. Essentially, the message is carbon copied to the given mailbox, and may be delivered again to another mailbox by another <b>cc</b> or <b>to</b> statement.</p>
<p><b>See the </b><b>to</b> statement[8] for more details. When <b>cc</b> is used to deliver a message to a process <b>maildrop</b> will set the <i>EXITCODE</i> variable to the process's exit code.</p> <p><b>dotlock - create a manual dot-lock</b></p>  <pre>dotlock <i>expression</i> {
   ...
}
	    </pre> <p><b>maildrop</b> automatically creates a lock when a message is delivered to a mailbox. Depending upon your system configuration, <b>maildrop</b> will use either dot-locks, or the flock() system call.</p>
<p>The <b>dotlock</b> statement creates an explicit dot-lock file. Use the <b></b><b>flock</b> statement[9] to create an explicit flock() lock.</p>
<p>The <i>expression</i> is a filename that should be used as a lock file. <b>maildrop</b> creates the indicated dot-lock, executes the filtering instructions contained within the { ... } block, and removes the lock. The expression <i>must</i> be the name of the dot-lock file itself, <i>NOT</i> the name of the mailbox file you want to lock.</p>

<p><br/>
<b>Note</b>
</p><p>With manual locking, it is possible to deadlock multiple <b>maildrop</b> processes (or any other processes that try to claim the same locks).</p>
<p>No deadlock detection is possible with dot-locks, and since <b>maildrop</b> automatically refreshes all of its dot-locks regularly, they will never go stale. You'll have <b>maildrop</b> processes hanging in limbo, until their watchdog timers go off, aborting the mail delivery.</p>
 <p><b>echo - output diagnostic information</b></p>  <pre>echo <i>expression</i>
	    </pre> <p><b>maildrop</b> will print the given text. This is usually used when <b>maildrop</b> runs in embedded mode, but can be used for debugging purposes. Normally, a newline is printed after the text. If text is terminated with a \c, no newline will be printed.</p> <p><b>exception - trap fatal errors</b></p>  <pre>exception {
   ...
}
	    </pre> <p>The <b>exception</b> statement traps errors that would normally cause <b>maildrop</b> to terminate. If a fatal error is encountered anywhere within the block of statements enclosed by the <b>exception</b> clause, execution will resume immediately following the <b>exception</b> clause.</p> <p><b>exit - terminate filtering unconditionally</b></p>  <pre>exit
	    </pre> <p>The <b>exit</b> statement immediately terminates filtering. <b>maildrop</b>'s return code is set to the value of the <i>EXITCODE</i> variable. Normally, <b>maildrop</b> terminates immediately after <b>successfully delivering the message</b>[8] to a mailbox. The <b>exit</b> statement causes <b>maildrop</b> to terminate without delivering the message anywhere.</p>
<p>The <b>exit</b> statement is usually used when <b>maildrop</b> runs in <b>embedded mode</b>[10], when message delivery instructions are not allowed.</p> <p><b>flock - create an manual flock() lock</b></p>  <pre>flock <i>expression</i> {
   ...
}
	    </pre> <p><b>maildrop</b> automatically creates a lock when a message is delivered to a mailbox. Depending upon your system configuration, <b>maildrop</b> will use either dot-locks, or the flock() system call.</p>
<p>The <b>flock</b> statement creates a manual flock() lock. Use the <b></b><b>dotlock</b> statement[11] to create a manual dot-lock file.</p>
<p>The <i>expression</i> is the name of the file that should be locked. <b>maildrop</b> creates the lock on the indicated file, executes the filtering instructions contained within the { ... } block, and removes the lock.</p>

<p><br/>
<b>Note</b>
</p><p>With manual locking, it is possible to deadlock multiple <b>maildrop</b> processes (or any other processes that try to claim the same locks). The operating system will automatically break flock() deadlocks. When that happens, one of the <b>maildrop</b> processes will terminate immediately. Use the <b>exception</b> statement in order to trap this exception condition, and execute an alternative set of filtering instructions.</p>
 <p><b>foreach - iterate over text sections matched by a pattern</b></p>  <pre>foreach /pattern/:options
{
   ...
}
foreach (expression) =~ /pattern/:options
{
   ...
}
	    </pre> <p>The <b>foreach</b> statement executes a block of statements for each occurrence of the given pattern in the given message, or expression. On every iteration <i>MATCH</i> variable will be set to the matched string. Subpatterns set <i>MATCH1</i>, <i>MATCH2</i>, and so on, before beginning each iteration.</p>
<p>All the usual options may be applied to the pattern match, EXCEPT the following:</p>
<p>,xxx,yyy</p>
<p>Weighted scoring is meaningless, in this context.</p> <p><b>if - conditional execution</b></p>  <pre>if (<i>expression</i>)
{
   ...
}
else
{
   ...
}
	    </pre> <p>Conditional execution. If <i>expression</i> evaluates to a logical true (note - parenthesis are required) then the first set of statements is executed. The <b>else</b> keyword, and the subsequent statements, are optional. If present, and the expression evaluates to a logical false, the <b>else</b> part is executed.</p>
<p><b>maildrop</b> evaluates all expression as text strings. In the context of a logical expression, an empty string, or the number 0 constitutes a logical false value, anything else is a logical true value.</p>
<p>If the <b>if</b> part, or the <b>else</b> part consists of only one statement, the braces may be omitted.</p>

<p><br/>
<b>Note</b>
</p><p>The grammar of this <b>if</b> statement is stricter than usual. If you get baffling syntax errors from <b>maildrop</b>, make sure that the braces, and the if statement, appear on separate lines. Specifically: the closing parenthesis, the closing braces, and the else statement, must be at the end of the line (comments are allowed), and there may not be any blank lines in between (not even ones containing comments only).</p>
 <p>If the <b>else</b> part contains a single <b>if</b>, and nothing else, this may be combined into an <b>elsif</b>:</p>
 <pre>if (<i>expression</i>)
{
   ...
}
elsif (<i>expression</i>)
{
   ...
}
	    </pre> <p>The above example is logically identical to:</p>
 <pre>if (<i>expression</i>)
{
   ...
}
else
{
   if (<i>expression</i>)
   {
      ...
   }
}
	    </pre> <p>Consecutive <b>elsif</b> sequences are allowed:</p>
 <pre>if (<i>expression</i>)
{
   ...
}
elsif (<i>expression</i>)
{
   ...
}
elsif (<i>expression</i>)
{
   ...
}
	    </pre> <p>Consecutive occurences of <b>elsif</b> commands eliminate a significant amount of indentation, and the resulting code is more readable.</p> <p><b>import - access original environment variable</b></p>  <pre>import <i>variable</i>
	    </pre> <p>When <b>maildrop</b> starts, it normally imports the contents of the environment variables, and assigns them to internal <b>maildrop</b> variables. For example, if there was an environment variable <i>FOO</i>, the internal <b>maildrop</b> variable <i>FOO</i> will have the contents of the environment variable. From then on, <i>FOO</i> will be no different than any other variable, and when <b>maildrop</b> runs an external command, the contents of <b>maildrop</b>'s variables will be exported as the environment for the command.</p>
<p>Certain variables, like <i>HOME</i> and <i>PATH</i>, are always reset to fixed defaults, for security reasons. Also, in delivery and embedded modes, the environment is not imported at all (with the exception of system locale environment variables), and <b>maildrop</b> starts with only the fixed default variables.</p>
<p>The <b>import</b> statement initializes the specified variable with the contents of the original environment variable when <b>maildrop</b> started. For example:</p>
 <pre>echo &quot;PATH is $PATH&quot;
PATH=&quot;/bin&quot;
echo &quot;PATH is $PATH&quot;
import PATH
echo &quot;PATH is $PATH&quot;
exit
	    </pre> <p>This results in the following output:</p>
 <pre>PATH is /bin:/usr/bin:/usr/local/bin
PATH is /bin
PATH is /home/root/bin:/sbin:/usr/sbin:/bin:/usr/bin:/usr/local/bin
	    </pre> <p>This shows that when <b>maildrop</b> starts <i>PATH</i> is set to the fixed default of /bin:/usr/bin:/usr/local/bin. However, the original contents of the <i>PATH</i> environment variable we different, and the <b>import</b> statement shows what it was.</p> <p><b>include - execute filtering instructions from another file</b></p>  <pre>include <i>expression</i>
	    </pre> <p>The include statement reads a file, and executes filtering instructions contained in that file. Note that the include statement is processed when the current filter file is being executed. When <b>maildrop</b> reads the initial filter file, any syntax errors in the filtering instructions are immediately reported, and <b>maildrop</b> will terminate with a return code of <b>EX_TEMPFAIL</b>. Any errors in files specified by <b>include</b> statements are NOT reported, because those files will not be read until the <b>include</b> statement is itself executed.</p>
<p>If the specified file does not exist, or if there are any syntax errors in the file, <b>maildrop</b> reports the error, and terminates with a return code of <b>EX_TEMPFAIL</b>.</p> <p><b>log, logfile - log message deliveries</b></p>  <pre>logfile <i>expression</i>
log <i>expression</i>
	    </pre> <p>Logging in <b>maildrop</b> is normally turned off. The <b>logfile</b> statement specifies the file where <b>maildrop</b> will log how the message has been disposed of. The parameter is then name of the file. If the file exists <b>maildrop</b> appends to the file.</p>
<p>For each delivery (the <b></b><b>to</b>[8] and <b></b><b>cc</b>[12] statements, and default deliveries) <b>maildrop</b> records the From: and the Subject: fields, together with the current time, in the log file.</p>
<p>The <b>log</b> statement adds additional logging text to the log file. The <b>log</b> statement works exactly like the <b>echo</b> statement, except that the text is written to the logfile, instead of standard output.</p> <p><b>system - execute a system command</b></p>  <pre>system <i>expression</i>
	    </pre> <p><i>expression</i> specifies an external program that <b>maildrop</b> runs as a subprocess. The subprocess's standard input gets connected to /dev/null, and the subprocess inherits the standard output and error from <b>maildrop</b>.</p> <p><b>to - deliver message to a mailbox</b></p>  <pre>to <i>expression</i>
	    </pre> <p>The <b>to</b> statement delivers the message to a mailbox. <i>expression</i> must evaluate to a valid mailbox. A valid mailbox is either a mailbox file, a maildir, or an external program (which includes forwarding to another address).</p>
<p>The <b>to</b> statement is the final delivery statement. <b>maildrop</b> delivers message, then immediately terminates, with its return code set to the <i>EXITCODE</i> variable. If there was an error while delivering the message, <b>maildrop</b> terminates with the <b>EX_TEMPFAIL</b> exit code. A properly-written mail transport agent should re-queue the message, and re-attempt delivery at some later time.</p>
<p>An <i>expression</i> that begins with the &quot;|&quot; character specifies an external program to run to handle the actual delivery. The <i>SHELL</i> variable specifies the shell to execute the given command. The message is provided to the command on standard input. <b>maildrop</b>'s exit code will be the process's exit code.</p>
<p>An <i>expression</i> that begins with an exclamation mark, &quot;!&quot; specifies a whitespace-delimited list of E-mail addresses to forward the message to. The program specified by the <i>SENDMAIL</i> variable is run as an external program, with the list of E-mail addresses provided as parameters to the program.</p>
<p>Otherwise, <i>expression</i> names the mailbox where <b>maildrop</b> delivers the message. If <i>expression</i> is a directory, <b>maildrop</b> assumes that the directory is a maildir directory. Otherwise, <b>maildrop</b> will deliver the message to a file, formatted in traditional mailbox format. <b>maildrop</b> will use either dot-locking, or flock()-locking when delivering the message to the file.</p> <p><b>while - repeatedly execute a block of statements</b></p>  <pre>while (<i>expression</i>)
{
   ...
}
	    </pre> <p>The <i>expression</i> is repeatedly evaluated. Each time it <b>evaluates to a logical true</b>[13], the statements inside the braces are executed. When <i>expression</i> evaluates to a logical false, the while loop is over. Take care to avoid infinite loops.</p> <p><b>xfilter - filter message through another program</b></p>  <pre>xfilter <i>expression</i>
	    </pre> <p><i>expression</i> specifies an external program that <b>maildrop</b> runs to filter the current message. The current message will be piped to the filter program as standard input. The output of the filter program replaces the current message being delivered. The external program must terminate with an exit code of 0. If the external program does not terminate with an exit code of 0, or if it does not read the message from the standard input, <b>maildrop</b> terminates with an exit code of <b>EX_TEMPFAIL</b>.</p> <p><b>|| - logical or</b></p>  <pre><i>expression1</i> || <i>expression2</i>
	    </pre> <p>If <i>expression1</i> evaluates to a logical true, the result of the || is <i>expression1</i>, otherwise it's <i>expression2</i>, which is evaluated.</p>
<p><b>maildrop</b> uses the following concept of true/false: an empty text literal, or a text literal that consists of the single character &quot;0&quot; is a logical false value. Anything else is a logical true value.</p> <p><b>&amp;&amp; - logical and</b></p>  <pre><i>expression1</i> &amp;&amp; <i>expression2</i>
	    </pre> <p>If <i>expression1</i> evaluates to a logical false, the result of the &amp;&amp; is <i>expression1</i>, otherwise it's <i>expression2</i>, which is evaluated.</p>
<p><b>maildrop</b> uses the following concept of true/false: an empty text literal, or a text literal that consists of the single character &quot;0&quot; is a logical false value. Anything else is a logical true value.</p> <p><b>&lt;, &lt;=, &gt;, &gt;=, ==, != - numerical comparison</b></p>  <pre><i>expression1</i> &lt; <i>expression2</i>
<i>expression1</i> &lt;= <i>expression2</i>
<i>expression1</i> &gt; <i>expression2</i>
<i>expression1</i> &gt;= <i>expression2</i>
<i>expression1</i> == <i>expression2</i>
<i>expression1</i> != <i>expression2</i>
	    </pre> <p>These operators compare their left hand side expression against their right hand side. These operators compare the numerical values of each side, as floating point numbers. If the numbers compare as indicated, the result of the comparison is the text string &quot;1&quot;, otherwise it is the text string 0.</p>

<p><br/>
<b>Note</b>
</p><p>Ccomparisons are not associative: &quot;a &lt; b &lt; c&quot; is an error. If it is absolutely necessary, use &quot;(a &lt; b) &lt; c&quot;.</p>
 <p><b>lt, le, gt, ge, eq, ne - text comparison</b></p>  <pre><i>expression1</i> lt <i>expression2</i>
<i>expression1</i> le <i>expression2</i>
<i>expression1</i> gt <i>expression2</i>
<i>expression1</i> ge <i>expression2</i>
<i>expression1</i> eq <i>expression2</i>
<i>expression1</i> ne <i>expression2</i>
	    </pre> <p>These operators compare their left hand side expression against their right hand side. These operators compare each side as text strings (alphabetically, although the text may include anything). If the text strings compare as indicated, the result of the comparison is the text string &quot;1&quot;, otherwise it is the text string 0.</p>

<p><br/>
<b>Note</b>
</p><p>Comparisons are not associative: &quot;a lt b lt c&quot; is an error. If it is absolutely necessary, use &quot;(a lt b) lt c&quot;. (But why would you?).</p>
 <p><b>| - bitwise or</b></p>  <pre><i>expression1</i> | <i>expression2</i>
	    </pre> <p>This is the bitwise or operator. Its result is a 32 bit integer, which is a bitwise-or combination of the left hand side and the right hand side.</p> <p><b>&amp; - bitwise and</b></p>  <pre><i>expression1</i> &amp; <i>expression2</i>
	    </pre> <p>This is the bitwise and operator. Its result is a 32 bit integer, which is a bitwise-and combination of the left hand side and the right hand side.</p> <p><b>+, -, *, / - numerical operations</b></p>  <pre><i>expression1</i> + <i>expression2</i>
<i>expression1</i> - <i>expression2</i>
<i>expression1</i> * <i>expression2</i>
<i>expression1</i> / <i>expression2</i>
	    </pre> <p>These are numerical, floating point, operators.</p> <p><b>=~ /pattern/:options - pattern match against string</b></p>  <pre><i>expression</i> =~ /<i>pattern</i>/:<i>option</i>
	    </pre> <p>The left hand side of the =~ operator can be any expression. The right hand side is always a pattern specification. The result of the operator is the weighted match of the pattern against <i>expression</i> (if the options do not specify weighted scoring, the result is simply 1 if the pattern was found, 0 if not).</p>
<p>See &quot;<b>Patterns</b>[14]&quot; for more information.</p> <p><b>/pattern/:options - pattern match against message</b></p>  <pre>/<i>pattern</i>/:<i>option</i>
	    </pre> <p>The result of this operator is the weighted match of the pattern against the current message (if the options do not specify weighted scoring, the result is simply 1 if the pattern was found, 0 if not).</p>
<p>See &quot;<b>Patterns</b>[14]&quot; for more information.</p> <p><b>!, ~ - logical/bitwise not operator.</b></p>  <pre>! <i>expression</i>
~ <i>expression</i>
	    </pre> <p>The result of the ! operator is a logical opposite of its right hand side expression. If the right hand side expression evaluated to a logical true, the result is a logical false. If it evaluated to a logical false, the result is a logical true.</p>
<p><b>maildrop</b> uses the following concept of true/false: an empty text literal, or a text literal that consists of the single character &quot;0&quot; is a logical false value. Anything else is a logical true value.</p>
<p>The result of the ~ operator is a bitwise complement of its right hand side expression. The right hand side expression is evaluated as a 32 bit integer, and the result of this operator is a bitwise complement of the result.</p> <p><b>escape(string) - escape special characters in a string.</b></p>  <pre><b>escape</b>(<i>expression</i>)
	    </pre> <p>The <b>escape</b> function returns its sole argument with every occurrence of a special character prefixed by a backslash. A special character is any of the following characters:</p>
 <pre>|!$()[]\+*?.&amp;;`'-~&lt;&gt;^{}&quot;
	    </pre> <p>This can used when <b>matching pattern sections</b>[15], and then taking one section and matching it again. For example:</p>
 <pre>if ( /^From:\s*(.*)/ )
{
   MATCH1=escape($MATCH1)
   if ( /^Subject:.*$MATCH1/ )
   {
      ...
   }
}
	    </pre> <p>This example checks if the contents of the From: header can also be found in the Subject: header. If the <b>escape</b> function were not used, then any special characters in the From: header that are also used in regular expressions, such as * or +, would introduce unpredictable behavior, most likely a syntax error.</p>
<p>The reason why this list of special characters also includes characters not used in <b>maildrop</b>'s regular expressions is to allow <b>maildrop</b>'s variables to be used on the command line of a shell command executed by the <b>xfilter</b> command, backtick characters, or <b>to</b> or <b>cc</b> commands.</p>
<p>Although using data from an external data source is dangerous, and it may result in inadvertent exploits, using the escape function should hopefully result in fewer surprises.</p> <p><b>gdbmopen, gdbmclose, gdbmfetch, gdbmstore - GDBM support in maildrop</b></p> <p>These functions provide support for GDBM database files. See <b></b><b>maildropgdbm</b>(5)[16] for more information.</p>

<p><br/>
<b>Note</b>
</p><p>The system administrator can disable GDBM support in <b>maildrop</b>, so these commands may not be available to you.</p>
 <p><b>getaddr(string) - extract RFC 2822 addresses from a header.</b></p>  <pre>if ( /^From:\s*(.*)/ )
{
   ADDR=getaddr($MATCH1)
}
	    </pre> <p>This function is usually applied to a header that contains <b>RFC 2822</b>[17] addresses. It extracts the actual addresses from the header, without any comments or extraneous punctuation. Each address is followed by a newline character. For example, if <i>string</i> contains:</p>
 <pre>joe@domain.com (Joe Brown), &quot;Alex Smith&quot; &lt;alex@domain.com&gt;, tom@domain.com
	    </pre> <p>The result of the <b>getaddr</b> function is the following string:</p>
 <pre>joe@domain.com&lt;NL&gt;alex@domain.com&lt;NL&gt;tom@domain.com&lt;NL&gt;
	    </pre> 
<p><br/>
<b>Note</b>
</p><p>Because <b>getaddr</b>() interprets <b>RFC 2822</b>[18] loosely, it is not necessary to strip off the &quot;To:&quot; or the &quot;Cc:&quot; header from the string, before feeding it to <b>getaddr()</b>. For example, the following snippet of code takes all addresses in the message, and concatenates them into a single string, separated by spaces:</p>
 <pre>ADDRLIST=&quot;&quot;
foreach /^(To|Cc): .*/
{
    foreach (getaddr $MATCH) =~ /.+/
    {
        ADDRLIST=&quot;$ADDRLIST $MATCH&quot;
    }
}
	      </pre>  
<p><br/>
<b>Note</b>
</p><p>In certain rare situations, <b>RFC 2822</b>[18] allows spaces to be included in E-mail addresses, so this example is just educational.</p>
 <p><b>hasaddr(string) - Search for an address.</b></p>  <pre>if ( hasaddr(<i>string</i>) )
{
   ...
}
	    </pre> <p>&quot;<i>string</i>&quot; is of the form user@domain. The hasaddr function returns 1 if this address is included in any To:, Cc:,Resent-To:, or Resent-Cc:, header in the message, otherwise this function returns 0.</p>
<p>This is more than just a simple text search. Each header is parsed according to RFC822. Addresses found in the header are extracted, ignoring all comments and names. The remaining addresses are checked, and if &quot;<i>string</i>&quot; is one of them, <b>hasaddr</b> returns 1, otherwise it returns 0.</p>
<p>The comparison is case-insensitive. This actually violates RFC822 (and several others) a little bit, because the user part of the address may be (but is not required to be) case sensitive.</p> <p><b>length (string) - length of a string</b></p>  <pre>if (length(<i>string</i>) &gt; 80)
{
   ...
}
	    </pre> <p>The <b>length</b> function returns the number of characters in <i>string</i>.</p> <p><b>lookup (expr, 'filename', 'options') - read file for patterns</b></p>  <pre>if (lookup(<i>expr</i>, file, &quot;<i>option</i>&quot;))
{
   ...
}
	    </pre> <p><i>expr</i> is any expression. filename is a name of a file containing a list of patterns. Note that filename is relative to the current directory, which is the home directory of the user when <b>maildrop</b> runs in delivery mode, or embedded mode. <b>maildrop</b> then reads the file. Blank lines will be ignored, as well as any lines that begin with the # character (comments).</p>
<p>Leading whitespace (but not trailing whitespace, take care) is removed, and the remaining contents of each line are interpreted as a pattern which is matched against <i>expr</i>. As soon as the match is found, <b>lookup</b> returns &quot;1&quot;. If no match is found after reading the entire file, <b>lookup</b> returns &quot;0&quot;. For example:</p>
 <pre>if ( /^To:\s*(.*)/ &amp;&amp; lookup( $MATCH1, &quot;badto.dat&quot; ))
{
    exit
}
	    </pre> <p>The file badto.dat contains the following two lines:</p>
 <pre>friend@public
^[^@]*$
	    </pre> <p>If a message has a To: header that contains the text &quot;friend@public&quot;, or does not contain at least one @ character, then the message will be silently dropped on the floor ( <b>maildrop</b> will terminate without delivering the message anywhere).</p>
<p><i>options</i> are the pattern matching options to use. The only supported option is &quot;D&quot; (the rest are meaningless, in this case).</p>

<p><br/>
<b>Note</b>
</p><p>Be careful with discarding messages like that. Pattern matching can be tricky, and a slight miscalculation can cause mail to be unintentionally discarded. It is much desirable to first deliver message to a separate folder or mailbox, and once the filter is verified to work correctly, change it so the messages are discarded completely.</p>
 <p><b>substr(string,start [,count]) - return substring</b></p>  <pre>foo=substr($foo, 1, 10)
	    </pre> <p>The <b>substr</b> function extracts characters from <i>string</i> beginning with character #<i>start</i>. If <i>count</i> is specified, at most <i>count</i> characters starting at position <i>start</i> are kept, any excess is trimmed.</p> <p><b>time - return current time</b></p>  <pre>foo=time
	    </pre> <p>The <b>time</b> function returns the current time, in seconds, since January 1, 1970. This function is useful when using GDBM files. See <b></b><b><a href="/docs/linux/man/7-maildropex/">maildropex</a></b>(7)[19] for an example of using the <b>time</b> function.</p> <p><b>tolower(string) - Convert string to lowercase.</b></p>  <pre>foo=tolower(<i>string</i>)
	    </pre> <p>This function returns the <i>string</i> with all uppercase characters replaced by lowercase characters.</p> <p><b>toupper(string) - Convert string to uppercase.</b></p>  <pre>foo=toupper(<i>string</i>)
	    </pre> <p>This function returns the <i>string</i> with all lowercase characters replaced by uppercase characters.</p> <h3>Statements</h3>
<p>The filter file is read by <b>maildrop</b> ($HOME/.mailfilter or another file), and it contains filtering statements, one per line. The filtering language used by <b>maildrop</b> has a loosely - defined grammatical structure.</p>
<p>Statements are listed one per line. Multiple statements may be listed on the same line by separating them with semicolons. To continue a long statement on the next line, terminate the line with a backslash character.</p> <h2>BUGS</h2>
<p>If <b>getaddr</b>() or <b>hasaddr</b>() functions are used on broken headers, the results are unpredictable.</p>
<p><b>hasaddr</b>() is completely case insensitive. This actually violates a few RFCs, because the userid portion of the address could be case-sensitive, but it's not in too many cases, so there.</p> <h2>SEE ALSO</h2>
<p><b></b><b><a href="/docs/linux/man/1-lockmail/">lockmail</a></b>(1)[20], <b></b><b><a href="/docs/linux/man/1-maildrop/">maildrop</a></b>(1)[21], <b></b><b>maildropgdbm</b>(5)[16], <b></b><b>maildirquota</b>(8)[4], <b></b><b><a href="/docs/linux/man/1-reformail/">reformail</a></b>(1)[22], <b><a href="/docs/linux/man/1-egrep/">egrep</a></b>(1), <b>sendmail</b>(8).</p> <h2>AUTHOR</h2>
<p><b>Sam Varshavchik</b></p>
<p>Author</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Courier mail server</dd>
</dl>
<p>https://www.courier-mta.org/</p>
<dl> 
<dt> 2.</dt> 
<dd><b>dot-courier</b>(5)</dd>
</dl>
<p>http://www.courier-mta.org/maildrop/dot-courier.html</p>
<dl> 
<dt> 3.</dt> 
<dd>value of the -M option</dd>
</dl>
<p>http://www.courier-mta.org/maildrop/maildrop.html#moption</p>
<dl> 
<dt> 4.</dt> 
<dd><b>maildirquota</b>(8)</dd>
</dl>
<p>http://www.courier-mta.org/maildrop/maildirquota.html</p>
<dl> 
<dt> 5.</dt> 
<dd>system</dd>
</dl>
<p>http://www.courier-mta.org/maildrop/#system</p>
<dl> 
<dt> 6.</dt> 
<dd>xfilter</dd>
</dl>
<p>http://www.courier-mta.org/maildrop/#xfilter</p>
<dl> 
<dt> 7.</dt> 
<dd>PCRE</dd>
</dl>
<p>http://www.pcre.org</p>
<dl> 
<dt> 8.</dt> 
<dd>See the <b>to</b> statement</dd>
</dl>
<p>http://www.courier-mta.org/maildrop/#to</p>
<dl> 
<dt> 9.</dt> 
<dd><b>flock</b> statement</dd>
</dl>
<p>http://www.courier-mta.org/maildrop/#flock</p>
<dl> 
<dt>10.</dt> 
<dd>embedded mode</dd>
</dl>
<p>http://www.courier-mta.org/maildrop/maildrop.html#embedded</p>
<dl> 
<dt>11.</dt> 
<dd><b>dotlock</b> statement</dd>
</dl>
<p>http://www.courier-mta.org/maildrop/#dotlock</p>
<dl> 
<dt>12.</dt> 
<dd><b>cc</b></dd>
</dl>
<p>http://www.courier-mta.org/maildrop/#cc</p>
<dl> 
<dt>13.</dt> 
<dd>evaluates to a logical true</dd>
</dl>
<p>http://www.courier-mta.org/maildrop/#if</p>
<dl> 
<dt>14.</dt> 
<dd>Patterns</dd>
</dl>
<p>http://www.courier-mta.org/maildrop/#patterns</p>
<dl> 
<dt>15.</dt> 
<dd>matching pattern sections</dd>
</dl>
<p>http://www.courier-mta.org/maildrop/#patmatch</p>
<dl> 
<dt>16.</dt> 
<dd><b>maildropgdbm</b>(5)</dd>
</dl>
<p>http://www.courier-mta.org/maildrop/maildropgdbm.html</p>
<dl> 
<dt>17.</dt> 
<dd>RFC 2822</dd>
</dl>
<p>http://www.rfc-editor.org/rfc/rfc2822.txt</p>
<dl> 
<dt>18.</dt> 
<dd>RFC 2822</dd>
</dl>
<p>http://www.rfc-editor.org/rfc/rfc822.txt</p>
<dl> 
<dt>19.</dt> 
<dd><b><a href="/docs/linux/man/7-maildropex/">maildropex</a></b>(7)</dd>
</dl>
<p>http://www.courier-mta.org/maildrop/maildropex.html</p>
<dl> 
<dt>20.</dt> 
<dd><b><a href="/docs/linux/man/1-lockmail/">lockmail</a></b>(1)</dd>
</dl>
<p>http://www.courier-mta.org/maildrop/lockmail.html</p>
<dl> 
<dt>21.</dt> 
<dd><b><a href="/docs/linux/man/1-maildrop/">maildrop</a></b>(1)</dd>
</dl>
<p>http://www.courier-mta.org/maildrop/maildrop.html</p>
<dl> 
<dt>22.</dt> 
<dd><b><a href="/docs/linux/man/1-reformail/">reformail</a></b>(1)</dd>
</dl>
<p>http://www.courier-mta.org/maildrop/reformail.html</p>
