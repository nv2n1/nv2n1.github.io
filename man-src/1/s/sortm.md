---

title: "sortm(1)"
name: "sortm"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sortm/"
description: "sortm – sort nmh messages"
---

<p>sortm – sort nmh messages</p> <h2>SYNOPSIS</h2>
<pre><code>sortm [-help] [-version] [+folder] [msgs] [-all | -noall] [-datefield field] [-textfield field] [-notextfield] [-limit days] [-nolimit] [-check | -nocheck] [-verbose | -noverbose]</code></pre><h2>DESCRIPTION</h2>
<p><b>sortm</b> sorts the specified messages in the named folder according to the chronological order of the “Date:” field of each message.</p>
<p>If no messages are specified, the default is all messages in the folder. However, if no messages are specified and the <b>-noall</b> switch is enabled, then <b>sortm</b> reports that as an error and exits with non-zero status. <b>-noall</b> is most useful in the user's profile, to avoid inadvertent sorting of an entire folder. The <b>-all</b> switch can then be used on the command line to disable it. Of course, a message specification of <i>all</i> can be used in any case.</p>
<p>The <b>-verbose</b> switch directs <b>sortm</b> to tell the user the general actions that it is taking to place the folder in sorted order.</p>
<p>The <b>-datefield</b> <i>field</i> switch tells <b>sortm</b> the name of the field to use when making the date comparison. If the user has a special field in each message, such as “BB-Posted:” or “Delivery-Date:”, then the <b>-datefield</b> switch can be used to direct <b>sortm</b> which field to examine.</p>
<p>The <b>-textfield</b> <i>field</i> switch causes <b>sortm</b> to sort messages by the specified text field. All characters except letters and numbers are stripped and the resulting strings are sorted datefield-major, textfield-minor, using a case insensitive comparison. If this field is “subject”, any leading &quot;re:&quot; is stripped off.</p>
<p>With <b>-textfield</b> <i>field</i>, if <b>-limit</b> <i>days</i> is specified, messages with the same textfields that are dated within `days' of each other appear together. Specifying <b>-nolimit</b> makes the limit infinity. With <b>-limit</b> <i>0</i>, the sort is instead simply textfield-major.</p>
<p>For example, to order a folder by date-major, grouping messages with the same subject on the same date together, use:</p>

<p>sortm -textfield subject +folder</p>
<p><b>sortm</b> always issues a warning for each message that is missing a “Date:” field, has a “Date:” field that cannot be parsed, or has a format error in any header field. With the <b>-check</b> switch, <b>sortm</b> inhibits all modifications to the folder if there are any such messages, and exits with non-zero status. With the default of <b>-nocheck</b>, <b>sortm</b> sorts messages with a missing or invalid “Date:” field using their file modification times.</p>
<p>When ordering messages based on their dates, if they have the same dates, their original message order is preserved.</p> <h2>FILES</h2>
<pre>^$HOME/.mh_profile~^The user profile</pre> <h2>PROFILE COMPONENTS</h2>
<pre>^Path:~^To determine the user's nmh directory
^Current-Folder:~^To find the default current folder</pre> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-folder/">folder</a></i>(1)</p> <h2>DEFAULTS</h2>
<pre>`<b>+folder</b>' defaults to the current folder
`<b>msgs</b>' defaults to all without -noall, has no default with -noall
`<b>-all</b>'
`<b>-datefield</b>' defaults to date
`<b>-notextfield</b>'
`<b>-noverbose</b>'
`<b>-nolimit</b>'
`<b>-nocheck</b>'</pre> <h2>CONTEXT</h2>
<p>If a folder is given, it will become the current folder. If the current message is moved, <b>sortm</b> will preserve its status as current.</p> <h2>HISTORY</h2>
<p>Timezones used to be ignored when comparing dates: they aren't any more.</p>
<p>Messages which were in the folder, but not specified by `msgs', used to be moved to the end of the folder; now such messages are left untouched.</p>
<p><b>sortm</b> sometimes did not preserve the message numbering in a folder (e.g., messages 1, 3, and 5, might have been renumbered to 1, 2, 3 after sorting). This was a bug, and has been fixed. To compress the message numbering in a folder, use “<b>folder -pack</b>” as always.</p> <h2>BUGS</h2>
<p>When <b>sortm</b> complains about a message which it can't temporally order, it complains about the message number <i>prior</i> to sorting. It should indicate what the message number will be <b>after</b> sorting.</p>
