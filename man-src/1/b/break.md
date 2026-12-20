---
title: "break(1)"
name: "break"
section: "1"
letter: "b"
url: "/docs/linux/man/1-break/"
description: "break – exit from for, while, or until loop"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>break — exit from for, while, or until loop</p> <h2>SYNOPSIS</h2>
<pre><code>break [n]</code></pre><h2>DESCRIPTION</h2>
<p>If <i>n</i> is specified, the <i>break</i> utility shall exit from the <i>n</i>th enclosing <b>for</b>, <b>while</b>, or <b>until</b> loop. If <i>n</i> is not specified, <i>break</i> shall behave as if <i>n</i> was specified as 1. Execution shall continue with the command immediately following the exited loop. The value of <i>n</i> is a positive decimal integer. If <i>n</i> is greater than the number of enclosing loops, the outermost enclosing loop shall be exited. If there is no enclosing loop, the behavior is unspecified.</p>
<p>A loop shall enclose a <i>break</i> or <i>continue</i> command if the loop lexically encloses the command. A loop lexically encloses a <i>break</i> or <i>continue</i> command if the command is:</p>
<dl> 
<dt> *</dt> 
<dd>Executing in the same execution environment (see <i>Section 2.12</i>, <i>Shell Execution Environment</i>) as the compound-list of the loop's do-group (see <i>Section 2.10.2</i>, <i>Shell Grammar Rules</i>), and</dd> 
<dt> *</dt> 
<dd>Contained in a compound-list associated with the loop (either in the compound-list of the loop's do-group or, if the loop is a <b>while</b> or <b>until</b> loop, in the compound-list following the <b>while</b> or <b>until</b> reserved word), and</dd> 
<dt> *</dt> 
<dd>Not in the body of a function whose function definition command (see <i>Section 2.9.5</i>, <i>Function Definition Command</i>) is contained in a compound-list associated with the loop.</dd>
</dl>
<p>If <i>n</i> is greater than the number of lexically enclosing loops and there is a non-lexically enclosing loop in progress in the same execution environment as the <i>break</i> or <i>continue</i> command, it is unspecified whether that loop encloses the command.</p> <h2>OPTIONS</h2>
<p>None.</p> <h2>OPERANDS</h2>
<p>See the DESCRIPTION.</p> <h2>STDIN</h2>
<p>Not used.</p> <h2>INPUT FILES</h2>
<p>None.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>None.</p> <h2>ASYNCHRONOUS EVENTS</h2>
<p>Default.</p> <h2>STDOUT</h2>
<p>Not used.</p> <h2>STDERR</h2>
<p>The standard error shall be used only for diagnostic messages.</p> <h2>OUTPUT FILES</h2>
<p>None.</p> <h2>EXTENDED DESCRIPTION</h2>
<p>None.</p> <h2>EXIT STATUS</h2>
<dl> 
<dt> 0</dt> 
<dd>Successful completion.</dd> 
<dt>&gt;0</dt> 
<dd>The <i>n</i> value was not an unsigned decimal integer greater than or equal to 1.</dd>
</dl> <h2>CONSEQUENCES OF ERRORS</h2>
<p>Default.</p>
<p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>EXAMPLES</h2>
<pre>for i in *
do
    if test -d &quot;$i&quot;
    then break
    fi
done</pre>
<p>The results of running the following example are unspecified: there are two loops in progress when the <i>break</i> command is executed, and they are in the same execution environment, but neither loop is lexically enclosing the <i>break</i> command. (There are no loops lexically enclosing the <i>continue</i> commands, either.)</p>

<pre>foo() {
    for j in 1 2; do
        echo 'break 2' &gt;/tmp/do_break
        echo &quot;  sourcing /tmp/do_break ($j)...&quot;
        # the behavior of the break from running the following command
        # results in unspecified behavior:
        . /tmp/do_break</pre>
<pre>        do_continue() { continue 2; }
        echo &quot;  running do_continue ($j)...&quot;
        # the behavior of the continue in the following function call
        # results in unspecified behavior (if execution reaches this
        # point):
        do_continue</pre>
<pre>        trap 'continue 2' USR1
        echo &quot;  sending SIGUSR1 to self ($j)...&quot;
        # the behavior of the continue in the trap invoked from the
        # following signal results in unspecified behavior (if
        # execution reaches this point):
        kill -s USR1 $$
        sleep 1
    done
}
for i in 1 2; do
    echo &quot;running foo ($i)...&quot;
    foo
done</pre> <h2>RATIONALE</h2>
<p>In early proposals, consideration was given to expanding the syntax of <i>break</i> and <i>continue</i> to refer to a label associated with the appropriate loop as a preferable alternative to the <i>n</i> method. However, this volume of POSIX.1‐2017 does reserve the name space of command names ending with a &lt;colon&gt;. It is anticipated that a future implementation could take advantage of this and provide something like:</p>
 <pre>outofloop: for i in a b c d e
do
    for j in 0 1 2 3 4 5 6 7 8 9
    do
        if test -r &quot;${i}${j}&quot;
        then break outofloop
        fi
    done
done</pre> <p>and that this might be standardized after implementation experience is achieved.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i>Section 2.14</i>, <i>Special Built-In Utilities</i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
