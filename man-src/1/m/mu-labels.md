---
title: "mu-labels(1)"
name: "mu-labels"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mu-labels/"
description: "mu-labels – attach labels to messages. Export labels to file, and import them."
---

<p>mu-labels – attach labels to messages. Export labels to file, and import them.</p> <h2>SYNOPSIS</h2>
<p>mu [COMMON-OPTIONS] labels update [UPDATE-OPTIONS] "&lt;query&gt;" --labels [{+,-}&lt;label&gt;]...</p><p>mu [COMMON-OPTIONS] labels list</p><p>mu [COMMON-OPTIONS] labels list-restore</p><p>mu [COMMON-OPTIONS] labels clear [CLEAR-OPTIONS] "&lt;query&gt;"</p><p>mu [COMMON-OPTIONS] labels export [&lt;file&gt;]</p><p>mu [COMMON-OPTIONS] labels import &lt;file&gt;</p><h2>DESCRIPTION</h2>
<p><b>mu labels</b> is the sub-command for adding and removing and listing message labels.</p>

<p>A label is a string associated with a message.</p>

<p><b>mu labels</b> has six sub-commands (i.e., 'sub-sub-commands'):</p>

<dl> 
<dt>—</dt> 
<dd><b>update</b> for changing the labels for the messages matching some query</dd> 
<dt>—</dt> 
<dd><b>clear</b> for clearing all labels from messages matching some query</dd> 
<dt>—</dt> 
<dd><b>list</b> to list all labels that are used in the store</dd> 
<dt>—</dt> 
<dd><b>list-restore</b> to restore the list of labels from the database (store)</dd> 
<dt>—</dt> 
<dd><b>export</b> to write the label information to a file</dd> 
<dt>—</dt> 
<dd><b>import</b> the read label information from a file  </dd>
</dl>
<p><b>Important</b>: unlike other message metadata stored by <b>mu</b>, labels <i>cannot</i> be restored by merely re-indexing messages, since the information is not part of the message files. Hence, to avoid loosing label information, you must <b>export</b> it before re-indexing, and <b>import</b> afterwards.</p> <h2>UPDATE OPTIONS</h2>
<p>The <b>update</b> command changes the labels for messages that match some query. The query must be recognized as a <i>single</i> parameter; hence, it must be quoted when using from a shell.</p> <h3>--labels</h3>
<p>a comma-separated list of labels, each prefixed with either <b>+</b> to add that label, or <b>-</b> to remove it. See <b>VALID LABELS</b>.</p>

<p><b>mu4e</b> users: note the difference, in <b>mu4e</b> the label expressions are <i>space</i>-separated, here they are <i>comma</i>-separated.</p> <h3>--dry-run</h3>
<p>only print what <i>would</i> change, but do not change anything</p> <h3>--muhome</h3>
<p>Use a non-default directory to store and read the database, write the logs, etc. By default, <b>mu</b> uses the XDG Base Directory Specification (e.g. on GNU/Linux this defaults to <i>~/.cache/mu</i> and <i>~/.config/mu</i>). Earlier versions of <b>mu</b> defaulted to <i>~/.mu</i>, which now requires <b>--muhome=~/.mu</b>.</p>

<p>The environment variable <b>MUHOME</b> can be used as an alternative to <b>--muhome</b>. The latter has precedence.</p> <h2>CLEAR OPTIONS</h2>
<p>The <b>clear</b> command removes all labels from messages that match some query. As with <b>update</b>, the query must be recognized as a single parameter, i.e., quote it when using a shell.</p> <h3>--dry-run</h3>
<p>only print what <i>would</i> change, but do not change anything</p> <h3>--muhome</h3>
<p>Use a non-default directory to store and read the database, write the logs, etc. By default, <b>mu</b> uses the XDG Base Directory Specification (e.g. on GNU/Linux this defaults to <i>~/.cache/mu</i> and <i>~/.config/mu</i>). Earlier versions of <b>mu</b> defaulted to <i>~/.mu</i>, which now requires <b>--muhome=~/.mu</b>.</p>

<p>The environment variable <b>MUHOME</b> can be used as an alternative to <b>--muhome</b>. The latter has precedence.</p> <h2>LIST OPTIONS</h2>
<p>The <b>list</b> command lists all the labels that are currently in use in the store. This is the information is used for auto-completion in <b>mu4e</b>.</p>

<p>With the (global, directly after <b>mu) *--verbose</b> option, this also includes the counts.</p> <h2>LIST-RESTORE OPTIONS</h2>
<p>It is possible that the list of labels (as per the <b>list</b> sub-command) gets outdated for various reasons. With <b>list-restore</b>, this list get refreshed with the actual labels as seen in the store.</p> <h2>EXPORT OPTIONS</h2>
<p>The <b>export</b> command takes the labels in the store and the messages they apply to, and writes this information to a file. You can <b>import</b> this file later, to restore the labels. The command takes a path to a file or a directory (ending in `/') as its argument.</p>

<p>If a file is specified, <b>mu</b> writes the export to it.</p>

<p>If a directory is specified, <b>mu</b> writes to a file in that directory. The directory must already exist.</p>

<p>When neither is specified, <b>mu</b> writes to a file in the current directory.</p>

<p>See <b>EXPORT FORMAT</b> below for details about the format.</p> <h2>IMPORT OPTIONS</h2>
<p>The <b>import</b> command is for restoring the labels from a file created through <b>export</b> earlier. The command takes a path to a file as its argument.</p>

<p>See <b>EXPORT FORMAT</b> below for details on the format.</p> <h3>--dry-run</h3>
<p>only print what would change, but do not change anything</p> <h3>--muhome</h3>
<p>Use a non-default directory to store and read the database, write the logs, etc. By default, <b>mu</b> uses the XDG Base Directory Specification (e.g. on GNU/Linux this defaults to <i>~/.cache/mu</i> and <i>~/.config/mu</i>). Earlier versions of <b>mu</b> defaulted to <i>~/.mu</i>, which now requires <b>--muhome=~/.mu</b>.</p>

<p>The environment variable <b>MUHOME</b> can be used as an alternative to <b>--muhome</b>. The latter has precedence.</p> <h2>VALID LABELS</h2>
<p><b>mu</b> does not wish to limit your creativity, but nevertheless puts a few restrictions on what is accepted as a label.</p>

<dl> 
<dt>—</dt> 
<dd>a <b>valid label character</b> is any character that is not a control-character, not a blank, nor anything matching the regular expression [^</dd> 
<dt>—</dt> 
<dd>a <b>valid label</b> consists of one or more valid label characters, the first of which must <b>not</b> be either <b>+</b> or <b>-</b>  </dd>
</dl>
<p>Hence, some valid labels are: project-x<b>, c@pybara</b>, fn😃rb<b>, while some </b><i>invalid</i><b></b> <b>ones are: holiday plan</b><i> and +fancy$/dinner</i><b>.</b></p> <h2>EXPORT FORMAT</h2>
<p>The formats for import/export are text encoded as UTF-8. The first line starts with ;;<b> and some internal data. Empty lines are ignored.</b></p>

<p>Each entry represents the labels for a message. Messages without labels are not included.</p>

<p>An entry consists of three lines:</p>
<dl> 
<dt>1.</dt> 
<dd>The first line starts with path:<b> followed by the file-system path to the</b> <b>message.</b></dd> 
<dt>2.</dt> 
<dd>The second line starts with message-id:<b> followed by the message-id for the</b> <b>message.</b></dd> 
<dt>3.</dt> 
<dd>Finally, the third line starts with labels:<b> followed by a comma-separated</b> <b>list of labels for the message</b>  </dd>
</dl> <pre>path:/home/user/Maildir/inbox/cur/1720645394.99f64f5d81f42ba4.hyperion:2,S
message-id:669338009127192q7821feh1t826d0c4c90bd8fdf@mail.gmail.com
labels:foo,bar,cuux
</pre> <h3>Import using message-id</h3>
<p>The message-id:<b> line is only used if the message cannot be found using path:</b>.</p>

<p>This helps for the case where the precise file-system are not precisely the same as those used when exporting. This happens, for instance, when changes were made to the message flags since the export. Or when trying to import on a different machine with different paths.</p>

<p>In any case, when using the message-id for importing, any <i>duplicate</i> messages (messages with the same message-id), all get the same labels.</p> <h2>EXIT CODE</h2>
<p>This command returns 0 upon successful completion, or a non-zero exit code otherwise.</p>

<dl> 
<dt>0.</dt> 
<dd>success</dd> 
<dt>2.</dt> 
<dd>no matches found. Try a different query</dd> 
<dt>11.</dt> 
<dd>database schema mismatch. You need to re-initialize <b>mu</b>, see <b>mu-init</b>(1)</dd> 
<dt>19.</dt> 
<dd>failed to acquire lock. Some other program has exclusive access to the <b>mu</b> database</dd> 
<dt>99.</dt> 
<dd>caught an exception</dd>
</dl> <h2>EXAMPLES</h2>
<p>Some examples. For the query parameter, make sure to quote the query to ensure it is recognized as a single parameter.</p>

<p>Remove the label &quot;planet&quot; and add the label &quot;dwarf-planet&quot; to all messages that have &quot;pluto&quot; in their subject:</p>
 <pre>$ mu labels update &quot;subject:pluto&quot; --labels -planet,+dwarf-planet
</pre> 
<p>Clear all labels from messages with the label &quot;boring&quot;:</p>
 <pre>$ mu labels clear &quot;label:boring&quot;
</pre> <h2>REPORTING BUGS</h2>
<p>Please report bugs at <i>https://github.com/djcb/mu/issues</i>.</p> <h2>AUTHOR</h2>
<p>Dirk-Jan C. Binnema &lt;djcb@djcbsoftware.nl&gt;</p> <h2>COPYRIGHT</h2>
<p>This manpage is part of <b>mu</b> 1.14.2.</p>

<p>Copyright © 2008-2026 Dirk-Jan C. Binnema. License GPLv3+: GNU GPL version 3 or later <i>https://gnu.org/licenses/gpl.html</i>. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p><b>mu-query</b>(1), <b>mu-find</b>(1),</p>
