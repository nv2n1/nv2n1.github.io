---
title: "mu-scm(1)"
name: "mu-scm"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mu-scm/"
description: "mu-scm – bindings and shell for the GNU Guile programming language."
---

<p>mu-scm – bindings and shell for the GNU Guile programming language.</p> <h2>SYNOPSIS</h2>
<p>mu scm [COMMON-OPTIONS]</p><p>starts the GNU Guile shell.</p><p>mu scm [COMMON-OPTIONS] [[COMMAND] -- [COMMAND-OPTIONS]]</p><p>runs a GNU Guile script.</p><h2>DESCRIPTION</h2>
<p><b>mu scm</b> is the command to use the bindings to the GNU Guile programming language. It can either open a shell (&quot;REPL&quot;) or run scripts.</p>

<p>Using <b>mu scm</b>, you can script <b>mu</b>.</p> <h2>SCM OPTIONS</h2> <h3>--listen</h3>
<p>With the --listen<b> parameter, </b><b>mu scm</b><b> starts listening on a UNIX domain socket.</b> <b>This can be used for communicating with the REPL using some external tool, such</b> <b>as Emacs with the &quot;Geiser&quot; package. For details, refer to the </b><b>mu-scm</b><b> Info</b> <b>manual.</b></p>

<p>It blocks after printing the name of the socket (which is a randomized name), prefixed by <b>UNIX_CONNECT:</b> and ending with a newline. For instance:</p> <pre>UNIX-CONNECT:/run/user/1000/mu-scm-socket-4eb5db40
</pre> <h3>--eval</h3>
<p>With the --eval<b> option you can evaluate an expression in mu/scm environment. For</b> <b>example:</b></p> <pre>$ mu scm --eval '(format #t &quot;found ~d match(es)\n&quot; (length (mfind &quot;hello&quot;)))'
found 7173 match(es)
</pre> <h3>--muhome</h3>
<p>Use a non-default directory to store and read the database, write the logs, etc. By default, <b>mu</b> uses the XDG Base Directory Specification (e.g. on GNU/Linux this defaults to <i>~/.cache/mu</i> and <i>~/.config/mu</i>). Earlier versions of <b>mu</b> defaulted to <i>~/.mu</i>, which now requires <b>--muhome=~/.mu</b>.</p>

<p>The environment variable <b>MUHOME</b> can be used as an alternative to <b>--muhome</b>. The latter has precedence.</p> <h2>COMMON OPTIONS</h2> <h3>-d, --debug</h3>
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
</dl> <h2>ENVIRONMENT</h2>
<p>By default, <b>mu scm</b> expects its internal files to be found in &lt;prefix&gt;/hare/mu/scm<b>. However, for development/testing you can set the</b> <b>environment variable </b><b>MU_SCM_DIR</b><b> to some alternative directory.</b></p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>mu scm</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>mu</b> programs are properly installed at your site, the command <b>info mu-scm</b> should give you access to the complete manual.</p>

<p><i>http://www.schemers.org</i> provides a general introduction to the Scheme language.</p>

<p><b><a href="/docs/linux/man/1-emacs/">emacs</a></b>(1)</p> <h2>REPORTING BUGS</h2>
<p>Please report bugs at <i>https://github.com/djcb/mu/issues</i>.</p> <h2>AUTHOR</h2>
<p>Dirk-Jan C. Binnema &lt;djcb@djcbsoftware.nl&gt;</p> <h2>COPYRIGHT</h2>
<p>This manpage is part of <b>mu</b> 1.14.2.</p>

<p>Copyright © 2008-2026 Dirk-Jan C. Binnema. License GPLv3+: GNU GPL version 3 or later <i>https://gnu.org/licenses/gpl.html</i>. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
