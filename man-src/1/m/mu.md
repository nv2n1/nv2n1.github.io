---
title: "mu(1)"
name: "mu"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mu/"
description: "mu – a set of tools to deal with Maildirs and message files, in particular to index and search e-mail messages."
---

<p>mu – a set of tools to deal with Maildirs and message files, in particular to index and search e-mail messages.</p> <h2>SYNOPSIS</h2>
<p>mu [COMMON-OPTIONS] [[COMMAND] [COMMAND-OPTIONS]]</p><p>For information about the common options, see COMMON OPTIONS.</p><h2>DESCRIPTION</h2>
<p><b>mu</b> is the general command that shows help about the specific commands:</p>

<dl> 
<dt>—</dt> 
<dd><b>add</b>: add specific messages to the database.</dd> 
<dt>—</dt> 
<dd><b>cfind</b>: find contacts</dd> 
<dt>—</dt> 
<dd><b>extract</b>: extract attachments and other MIME-parts</dd> 
<dt>—</dt> 
<dd><b>find</b>: find messages in the database</dd> 
<dt>—</dt> 
<dd><b>help</b>: get help for some command</dd> 
<dt>—</dt> 
<dd><b>index</b>: (re)index the messages in a Maildir</dd> 
<dt>—</dt> 
<dd><b>info</b>: show information about the <b>mu</b> database</dd> 
<dt>—</dt> 
<dd><b>init</b>: initialize the <b>mu</b> database</dd> 
<dt>—</dt> 
<dd><b>mkdir</b>: create a new Maildir</dd> 
<dt>—</dt> 
<dd><b>remove</b>: remove specific messages from the database</dd> 
<dt>—</dt> 
<dd><b>server</b>: start a server process (for mu4e<b>-internal use)</b></dd> 
<dt>—</dt> 
<dd><b>view</b>: view a specific message  </dd>
</dl>
<p>Each of the commands have their own manpage <b>mu-&lt;command&gt;</b>.</p>

<p><b>mu</b> is a set of tools for dealing with Maildirs and the e-mail messages in them.</p>

<p><b>mu</b>'s main purpose is to enable searching of e-mail messages. It does so by periodically scanning a Maildir directory tree and analyzing the e-mail messages found (this is called `indexing'). The results of this analysis are stored in a database, which can then be queried.</p>

<p>In addition to indexing and searching, <b>mu</b> also offers functionality for viewing messages, extracting attachments and creating maildirs, and searching and exporting contact information.</p>

<p><b>mu</b> can be used from the command line or can be integrated with various e-mail clients.</p>

<p>This manpage gives a general overview of the available commands (<b>index</b>, <b>find</b>, etc.); each <b>mu</b> command has its own man-page as well.</p> <h2>COLORS</h2>
<p>Some <b>mu</b> commands support colorized output, and do so by default when writing to a TTY (roughly, to a screen). When not writing to a TTY, for instance when redirection the output to a file or using a pipe, the default is to <b>not</b> show output.</p>

<p>If you don no want colors, you can use <b>--nocolor</b>.</p>

<p>If you want colors even when it is not the default, use <b>--nocolor=false</b>.</p> <h2>ENCODING</h2>
<p><b>mu</b>'s output is in the current locale, with the exceptions of the output specifically meant for output to UTF8-encoded files. In practice, this means that the output of commands <b>index</b>, <b>view</b>, <b>extract</b> is always encoded according to the current locale.</p>

<p>The same is true for <b>find</b> and <b>cfind</b>, with some exceptions, where the output is always UTF-8, regardless of the locale:</p>

<dl> 
<dt>—</dt> 
<dd>For <b>cfind</b> the exception is <b>--format=bbdb</b>. This is hard-coded to UTF-8, and as such specified in the output-file, so emacs/bbdb can handle it correctly without guessing.</dd> 
<dt>—</dt> 
<dd>For <b>find</b> the output is encoded according the locale for <b>--format=plain</b> (the default), and UTF-8 for all other formats.</dd>
</dl> <h2>DATABASE AND FILE</h2>
<p>The <b>index</b>, <b>find</b>, and <b>cfind</b> commands work with the database, while the other ones work on individual mail files. Hence, running <b>view</b>, <b>mkdir</b> and <b>extract</b> does not require the <b>mu</b> database.</p> <h2>LOGGING</h2>
<p><b>mu</b> logs to the standard logging location, which is either the systemd journal, <b>syslog</b> or a log file (by default, <i>~/.cache/mu/mu.log</i>), depending on your *system's setup; the first that appears to be working is used.</p>

<p>When using a log file, it can safely be deleted when <b>mu</b> is not running. When running with <b>--debug</b> option, the log file can grow rather quickly. See the note on logging below.</p> <h2>COMMON OPTIONS</h2> <h3>-d, --debug</h3>
<p>Makes <b>mu</b> generate extra debug information, useful for debugging the program itself. Debug information goes to the standard logging location; see <b>mu</b>(1).</p> <h3>-q, --quiet</h3>
<p>Causes <b>mu</b> not to output informational messages and progress information to standard output, but only to the log file. Error messages will still be sent to standard error. Note that <b>mu index</b> is much faster with <b>--quiet</b>, so it is recommended you use this option when using <b>mu</b> from scripts etc.</p> <h3>--log-stderr</h3>
<p>Causes <b>mu</b> to not output log messages to standard error, in addition to sending them to the standard logging location.</p> <h3>--nocolor</h3>
<p>Do not use ANSI colors. The environment variable <b>NO_COLOR</b> can be used as an alternative to <b>--nocolor</b>.</p> <h3>-V, --version</h3>
<p>Prints <b>mu</b> version and copyright information.</p> <h3>-h, --help</h3>
<p>Lists the various command line options.</p> <h2>EXIT CODE</h2>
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
</dl> <h2>REPORTING BUGS</h2>
<p>Please report bugs at <i>https://github.com/djcb/mu/issues</i>.</p> <h2>AUTHOR</h2>
<p>Dirk-Jan C. Binnema &lt;djcb@djcbsoftware.nl&gt;</p> <h2>COPYRIGHT</h2>
<p>This manpage is part of <b>mu</b> 1.14.2.</p>

<p>Copyright © 2008-2026 Dirk-Jan C. Binnema. License GPLv3+: GNU GPL version 3 or later <i>https://gnu.org/licenses/gpl.html</i>. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p><b>mu-add</b>(1), <b>mu-cfind</b>(1), <b>mu-extract</b>(1), <b>mu-find</b>(1), <b>mu-help</b>(1), <b>mu-index</b>(1), <b>mu-info</b>(1), <b>mu-init</b>(1), <b>mu-mkdir</b>(1), <b>mu-remove</b>(1), <b>mu-server</b>(1), <b>mu-view</b>(1), <b>mu-query</b>(7), <b>mu-easy</b>(1)</p>
