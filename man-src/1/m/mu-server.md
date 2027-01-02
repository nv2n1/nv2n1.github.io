---
title: "mu-server(1)"
name: "mu-server"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mu-server/"
description: "mu-server – the mu backend for the mu4e e-mail client"
---

<p>mu-server – the <b>mu</b> backend for the mu4e e-mail client</p> <h2>SYNOPSIS</h2>
<pre><code>mu [COMMON-OPTIONS] server</code></pre><h2>DESCRIPTION</h2>
<p><b>mu server</b> starts a simple shell in which one can query and manipulate the <b>mu</b> database. The output uses s-expressions. <b>mu server</b> is not meant for use by humans, except for debugging purposes. Instead, it is designed specifically for the <b>mu4e</b> e-mail client.</p>
 <pre>(&lt;command-name&gt; :param1 value1 :param2 value2)
</pre> 
<p>For example, to view a certain message, the command would be:</p>
 <pre>(view :docid 12345)
</pre> 
<p>Parameters can be sent in any order; they must be of the correct type though. See <b>lib/utils/mu-sexp-parser.hh</b> and <b>lib/utils/mu-sexp-parser.cc</b> in source-tree for the details.</p> <h2>OUTPUT FORMAT</h2>
<p><b>mu server</b> accepts a number of commands, and delivers its results in the form:</p>
 <pre>\\376&lt;length&gt;\\377&lt;s-expr&gt;
</pre> 
<p>\376 (one byte 0xfe), followed by the length of the s-expression expressed as an hexadecimal number, followed by another \377 (one byte 0xff), followed by the actual s-expression.</p>

<p>By prefixing the expression with its length, it can be processed more efficiently. The \376 and \377 were chosen since they never occur in valid UTF-8 (in which the s-expressions are encoded).</p> <h2>SERVER OPTIONS</h2> <h3>--commands</h3>
<p>List available commands (and try with <b>--verbose</b>).</p> <h3>--eval <i>expression</i></h3>
<p>Evaluate a mu4e server s-expression.</p> <h3>--allow-temp-file</h3>
<p>If set, allow for the output of some commands to use temp-files rather than directly through the emacs process input/output. This is noticeably faster for commands with a lot of output, esp. when the temp-file uses a in-memory file-system.</p> <h3>--listen</h3>
<p>If set, the server starts an SCM REPL as well, which listens on a Unix domain socket. This corresponds to the <b>--listen</b> options for <b>mu scm*</b>.</p>

<p>The store object (including the Xapian database) is shared between the server and the REPL.</p> <h2>PERFORMANCE</h2>
<p>As an indication for the relative performance, we can simulate something mu4e<b></b> <b>does. We take the overall time of 50 such requests:</b></p>
 <pre>time build/mu/mu server --allow-temp-file --eval '(find :query &quot;\&quot;\&quot;&quot; :include-related t :threads t :maxnum 50000)' &gt;/dev/null
<b></b></pre> <p>(and <b>--allow-temp-file</b> for 1.11)</p>

<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="text-align: right;">release</td> <td>time (sec)</td> </tr> <tr> <td style="text-align: right;">1.8</td> <td>8.6s</td> </tr> <tr> <td style="text-align: right;">1.10</td> <td>5.7s</td> </tr> <tr> <td style="text-align: right;">1.11 (master)</td> <td>2.8s</td> </tr>
</table> <h3>--muhome</h3>
<p>Use a non-default directory to store and read the database, write the logs, etc. By default, <b>mu</b> uses the XDG Base Directory Specification (e.g. on GNU/Linux this defaults to <i>~/.cache/mu</i> and <i>~/.config/mu</i>). Earlier versions of <b>mu</b> defaulted to <i>~/.mu</i>, which now requires <b>--muhome=~/.mu</b>.</p>

<p>The environment variable <b>MUHOME</b> can be used as an alternative to <b>--muhome</b>. The latter has precedence.</p> <h2>COMMON OPTIONS</h2> <h3>-d, --debug</h3>
<p>Makes <b>mu</b> generate extra debug information, useful for debugging the program itself. Debug information goes to the standard logging location; see <b>mu</b>(1).</p> <h3>-q, --quiet</h3>
<p>Causes <b>mu</b> not to output informational messages and progress information to standard output, but only to the log file. Error messages will still be sent to standard error. Note that <b>mu index</b> is much faster with <b>--quiet</b>, so it is recommended you use this option when using <b>mu</b> from scripts etc.</p> <h3>--log-stderr</h3>
<p>Causes <b>mu</b> to not output log messages to standard error, in addition to sending them to the standard logging location.</p> <h3>--nocolor</h3>
<p>Do not use ANSI colors. The environment variable <b>NO_COLOR</b> can be used as an alternative to <b>--nocolor</b>.</p> <h3>-V, --version</h3>
<p>Prints <b>mu</b> version and copyright information.</p> <h3>-h, --help</h3>
<p>Lists the various command line options.</p> <h2>REPORTING BUGS</h2>
<p>Please report bugs at <i>https://github.com/djcb/mu/issues</i>.</p> <h2>AUTHOR</h2>
<p>Dirk-Jan C. Binnema &lt;djcb@djcbsoftware.nl&gt;</p> <h2>COPYRIGHT</h2>
<p>This manpage is part of <b>mu</b> 1.14.2.</p>

<p>Copyright © 2008-2026 Dirk-Jan C. Binnema. License GPLv3+: GNU GPL version 3 or later <i>https://gnu.org/licenses/gpl.html</i>. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p><b>mu</b>(1), <b>mu-scm</b>(1)</p>
