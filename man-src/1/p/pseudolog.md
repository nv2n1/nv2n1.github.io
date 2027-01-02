---
title: "pseudolog(1)"
name: "pseudolog"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pseudolog/"
description: "pseudolog – pseudo log parser"
---

<p>pseudolog – pseudo log parser</p> <h2>SYNOPSIS</h2>
<p>pseudolog -l [-Pv] [ -E timeformat ] [ -x flags ] [SPECIFICATIONS]</p><p>pseudolog [-UPv] [ -E timeformat ] [ -F format ] [ -x flags ]</p><p>pseudolog -h</p><p>pseudolog -D [-Pv] [ -E timeformat ] [ -x flags ] [SPECIFICATIONS] [SPECIFICATIONS]</p><h2>DESCRIPTION</h2>
<p>The <i>pseudolog</i> utility displays, creates, or deletes log entries associated with the <i>pseudo</i> daemon. Creation of log entries is useful only to create timestamps or notes; for instance, you could create a log entry before beginning a process, so there would be a timestamp for the beginning of that process. There are a number of special options used to match or create the components of a log entry; these are called <i>specifications</i>, and are detailed in the <b>SPECIFICATIONS</b> section below.</p>
<p>The following other options are supported:</p>

<dl> 
<dt><b>-h</b></dt> 
<dd>Print a usage message and exit.</dd> 
<dt><b>-D</b></dt> 
<dd>Delete rows selected by the query. This is not reversible.</dd> 
<dt><b>-E</b><i> timeformat</i></dt> 
<dd>Specify a format string (for <i><a href="/docs/linux/man/3-strptime/">strptime</a>(3)</i> or <i><a href="/docs/linux/man/3-strftime/">strftime</a>(3)</i> to use) for displaying or interpreting time stamps. The same format is used both for parsing and displaying stamps.</dd> 
<dt><b>-F</b><i> format</i></dt> 
<dd>Specifies a format string for displaying log entries. This format cannot be used to create log entries, only for display. The format string is a <i><a href="/docs/linux/man/3-printf/">printf</a>(3)</i> type format string, with format specifiers matching the option characters used in specifications (see <b>SPECIFICATIONS</b>). There are some limitations on allowed formats, and misuse of this feature could cause interesting or surprising failures.</dd> 
<dt><b>-l</b></dt> 
<dd>Create a log entry. This option is mutually exclusive with the <b>-F</b> option, or with any relative specifications (see below).</dd> 
<dt><b>-P</b><i> path</i></dt> 
<dd>Specify that <i>path</i> should be used as the <b>PSEUDO_PREFIX</b> value, overriding any environment setting.</dd> 
<dt><b>-U</b></dt> 
<dd>Restrict query output to unique rows. Rows will have members defined by the <b>-F</b> (format) option. If all members are the same between two rows, only one is displayed. Applies only to queries.</dd> 
<dt><b>-v</b></dt> 
<dd>Increase verbosity (debug level). Not useful except when debugging pseudo. Deprecated; use <b>-x</b>.</dd> 
<dt><b>-x</b><i>flags</i></dt> 
<dd>Specify debugging flags of interest. Not useful except when debugging pseudo. <p>Other option characters are defined as specifications, and all of those require arguments to specify their values.</p>  </dd>
</dl> <h2>SPECIFICATIONS</h2>
<p>The various components of a log entry can be specified, either as command-line options, or as format specifiers. In either case, the same character is used for a given component of a log entry. When querying values, one of the following prefixes may be prepended to a value; otherwise, the value is used for a literal match (an SQL <b>=</b> operator).</p>

<dl> 
<dt><b>&gt;</b></dt> 
<dd>Greater than; true if the related field is greater than the provided value.</dd> 
<dt><b>&lt;</b></dt> 
<dd>Less than; true if the related field is less than the provided value.</dd> 
<dt><b>&amp;</b></dt> 
<dd>Bitwise and; true if the related field, bitwise-and the provided value, is non-zero. (This is useful primarily for permissions or modes.)</dd> 
<dt><b>=</b></dt> 
<dd>Equal to. (This is a no-op, as of this writing.)</dd> 
<dt><b>!</b></dt> 
<dd>Not equal to.</dd> 
<dt><b>%</b></dt> 
<dd>Similar to <b>~</b>. This is valid only on text fields, and is equivalent to the SQL <b>LIKE</b> operator, with <b>%</b> patterns on the ends; it performs an unanchored, case-insensitive match.</dd> 
<dt><b>~</b></dt> 
<dd>Similar to <b>%</b>. This is valid only on text fields, and is equivalent to the SQL <b>LIKE</b> operator, but performs an anchored match. The match is case-insensitive. The specifier <b>~%foo%</b> is equivalent to the specifier <b>%foo</b>.</dd> 
<dt><b>^</b></dt> 
<dd>Unlike. This is the inverse of ~; it specifies <b>NOT LIKE</b>.</dd> 
<dt><b> </b></dt> 
<dd>Escape the string. This is useful if you want to have one of the other modifiers at the beginning of the string.  </dd>
</dl>
<p>Only <b>=</b>and<b></b> modifiers may be used in conjunction with the <b>-l</b> option.</p>
<p>The following characters correspond to specific fields in a log entry. In general, numeric values are parsed in the standard C idiom (where a leading <b>0</b> indicates an octal value, and a leading <b>0x</b> indicates a hexadecimal value, and any other number is decimal). A few fields are parsed or displayed in other ways, as detailed in their entries.</p>

<dl> 
<dt><b>a</b></dt> 
<dd>Access mode. This is an access mode specified in the form used by <i><a href="/docs/linux/man/3-fopen/">fopen</a>(3)</i>, such as &quot;r+&quot; to indicate read/write access. Note that specifying <b>a</b> as an access mode will include non-append writes, as the &quot;a&quot; mode implies write and append both. This feature is slightly experimental and may not correctly identify the access type of every access. The string <b>x</b> may be specified to indicate execute access.</dd> 
<dt><b>c</b></dt> 
<dd>Client ID (the PID of a client).</dd> 
<dt><b>d</b></dt> 
<dd>Device number (from a stat buffer).</dd> 
<dt><b>f</b></dt> 
<dd>File descriptor. In some cases, messages have an associated file descriptor identified.</dd> 
<dt><b>g</b></dt> 
<dd>GID. The group ID associated with an entry.</dd> 
<dt><b>G</b></dt> 
<dd>Tag. This is a text field. In log entries created by <i>pseudo</i>, this field holds the value that the environment variable <b>PSEUDO_TAG</b> had in the client's environment.</dd> 
<dt><b>i</b></dt> 
<dd>Inode number (from a stat buffer).</dd> 
<dt><b>I</b></dt> 
<dd>ID. This is the database row number. Normally these are assigned as monotonically increasing values as rows are inserted, making them a more reliable sorting mechanism than timestamps. The default ordering is by ID. <b>m</b> Permissions. These can be entered as an octal value or as a symbolic mode string, similar to the output of <i><a href="/docs/linux/man/1-ls/">ls</a>(1)</i> <b>-l.</b> The file type component is ignored.</dd> 
<dt><b>M</b></dt> 
<dd>Mode. This can be entered as an octal value or as a symbolic mode string, similar to the output of <i><a href="/docs/linux/man/1-ls/">ls</a>(1)</i> <b>-l.</b> This is tested against the whole file mode, including both the type and permissions bits. In general, it is more useful to use the <b>m</b> or <b>t</b> specifiers.</dd> 
<dt><b>o</b></dt> 
<dd>Operation. This is the name of the file system operation (e.g., &quot;open&quot; or &quot;rename&quot;).</dd> 
<dt><b>O</b></dt> 
<dd>Order. This takes another specification character as the field on which to order results. A '&lt;' implies a descending order sort, a '&gt;' or no modifier specifies an ascending order sort. By default, records are sorted by ID.</dd> 
<dt><b>p</b></dt> 
<dd>File path. This is a text field.</dd> 
<dt><b>r</b></dt> 
<dd>Result. This is the <i>pseudo</i> result code, most often &quot;fail&quot; or &quot;succeed&quot;. Note that &quot;fail&quot; doesn't mean that an underlying operation failed; for instance, if a &quot;stat&quot; operation fails, it usually means that there was no entry in the <i>pseudo</i> database.</dd> 
<dt><b>R</b></dt> 
<dd>Program. This is the program name (as retrieved by glibc's <i>program_invocation_name</i> variable), which has the full path if and only if the program was invoked by full path name.</dd> 
<dt><b>s</b></dt> 
<dd>Timestamp. The format of this field is controlled by the <b>-E</b> format string, which is used with <i><a href="/docs/linux/man/3-strftime/">strftime</a>(3)</i> when displaying entries, or with <i><a href="/docs/linux/man/3-strptime/">strptime</a>(3)</i> when interpreting command line values. There is a small selection of common default time formats understood by the parser. Time fields not specified default to the current time. Note that specifying a time stamp when creating a log entry may yield confusing results.</dd> 
<dt><b>S</b></dt> 
<dd>Severity. Log messages can have a severity, with the default for file operations being &quot;info&quot;. <b>t</b> File type. This corresponds to the first letter of a mode string, or the values accepted by the <b>-type</b> option to <i><a href="/docs/linux/man/1-find/">find</a>(1)</i>. This is compared only against the file type bits of a mode.</dd> 
<dt><b>T</b></dt> 
<dd>Text. This is an optional field available for user use when creating log entries, or to hold the text of an error message when an error is logged. It is, of course, a text field.</dd> 
<dt><b>u</b></dt> 
<dd>UID. The user ID associated with an entry.</dd> 
<dt><b>y</b></dt> 
<dd>Type. This is usually &quot;op&quot; for operations, or &quot;ping&quot; for the ping messages clients send to confirm server availability. Other types should rarely occur, but include &quot;ack&quot; and &quot;nak&quot; for server responses (which are never logged), and &quot;halt&quot; for shutdown messages (currently not logged).  </dd>
</dl> <h2>EXAMPLES</h2>
<p>The following examples illustrate some of the likely usage patterns for <i>pseudolog</i>.</p>

<dl> 
<dt><b>pseudolog -m '&amp;020' -t d</b></dt> 
<dd>Report on all directories which are group-writeable.</dd> 
<dt><b>pseudolog -m 755 -t f</b></dt> 
<dd>Report on all plain files which have the mode rwxr-xr-x.</dd> 
<dt><b>pseudolog -s '&gt;03:19:00' -s '&lt;03:20:00'</b></dt> 
<dd>Report on all entries created after 03:19:00 and before 03:20:00 on the current date.</dd> 
<dt><b>pseudolog -p '~/usr/bin/%' -F '%-8o %p'</b></dt> 
<dd>Report on every entry with a path beginning with the string '/usr/bin', displaying the operation name (in a space-padded field of eight characters, left-adjusted) followed by the path.</dd> 
<dt><b>pseudolog -l -T 'stamp test'</b></dt> 
<dd>Create an entry with all fields zero or blank, except for the text field, which is set to the text &quot;stamp test&quot;, and the timestamp, which is set to the current time.</dd> 
<dt><b>pseudolog -D -r succeed -F '%p' -O p</b></dt> 
<dd>Display all paths for which operations succeeded, sorted by path value.  </dd>
</dl> <h2>ENVIRONMENT</h2>
<p>The only environment variable supported by <i>pseudolog</i> is:</p>
<dl> 
<dt><b>PSEUDO_PREFIX</b></dt> 
<dd>If set, the variable <b>PSEUDO_PREFIX</b> is used to determine the path to use to find the <i>logs.db</i> database file, in <b>PSEUDO_PREFIX</b>/var/pseudo.  </dd>
</dl> <h2>BUGS</h2>
<p>The user might think our intent is to replace all of SQL. It's not. If the options here aren't enough, rather than adding more options to this already fairly elaborate program, just do raw SQL queries on the <i>logs.db</i> file.</p>
<p>The formatting options are handled by converting them into <i><a href="/docs/linux/man/3-printf/">printf</a>(3)</i> format strings, without much checking. As a result, it is possible for a malformed format string to cause <i>printf()</i> to explode unexpectedly.</p>
 <h2>SEE ALSO</h2>
<p>pseudo(1), <a href="/docs/linux/man/1-sqlite3/">sqlite3</a>(1)</p>
