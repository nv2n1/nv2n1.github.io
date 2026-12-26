---
title: "procmailrc(5)"
name: "procmailrc"
section: "5"
letter: "p"
url: "/docs/linux/man/5-procmailrc/"
description: "procmailrc – procmail rcfile"
---

<p>procmailrc – procmail rcfile</p> <h2>SYNOPSIS</h2>
<pre><code>$HOME/.procmailrc</code></pre><h2>DESCRIPTION</h2>
<p>For a quick start, see <b>NOTES</b> at the end of the <b><a href="/docs/linux/man/1-procmail/">procmail</a></b>(1) man page.</p>
<p>The rcfile can contain a mixture of environment variable assignments (some of which have special meanings to procmail), and recipes. In their most simple appearance, the recipes are simply one line regular expressions that are searched for in the header of the arriving mail. The first recipe that matches is used to determine where the mail has to go (usually a file). If processing falls off the end of the rcfile, procmail will deliver the mail to <b>$DEFAULT</b>.</p>
<p>There are two kinds of recipes: delivering and non-delivering recipes. If a <i>delivering recipe</i> is found to match, procmail considers the mail (you guessed it) delivered and will <i>cease processing</i> the rcfile after having successfully executed the action line of the recipe. If a <i>non-delivering recipe</i> is found to match, processing of the rcfile will <i>continue</i> after the action line of this recipe has been executed.</p>
<p>Delivering recipes are those that cause header and/or body of the mail to be: written into a file, absorbed by a program or forwarded to a mailaddress.</p>
<p>Non-delivering recipes are: those that cause the output of a program or filter to be captured back by procmail or those that start a nesting block.</p>
<p>You can tell procmail to treat a <i>delivering recipe</i> as if it were a non-delivering recipe by specifying the `c' flag on such a recipe. This will make procmail generate a <i>carbon copy</i> of the mail by delivering it to this recipe, yet continue processing the rcfile.</p>
<p>By using any number of recipes you can presort your mail extremely straightforward into several mailfolders. Bear in mind though that the mail can arrive concurrently in these mailfolders (if several procmail programs happen to run at the same time, not unlikely if a lot of mail arrives). To make sure this does not result in a mess, proper use of lockfiles is highly recommended.</p>
<p>The environment variable <b>assignments</b> and <b>recipes</b> can be freely intermixed in the rcfile. If any environment variable has a special meaning to procmail, it will be used appropriately the moment it is parsed (i.e., you can change the current directory whenever you want by specifying a new <b>MAILDIR</b>, switch lockfiles by specifying a new <b>LOCKFILE</b>, change the umask at any time, etc., the possibilities are endless :-).</p>
<p>The assignments and substitutions of these environment variables are handled exactly like in <b><a href="/docs/linux/man/1-sh/">sh</a></b>(1) (that includes all possible quotes and escapes), with the added bonus that blanks around the '=' sign are ignored and that, if an environment variable appears without a trailing '=', it will be removed from the environment. Any program in backquotes started by procmail will have the entire mail at its stdin.</p> <h3>Comments</h3>
<p>A word beginning with # and all the following characters up to a NEWLINE are ignored. This does not apply to condition lines, which cannot be commented.</p> <h3>Recipes</h3>
<p>A line starting with ':' marks the beginning of a recipe. It has the following format:</p>
 <pre>:0 [<i>flags</i>] [ : [<i>locallockfile</i>] ]
&lt;zero or more conditions (one per line)&gt;
&lt;exactly one action line&gt;</pre> 
<p>Conditions start with a leading `*', everything after that character is passed on to the internal egrep <b>literally</b>, except for leading and trailing whitespace. These regular expressions are <b>completely</b> compatible to the normal <b><a href="/docs/linux/man/1-egrep/">egrep</a></b>(1) extended regular expressions. See also <b>Extended regular expressions</b>.</p>
<p>Conditions are anded; if there are no conditions the result will be true by default.</p>
<p><i>Flags</i> can be any of the following: <br/>
</p>
<dl> 
<dt><b>H</b></dt> 
<dd>Egrep the header (default).</dd> 
<dt><b>B</b></dt> 
<dd>Egrep the body.</dd> 
<dt><b>D</b></dt> 
<dd>Tell the internal egrep to distinguish between upper and lower case (contrary to the default which is to ignore case).</dd> 
<dt><b>A</b></dt> 
<dd>This recipe will not be executed unless the conditions on the last preceding recipe (on the current block-nesting level) without the `A' or `a' flag matched as well. This allows you to chain actions that depend on a common condition.</dd> 
<dt><b>a</b></dt> 
<dd>Has the same meaning as the `A' flag, with the additional condition that the immediately preceding recipe must have been <i>successfully</i> completed before this recipe is executed.</dd> 
<dt><b>E</b></dt> 
<dd>This recipe only executes if the immediately preceding recipe was not executed. Execution of this recipe also disables any immediately following recipes with the 'E' flag. This allows you to specify `else if' actions.</dd> 
<dt><b>e</b></dt> 
<dd>This recipe only executes if the immediately preceding recipe <i>failed</i> (i.e., the action line was attempted, but resulted in an error).</dd> 
<dt><b>h</b></dt> 
<dd>Feed the header to the pipe, file or mail destination (default).</dd> 
<dt><b>b</b></dt> 
<dd>Feed the body to the pipe, file or mail destination (default).</dd> 
<dt><b>f</b></dt> 
<dd>Consider the pipe as a filter.</dd> 
<dt><b>c</b></dt> 
<dd>Generate a <b>carbon copy</b> of this mail. This only makes sense on <i>delivering</i> recipes. The only non-delivering recipe this flag has an effect on is on a nesting block, in order to generate a carbon copy this will <b>clone</b> the running procmail process (lockfiles will not be inherited), whereby the clone will proceed as usual and the parent will jump across the block.</dd> 
<dt><b>w</b></dt> 
<dd>Wait for the filter or program to finish and check its exitcode (normally ignored); if the filter is unsuccessful, then the text will not have been filtered.</dd> 
<dt><b>W</b></dt> 
<dd>Has the same meaning as the `w' flag, but will suppress any `Program failure' message.</dd> 
<dt><b>i</b></dt> 
<dd>Ignore any write errors on this recipe (i.e., usually due to an early closed pipe).</dd> 
<dt><b>r</b></dt> 
<dd>Raw mode, do not try to ensure the mail ends with an empty line, write it out as is.</dd>
</dl>
<p>There are some special conditions you can use that are not straight regular expressions. To select them, the condition must start with: <br/>
</p>
<dl> 
<dt><b>!</b></dt> 
<dd>Invert the condition.</dd> 
<dt><b>$</b></dt> 
<dd>Evaluate the remainder of this condition according to <b><a href="/docs/linux/man/1-sh/">sh</a></b>(1) substitution rules inside double quotes, skip leading whitespace, then reparse it.</dd> 
<dt><b>?</b></dt> 
<dd>Use the exitcode of the specified program.</dd> 
<dt><b>&lt;</b></dt> 
<dd>Check if the total length of the mail is shorter than the specified (in decimal) number of bytes.</dd> 
<dt><b>&gt;</b></dt> 
<dd>Analogous to '&lt;'.</dd> 
<dt><b>variablename <i>??</i></b></dt> 
<dd>Match the remainder of this condition against the value of this environment variable (which cannot be a pseudo variable). A special case is if variablename is equal to `B', `H', `HB' or `BH'; this merely overrides the default header/body search area defined by the initial flags on this recipe.</dd> 
<dt><b>\</b></dt> 
<dd>To quote any of the above at the start of the line.</dd>
</dl> <h3>Local lockfile</h3>
<p>If you put a second (trailing) ':' on the first recipe line, then procmail will use a <i>locallockfile</i> (for this recipe only). You can optionally specify the locallockfile to use; if you don't however, procmail will use the destination filename (or the filename following the first '&gt;&gt;') and will append $LOCKEXT to it.</p> <h3>Recipe action line</h3>
<p>The action line can start with the following characters: <br/>
</p>
<dl> 
<dt><b>!</b></dt> 
<dd>Forwards to all the specified mail addresses.</dd> 
<dt><b>|</b></dt> 
<dd>Starts the specified program, possibly in $SHELL if any of the characters $SHELLMETAS are spotted. You can optionally prepend this pipe symbol with <i>variable=</i>, which will cause stdout of the program to be captured in the environment <i>variable</i> (procmail will <b>not</b> terminate processing the rcfile at this point). If you specify just this pipe symbol, without any program, then procmail will pipe the mail to stdout.</dd> 
<dt><b>{</b></dt> 
<dd>Followed by at least one space, tab or newline will mark the start of a nesting block. Everything up till the next closing brace will depend on the conditions specified for this recipe. Unlimited nesting is permitted. The closing brace exists merely to delimit the block, it will <i>not</i> cause procmail to terminate in any way. If the end of a block is reached processing will continue as usual after the block. On a nesting block, the flags `H' and `B' only affect the conditions leading up to the block, the flags `h' and `b' have no effect whatsoever.</dd>
</dl>
<p>Anything else will be taken as a mailbox name (either a filename or a directory, absolute or relative to the current directory (see MAILDIR)). If it is a (possibly yet nonexistent) filename, the mail will be appended to it.</p>
<p>If it is a directory, the mail will be delivered to a newly created, guaranteed to be unique file named $MSGPREFIX* in the specified directory. If the mailbox name ends in &quot;/.&quot;, then this directory is presumed to be an MH folder; i.e., procmail will use the next number it finds available. If the mailbox name ends in &quot;/&quot;, then this directory is presumed to be a maildir folder; i.e., procmail will deliver the message to a file in a subdirectory named &quot;tmp&quot; and rename it to be inside a subdirectory named &quot;new&quot;. If the mailbox is specified to be an MH folder or maildir folder, procmail will create the necessary directories if they don't exist, rather than treat the mailbox as a non-existent filename. When procmail is delivering to directories, you can specify multiple directories to deliver to (procmail will do so utilising hardlinks). <br/>
</p> <h3>Environment variable defaults</h3>
<dl> 
<dt><b>LOGNAME, HOME and USER_SHELL</b></dt> 
<dd>Your (the recipient's) defaults</dd> 
<dt><b>SHELL</b></dt> 
<dd>/bin/sh</dd> 
<dt><b>PATH</b></dt> 
<dd>$HOME/bin :/usr/local/bin :/usr/bin :/bin (Except during the processing of an /etc/procmailrc file, when it will be set to `/usr/local/bin :/usr/bin :/bin'.)</dd> 
<dt><b>SHELLMETAS</b></dt> 
<dd>&amp; |&lt;&gt;~;?*[</dd> 
<dt><b>SHELLFLAGS</b></dt> 
<dd>-c</dd> 
<dt><b>ORGMAIL</b></dt> 
<dd>/var/mail/$LOGNAME <br/> (Unless <b>-m</b> has been specified, in which case it is unset)</dd> 
<dt><b>MAILDIR</b></dt> 
<dd>$HOME <br/> (Unless the name of the first successfully opened rcfile starts with `./' or if <b>-m</b> has been specified, in which case it defaults to `.')</dd> 
<dt><b>DEFAULT</b></dt> 
<dd>$ORGMAIL</dd> 
<dt><b>MSGPREFIX</b></dt> 
<dd>msg.</dd> 
<dt><b>SENDMAIL</b></dt> 
<dd>/usr/sbin/sendmail</dd> 
<dt><b>SENDMAILFLAGS</b></dt> 
<dd>-oi</dd> 
<dt><b>HOST</b></dt> 
<dd>The current hostname</dd> 
<dt><b>COMSAT</b></dt> 
<dd>no <br/> (If an rcfile is specified on the command line)</dd> 
<dt><b>PROCMAIL_VERSION</b></dt> 
<dd>3.24</dd> 
<dt><b>LOCKEXT</b></dt> 
<dd>.lock</dd>
</dl>
<p>Other cleared or preset environment variables are IFS, ENV and PWD.</p>
<p>For security reasons, upon startup procmail will wipe out all environment variables that are suspected of modifying the behavior of the runtime linker. <br/>
</p> <h3>Environment</h3>
<p>Before you get lost in the multitude of environment variables, keep in mind that all of them have reasonable defaults. <br/>
</p>
<dl> 
<dt><b>MAILDIR</b></dt> 
<dd>Current directory while procmail is executing (that means that all paths are relative to $MAILDIR).</dd> 
<dt><b>DEFAULT</b></dt> 
<dd>Default <b>mailbox</b> file (if not told otherwise, procmail will dump mail in this mailbox). Procmail will automatically use $DEFAULT$LOCKEXT as lockfile prior to writing to this mailbox. You do not need to set this variable, since it already points to the standard system mailbox.</dd> 
<dt><b>LOGFILE</b></dt> 
<dd>This file will also contain any error or diagnostic messages from procmail (normally none :-) or any other programs started by procmail. If this file is not specified, any diagnostics or error messages will be mailed back to the sender. See also <b>LOGABSTRACT</b>.</dd> 
<dt><b>VERBOSE</b></dt> 
<dd>You can turn on <i>extended diagnostics</i> by setting this variable to `yes' or `on', to turn it off again set it to `no' or `off'.</dd> 
<dt><b>LOGABSTRACT</b></dt> 
<dd>Just before procmail exits it logs an abstract of the delivered message in $LOGFILE showing the `From ' and `Subject:' fields of the header, what folder it finally went to and how long (in bytes) the message was. By setting this variable to `no', generation of this abstract is suppressed. If you set it to `all', procmail will log an abstract for every successful <i>delivering recipe</i> it processes.</dd> 
<dt><b>LOG</b></dt> 
<dd>Anything assigned to this variable will be appended to $LOGFILE.</dd> 
<dt><b>ORGMAIL</b></dt> 
<dd>Usually the system mailbox (<b>OR</b>i<b>G</b>inal <b>MAIL</b>box). If, for some obscure reason (like `<b>filesystem full</b>') the mail could not be delivered, then this mailbox will be the last resort. If procmail fails to save the mail in here (deep, deep trouble :-), then the mail will bounce back to the sender.</dd> 
<dt><b>LOCKFILE</b></dt> 
<dd>Global semaphore file. If this file already exists, procmail will wait until it has gone before proceeding, and will create it itself (cleaning it up when ready, of course). If more than one <i>lockfile</i> are specified, then the previous one will be removed before trying to create the new one. The use of a global lockfile is discouraged, whenever possible use locallockfiles (on a per recipe basis) instead.</dd> 
<dt><b>LOCKEXT</b></dt> 
<dd>Default extension that is appended to a destination file to determine what local <i>lockfile</i> to use (only if turned on, on a per-recipe basis).</dd> 
<dt><b>LOCKSLEEP</b></dt> 
<dd>Number of seconds procmail will sleep before retrying on a <i>lockfile</i> (if it already existed); if not specified, it defaults to 8 seconds.</dd> 
<dt><b>LOCKTIMEOUT</b></dt> 
<dd>Number of seconds that have to have passed since a <i>lockfile</i> was last modified/created before procmail decides that this must be an erroneously leftover lockfile that can be removed by force now. If zero, then no timeout will be used and procmail will wait forever until the lockfile is removed; if not specified, it defaults to 1024 seconds. This variable is useful to prevent indefinite hangups of <b>sendmail</b>/procmail. Procmail is immune to clock skew across machines.</dd> 
<dt><b>TIMEOUT</b></dt> 
<dd>Number of seconds that have to have passed before procmail decides that some child it started must be hanging. The offending program will receive a TERMINATE signal from procmail, and processing of the rcfile will continue. If zero, then no timeout will be used and procmail will wait forever until the child has terminated; if not specified, it defaults to 960 seconds.</dd> 
<dt><b>MSGPREFIX</b></dt> 
<dd>Filename prefix that is used when delivering to a directory (not used when delivering to a maildir or an MH directory).</dd> 
<dt><b>HOST</b></dt> 
<dd>If this is not the <i>hostname</i> of the machine, processing of the current <i>rcfile</i> will immediately cease. If other rcfiles were specified on the command line, processing will continue with the next one. If all rcfiles are exhausted, the program will terminate, but will not generate an error (i.e., to the mailer it will seem that the mail has been delivered).</dd> 
<dt><b>UMASK</b></dt> 
<dd>The name says it all (if it doesn't, then forget about this one :-). Anything assigned to UMASK is taken as an <b>octal</b> number. If not specified, the umask defaults to 077. If the umask permits o+x, all the mailboxes procmail delivers to directly will receive an o+x mode change. This can be used to check if new mail arrived.</dd> 
<dt><b>SHELLMETAS</b></dt> 
<dd>If any of the characters in SHELLMETAS appears in the line specifying a filter or program, the line will be fed to $SHELL instead of being executed directly.</dd> 
<dt><b>SHELLFLAGS</b></dt> 
<dd>Any invocation of $SHELL will be like: <br/> &quot;$SHELL&quot; &quot;$SHELLFLAGS&quot; &quot;$*&quot;;</dd> 
<dt><b>SENDMAIL</b></dt> 
<dd>If you're not using the <i>forwarding</i> facility don't worry about this one. It specifies the program being called to forward any mail. <br/> It gets invoked as: &quot;$SENDMAIL&quot; $SENDMAILFLAGS &quot;$@&quot;;</dd> 
<dt><b>NORESRETRY</b></dt> 
<dd>Number of retries that are to be made if any `<b>process table full</b>', `<b>file table full</b>', `<b>out of memory</b>' or `<b>out of swap space</b>' error should occur. If this number is negative, then procmail will retry indefinitely; if not specified, it defaults to 4 times. The retries occur with a $SUSPEND second interval. The idea behind this is that if, e.g., the <i>swap</i> <i>space</i> has been exhausted or the <i>process</i> <i>table</i> is full, usually several other programs will either detect this as well and abort or crash 8-), thereby freeing valuable <i>resources</i> for procmail.</dd> 
<dt><b>SUSPEND</b></dt> 
<dd>Number of seconds that procmail will pause if it has to wait for something that is currently unavailable (memory, fork, etc.); if not specified, it will default to 16 seconds. See also: <b>LOCKSLEEP</b>.</dd> 
<dt><b>LINEBUF</b></dt> 
<dd>Length of the internal line buffers, cannot be set smaller than 128. All lines read from the <i>rcfile</i> should not exceed $LINEBUF characters before and after expansion. If not specified, it defaults to 2048. This limit, of course, does <i>not</i> apply to the mail itself, which can have arbitrary line lengths, or could be a binary file for that matter. See also PROCMAIL_OVERFLOW.</dd> 
<dt><b>DELIVERED</b></dt> 
<dd>If set to `yes' procmail will pretend (to the mail agent) the mail has been delivered. If mail cannot be delivered after having met this assignment (set to `yes'), the mail will be lost (i.e., it will not bounce).</dd> 
<dt><b>TRAP</b></dt> 
<dd>When procmail terminates of its own accord and not because it received a signal, it will execute the contents of this variable. A copy of the mail can be read from stdin. Any output produced by this command will be appended to $LOGFILE. Possible uses for TRAP are: removal of temporary files, logging customised abstracts, etc. See also <b>EXITCODE</b> and <b>LOGABSTRACT</b>.</dd> 
<dt><b>EXITCODE</b></dt> 
<dd>By default, procmail returns an exitcode of zero (success) if it successfully delivered the message or if the <b>HOST</b> variable was misset and there were no more rcfiles on the command line; otherwise it returns failure. Before doing so, procmail examines the value of this variable. If it is set to a positive numeric value, procmail will instead use that value as its exitcode. If this variable is set but empty and <b>TRAP</b> is set, procmail will set the exitcode to whatever the <b>TRAP</b> program returns. If this variable is not set, procmail will set it shortly before calling up the <b>TRAP</b> program.</dd> 
<dt><b>LASTFOLDER</b></dt> 
<dd>This variable is assigned to by procmail whenever it is delivering to a folder or program. It always contains the name of the last file (or program) procmail delivered to. If the last delivery was to several directory folders together then $LASTFOLDER will contain the hardlinked filenames as a space separated list.</dd> 
<dt><b>MATCH</b></dt> 
<dd>This variable is assigned to by procmail whenever it is told to extract text from a matching regular expression. It will contain all text matching the regular expression past the `<b>\/</b>' token.</dd> 
<dt><b>SHIFT</b></dt> 
<dd>Assigning a positive value to this variable has the same effect as the `shift' command in <b><a href="/docs/linux/man/1-sh/">sh</a></b>(1). This command is most useful to extract extra arguments passed to procmail when acting as a generic mailfilter.</dd> 
<dt><b>INCLUDERC</b></dt> 
<dd>Names an rcfile (relative to the current directory) which will be included here as if it were part of the current rcfile. Nesting is permitted and only limited by systems resources (memory and file descriptors). As no checking is done on the permissions or ownership of the rcfile, users of <b>INCLUDERC</b> should make sure that only trusted users have write access to the included rcfile or the directory it is in. Command line assignments to <b>INCLUDERC</b> have no effect.</dd> 
<dt><b>SWITCHRC</b></dt> 
<dd>Names an rcfile (relative to the current directory) to which processing will be switched. If the named rcfile doesn't exist or is not a normal file or /dev/null then an error will be logged and processing will continue in the current rcfile. Otherwise, processing of the current rcfile will be aborted and the named rcfile started. Unsetting <b>SWITCHRC</b> aborts processing of the current rcfile as if it had ended at the assignment. As with <b>INCLUDERC</b>, no checking is done on the permissions or ownership of the rcfile and command line assignments have no effect.</dd> 
<dt><b>PROCMAIL_VERSION</b></dt> 
<dd>The version number of the running procmail binary.</dd> 
<dt><b>PROCMAIL_OVERFLOW</b></dt> 
<dd>This variable will be set to a non-empty value if procmail detects a buffer overflow. See the <b>BUGS</b> section below for other details of operation when overflow occurs.</dd> 
<dt><b>COMSAT</b></dt> 
<dd><b>Comsat</b>(8)/<b>biff</b>(1) notification is on by default, it can be turned off by setting this variable to `no'. Alternatively the biff-service can be customised by setting it to either `service@', `@hostname', or `service@hostname'. When not specified it defaults to biff@localhost.</dd> 
<dt><b>DROPPRIVS</b></dt> 
<dd>If set to `yes' procmail will drop all privileges it might have had (suid or sgid). This is only useful if you want to guarantee that the bottom half of the /etc/procmailrc file is executed on behalf of the recipient.</dd>
</dl> <h3>Extended regular expressions</h3>
<p>The following tokens are known to both the procmail internal egrep and the standard <b><a href="/docs/linux/man/1-egrep/">egrep</a></b>(1) (beware that some egrep implementations include other non-standard extensions; in particular, the repetition operator <b>{</b> is not supported by procmail's egrep): <br/>
</p>
<dl> 
<dt><b>^</b></dt> 
<dd>Start of a line.</dd> 
<dt><b>$</b></dt> 
<dd>End of a line.</dd> 
<dt><b>.</b></dt> 
<dd>Any character except a newline.</dd> 
<dt><b>a*</b></dt> 
<dd>Any sequence of zero or more a's.</dd> 
<dt><b>a+</b></dt> 
<dd>Any sequence of one or more a's.</dd> 
<dt><b>a?</b></dt> 
<dd>Either zero or one a.</dd> 
<dt><b>[^-a-d]</b></dt> 
<dd>Any character which is <b>not</b> either a dash, a, b, c, d or newline.</dd> 
<dt><b>de|abc</b></dt> 
<dd>Either the sequence `de' or `abc'.</dd> 
<dt><b>(abc)*</b></dt> 
<dd>Zero or more times the sequence `abc'.</dd> 
<dt><b>\.</b></dt> 
<dd>Matches a single dot; use \ to quote any of the magic characters to get rid of their special meaning. See also $\ variable substitution.</dd>
</dl>
<p>These were only samples, of course, any more complex combination is valid as well.</p>
<p>The following token meanings are special procmail extensions: <br/>
</p>
<dl> 
<dt><b>^</b> or <b>$</b></dt> 
<dd>Match a newline (for multiline matches).</dd> 
<dt><b>^^</b></dt> 
<dd>Anchor the expression at the very start of the search area, or if encountered at the end of the expression, anchor it at the very end of the search area.</dd> 
<dt><b>\&lt;</b> or <b>\&gt;</b></dt> 
<dd>Match the character before or after a word. They are merely a shorthand for `[^a-zA-Z0-9_]', but can also match newlines. Since they match actual characters, they are only suitable to delimit words, not to delimit inter-word space.</dd> 
<dt><b>\/</b></dt> 
<dd>Splits the expression in two parts. Everything matching the right part will be assigned to the MATCH environment variable.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Look in the <b><a href="/docs/linux/man/5-procmailex/">procmailex</a></b>(5) man page.</p> <h2>CAVEATS</h2>
<p>Continued lines in an action line that specifies a program always have to end in a backslash, even if the underlying shell would not need or want the backslash to indicate continuation. This is due to the two pass parsing process needed (first procmail, then the shell (or not, depending on <b>SHELLMETAS</b>)).</p>
<p>Don't put comments on the regular expression condition lines in a recipe, these lines are fed to the internal egrep <i>literally</i> (except for continuation backslashes at the end of a line).</p>
<p>Leading whitespace on continued regular expression condition lines is usually ignored (so that they can be indented), but <b>not</b> on continued condition lines that are evaluated according to the <b><a href="/docs/linux/man/1-sh/">sh</a></b>(1) substitution rules inside double quotes.</p>
<p>Watch out for deadlocks when doing unhealthy things like forwarding mail to your own account. Deadlocks can be broken by proper use of <b>LOCKTIMEOUT</b>.</p>
<p>Any default values that procmail has for some environment variables will <b>always</b> override the ones that were already defined. If you really want to override the defaults, you either have to put them in the <b>rcfile</b> or on the command line as arguments.</p>
<p>The /etc/procmailrc file cannot change the PATH setting seen by user rcfiles as the value is reset when procmail finishes the /etc/procmailrc file. While future enhancements are expected in this area, recompiling procmail with the desired value is currently the only correct solution.</p>
<p>Environment variables set <b>inside</b> the shell-interpreted-`|' action part of a recipe will <b>not</b> retain their value after the recipe has finished since they are set in a subshell of procmail. To make sure the value of an environment variable is retained you have to put the assignment to the variable before the leading `|' of a recipe, so that it can capture stdout of the program.</p>
<p>If you specify only a `h' or a `b' flag on a delivering recipe, and the recipe matches, then, unless the `c' flag is present as well, the body respectively the header of the mail will be silently lost. <br/>
</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-procmail/">procmail</a></b>(1), <b><a href="/docs/linux/man/5-procmailsc/">procmailsc</a></b>(5), <b><a href="/docs/linux/man/5-procmailex/">procmailex</a></b>(5), <b><a href="/docs/linux/man/1-sh/">sh</a></b>(1), <b><a href="/docs/linux/man/1-csh/">csh</a></b>(1), <b><a href="/docs/linux/man/1-mail/">mail</a></b>(1), <b><a href="/docs/linux/man/1-mailx/">mailx</a></b>(1), <b><a href="/docs/linux/man/1-uucp/">uucp</a></b>(1), <b><a href="/docs/linux/man/5-aliases/">aliases</a></b>(5), <b>sendmail</b>(8), <b><a href="/docs/linux/man/1-egrep/">egrep</a></b>(1), <b>regexp</b>(5), <b><a href="/docs/linux/man/1-grep/">grep</a></b>(1), <b>biff</b>(1), <b>comsat</b>(8), <b><a href="/docs/linux/man/1-lockfile/">lockfile</a></b>(1), <b><a href="/docs/linux/man/1-formail/">formail</a></b>(1)</p> <h2>BUGS</h2>
<p>The only substitutions of environment variables that can be handled by procmail itself are of the type $name, ${name}, ${name:-text}, ${name:+text}, ${name-text}, ${name+text}, $\name, $#, $n, $$, $?, $_, $- and $=; whereby $\name will be substituted by the all-magic-regular-expression-characters-disarmed equivalent of $name, $_ by the name of the current rcfile, $- by $LASTFOLDER and $= will contain the score of the last recipe. Furthermore, the result of $\name substitution will never be split on whitespace. When the <b>-a</b> or <b>-m</b> options are used, $# will expand to the number of arguments so specified and &quot;$@&quot; (the quotes are required) will expand to the specified arguments. However, &quot;$@&quot; will only be expanded when used in the argument list to a program, and then only one such occurrence will be expanded.</p>
<p>Unquoted variable expansions performed by procmail are always split on space, tab, and newline characters; the IFS variable is not used internally.</p>
<p>Procmail does not support the expansion of `~'.</p>
<p>A line buffer of length $LINEBUF is used when processing the <i>rcfile</i>, any expansions that don't fit within this limit will be truncated and PROCMAIL_OVERFLOW will be set. If the overflowing line is a condition or an action line, then it will be considered failed and procmail will continue processing. If it is a variable assignment or recipe start line then procmail will abort the entire rcfile.</p>
<p>If the global lockfile has a <i>relative</i> path, and the current directory is not the same as when the global lockfile was created, then the global lockfile will not be removed if procmail exits at that point (remedy: use <i>absolute</i> paths to specify global lockfiles).</p>
<p>If an rcfile has a <i>relative</i> path and when the rcfile is first opened <b>MAILDIR</b> contains a relative path, and if at one point procmail is instructed to clone itself and the current directory has changed since the rcfile was opened, then procmail will not be able to clone itself (remedy: use an <i>absolute</i> path to reference the rcfile or make sure MAILDIR contains an absolute path as the rcfile is opened).</p>
<p>A locallockfile on the recipe that marks the start of a non-forking nested block does not work as expected.</p>
<p>When capturing stdout from a recipe into an environment variable, exactly one trailing newline will be stripped.</p>
<p>Some non-optimal and non-obvious regexps set MATCH to an incorrect value. The regexp can be made to work by removing one or more unneeded '*', '+', or '?' operators on the left-hand side of the \/ token. <br/>
</p> <h2>MISCELLANEOUS</h2>
<p>If the regular expression contains `<b>^TO_</b>' it will be substituted by `<b>(^((Original-)?(Resent-)?(To |Cc |Bcc) |(X-Envelope |Apparently(-Resent)?)-To) :(.*[^-a-zA-Z0-9_.])?)</b>', which should catch all destination specifications containing a specific <i>address</i>.</p>
<p>If the regular expression contains `<b>^TO</b>' it will be substituted by `<b>(^((Original-)?(Resent-)?(To |Cc |Bcc) |(X-Envelope |Apparently(-Resent)?)-To) :(.*[^a-zA-Z])?)</b>', which should catch all destination specifications containing a specific <i>word</i>.</p>
<p>If the regular expression contains `<b>^FROM_DAEMON</b>' it will be substituted by `<b>(^(Mailing-List : |Precedence :.*(junk |bulk |list) |To : Multiple recipients of |(((Resent-)?(From |Sender) |X-Envelope-From) : |&gt;?From )([^&gt;]*[^(.%@a-z0-9])?(Post(ma?(st(e?r)? |n) |office) |(send)?Mail(er)? |daemon |m(mdf |ajordomo) |n?uucp |LIST(SERV |proc) |NETSERV |o(wner |ps) |r(e(quest |sponse) |oot) |b(ounce |bs\.smtp) |echo |mirror |s(erv(ices? |er) |mtp(error)? |ystem) |A(dmin(istrator)? |MMGR |utoanswer))(([^).! :a-z0-9][-_a-z0-9]*)?[%@&gt;\t ][^&lt;)]*(\(.*\).*)?)?$([^&gt;] |$)))</b>', which should catch mails coming from most daemons (how's that for a regular expression :-).</p>
<p>If the regular expression contains `<b>^FROM_MAILER</b>' it will be substituted by `<b>(^(((Resent-)?(From |Sender) |X-Envelope-From) : |&gt;?From )([^&gt;]*[^(.%@a-z0-9])?(Post(ma(st(er)? |n) |office) |(send)?Mail(er)? |daemon |mmdf |n?uucp |ops |r(esponse |oot) |(bbs\.)?smtp(error)? |s(erv(ices? |er) |ystem) |A(dmin(istrator)? |MMGR))(([^).! :a-z0-9][-_a-z0-9]*)?[%@&gt;\t ][^&lt;)]*(\(.*\).*)?)?$([^&gt;] |$))</b>' (a stripped down version of `<b>^FROM_DAEMON</b>'), which should catch mails coming from most mailer-daemons.</p>
<p>When assigning boolean values to variables like VERBOSE, DELIVERED or COMSAT, procmail accepts as true every string starting with: a non-zero value, `on', `y', `t' or `e'. False is every string starting with: a zero value, `off', `n', `f' or `d'.</p>
<p>If the action line of a recipe specifies a program, a sole backslash-newline pair in it on an otherwise empty line will be converted into a newline.</p>
<p>The regular expression engine built into procmail does not support named character classes. <br/>
</p> <h2>NOTES</h2>
<p>Since unquoted leading whitespace is generally ignored in the rcfile you can indent everything to taste.</p>
<p>The leading `|' on the action line to specify a program or filter is stripped before checking for $SHELLMETAS.</p>
<p>Files included with the INCLUDERC directive containing only environment variable assignments can be shared with sh.</p>
<p>The current behavior of assignments on the command line to <b>INCLUDERC</b> and <b>SWITCHRC</b> is not guaranteed, has been changed once already, and may be changed again or removed in future releases.</p>
<p>For <i>really</i> complicated processing you can even consider calling <b>procmail</b> recursively.</p>
<p>In the old days, the `:0' that marks the beginning of a recipe, had to be changed to `:n', whereby `n' denotes the number of conditions that follow. <br/>
</p> <h2>AUTHORS</h2>
<p>Stephen R. van den Berg</p> <pre>&lt;srb@cuci.nl&gt;</pre>
