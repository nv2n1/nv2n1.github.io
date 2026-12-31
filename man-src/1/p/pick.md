---

title: "pick(1)"
name: "pick"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pick/"
description: "pick – search nmh messages"
---

<p>pick – search nmh messages</p> <h2>SYNOPSIS</h2>
<p>pick [-help] [-version] [+folder] [msgs] [-reverse ...] [-and ...] [-or ...] [-not ...] [-lbrace ... -rbrace] [--component pattern] [-cc pattern] [-date pattern] [-from pattern] [-search pattern] [-subject pattern] [-to pattern] [-after date] [-before date] [-datefield field] [-sequence name ...] [-nosequence] [-public | -nopublic] [-zero | -nozero] [-list | -nolist] [-debug]</p><p>typical usage:</p><pre><code>scan `pick -from jones`
pick -to holloway -sequence select
show `pick -before friday`</code></pre><h2>DESCRIPTION</h2>
<p><b>pick</b> searches within a folder for messages with the specified contents, and then identifies those messages. Two types of search primitives are available: pattern matching and date constraint operations.</p>
<p>A modified <i><a href="/docs/linux/man/1-grep/">grep</a></i>(1) is used to perform the matching, so the full regular expression (see <i><a href="/docs/linux/man/1-ed/">ed</a></i>(1)) facility is available within <i>pattern</i>. With <b>-search</b>, <i>pattern</i> is used directly, and with the others, the grep pattern constructed is:</p>

<p>`component[ \t]*:.*pattern'</p>
<p>This means that the pattern specified for a <b>-search</b> will be found everywhere in the message, including the header and the body, while the other pattern matching requests are limited to the single specified component. The expression</p>

<p>`--component pattern'</p>
<p>is a shorthand for specifying</p>

<p>`-search “component[ \t]*:.*pattern” '</p>
<p>It is used to pick a component which is not one of “To:”, “cc:”, “Date:”, “From:”, or “Subject:”. An example is “<b>pick --reply-to pooh</b>”.</p>
<p>Pattern matching is performed on a per-line basis. Within the header of the message, each component is treated as one long line, but in the body, each line is separate. Lower-case letters in the search pattern will match either lower or upper case in the message, while upper case will match only upper case.</p>
<p>Note that since the <b>-date</b> switch is a pattern matching operation (as described above), to find messages sent on a certain date the pattern string must match the text of the “Date:” field of the message.</p>
<p>Independent of any pattern matching operations requested, the switches <b>-after</b> <i>date</i> or <b>-before</b> <i>date</i> may also be used to introduce date/time constraints on all of the messages. By default, the “Date:” field is consulted, but if another date-yielding field (such as “BB-Posted:” or “Delivery-Date:”) should be used, the <b>-datefield</b> <i>field</i> switch may be used.</p>
<p>With <b>-before</b> and <b>-after</b>, <b>pick</b> will actually parse the date fields in each of the messages specified in `msgs' and compare them to the date/time specified. If <b>-after</b> is given, then only those messages whose “Date:” field value is chronologically after the date specified will be considered. The <b>-before</b> switch specifies the complementary action.</p>
<p>Both the <b>-after</b> and <b>-before</b> switches take legal RFC 822-style date specifications as arguments. <b>pick</b> will default certain missing fields so that the entire date need not be specified. These fields are (in order of defaulting): timezone, time and timezone, date, date and timezone. All defaults are taken from the current date, time, and timezone.</p>
<p>In addition to RFC 822-style dates, <b>pick</b> will also recognize any of the days of the week (“sunday”, “monday”, and so on), and the special dates “today”, “yesterday” (24 hours ago), and “tomorrow” (24 hours from now). All days of the week are judged to refer to a day in the past (e.g., telling <i>pick</i> “saturday” on a “tuesday” means “last saturday” not “this saturday”).</p>
<p>Finally, in addition to these special specifications, <b>pick</b> will also honor a specification of the form “-dd”, which means “dd days ago”.</p>
<p>Use the <b>-reverse</b> switch to make <b>pick</b> find matching messages in reverse order, working from the highest message number down to the lowest. This can be useful in searching for recent messages in large folders, for example,</p>
 <pre>pick -reverse -from frated | xargs -n1 scan</pre> <p><b>pick</b> supports complex boolean operations on the searching primitives with the <b>-and</b>, <b>-or</b>, <b>-not</b>, and <b>-lbrace</b> <b>...</b> <b>-rbrace</b> switches. For example,</p>
 <pre>pick -after yesterday -and
     -lbrace -from freida -or -from fear -rbrace</pre> <p>identifies messages recently sent by “frieda” or “fear”.</p>
<p>The matching primitives take precedence over the <b>-not</b> switch, which in turn takes precedence over <b>-and</b> which in turn takes precedence over <b>-or</b>. To override the default precedence, the <b>-lbrace</b> and <b>-rbrace</b> switches are provided, which act just like opening and closing parentheses in logical expressions.</p>
<p>If no search criteria are given, all the messages specified on the command line are selected (this defaults to “all”).</p>
<p>Once the search has been performed, if the <b>-list</b> switch is given, the message numbers of the selected messages are written to the standard output separated by newlines. This is <i>extremely</i> useful for quickly generating arguments for other <b>nmh</b> programs by using the “backquoting” syntax of the shell. For example, the command</p>

<p>scan `pick +todo -after “31 Mar 83 0123 PST”`</p>
<p>says to <b>scan</b> those messages in the indicated folder which meet the appropriate criterion. Note that since <b>pick</b>'s context changes are written out prior to <b>scan</b>'s invocation, you need not give the folder argument to <b>scan</b> as well.</p>
<p>The <b>-sequence</b> <i>name</i> switch may be given once for each sequence the user wishes to define. For each sequence named, that sequence will be defined to mean exactly those messages selected by <b>pick</b>. For example,</p>

<p>pick -from frated -seq fred</p>
<p>defines a new message sequence for the current folder called “fred” which contains exactly those messages that were selected.</p>
<p>The <b>-nosequence</b> switch will disable all previously named sequences, allowing those established by a profile component to be overridden.</p>
<p>By default, <b>pick</b> will zero a sequence before adding it. This action can be disabled with the <b>-nozero</b> switch, which means that the messages selected by <b>pick</b> will be added to the sequence, if it already exists, and any messages already a part of that sequence will remain so.</p>
<p>The <b>-public</b> and <b>-nopublic</b> switches are used by <b>pick</b> in the same way <b>mark</b> uses them.</p>
<p>The <b>-debug</b> switch causes pick to output a representation of the search pattern.</p> <h3>Output when no messages are matched</h3>
<p>If <b>pick</b> is used in a backquoted operation, such as</p>

<p>scan `pick -from jones`</p>
<p>and <b>pick</b> selects no messages (e.g., no messages are from “jones”), then the shell will still run the outer command (e.g., <b>scan</b>). Since no messages were matched, <b>pick</b> produced no output, and the argument given to the outer command as a result of backquoting <b>pick</b> is empty. In the case of <b>nmh</b> programs, the outer command now acts as if the default `msg' or `msgs' should be used (e.g., “all” in the case of <b>scan</b>). To prevent this unexpected behavior, if <b>-list</b> was given, and if its standard output is not a tty, then <b>pick</b> outputs the illegal message number “0” when it fails. This lets the outer command fail gracefully as well.</p> <h2>FILES</h2>
<pre>^$HOME/.mh_profile~^The user profile</pre> <h2>PROFILE COMPONENTS</h2>
<pre>^Path:~^To determine the user's nmh directory
^Current-Folder:~^To find the default current folder</pre> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-mark/">mark</a></i>(1)</p> <h2>DEFAULTS</h2>
<pre>`<b>+folder</b>' defaults to the current folder
`<b>msgs</b>' defaults to all
`<b>-datefield date</b>'
`<b>-zero</b>'
`<b>-list</b>' is the default if no `-sequence', `-nolist' otherwise</pre> <h2>CONTEXT</h2>
<p>If a folder is given, it will become the current folder.</p> <h2>HISTORY</h2>
<p>In previous versions of <b>MH</b>, the <b>pick</b> command would <b>show</b>, <b>scan</b>, or <b>refile</b> the selected messages. This was rather “inverted logic” from the Unix point of view, so <b>pick</b> was changed to define sequences and output those sequences. Hence, <b>pick</b> can be used to generate the arguments for all other <b>MH</b> commands, instead of giving <b>pick</b> endless switches for invoking those commands itself.</p>
<p>Also, previous versions of <b>pick</b> balked if you didn't specify a search string or a date/time constraint. The current version does not, and merely matches the messages you specify. This lets you type something like:</p>

<p>show `pick last:20 -seq fear`</p>
<p>instead of typing</p>
 <pre>mark -add -nozero -seq fear last:20
show fear</pre> <p>Finally, timezones used to be ignored when comparing dates: they aren't any more.</p> <h2>HELPFUL HINTS</h2>
<p>Use “<b>pick sequence -list</b>” to enumerate the messages in a sequence (such as for use by a shell script).</p> <h2>BUGS</h2>
<p>Any occurrence of <b>-datefield</b> must occur prior to the <b>-after</b> or <b>-before</b> switch it applies to.</p>
<p>The pattern syntax “[l-r]” is not supported; each letter to be matched must be included within the square brackets.</p>
