---
title: "explain_output(3)"
name: "explain_output"
section: "3"
letter: "e"
url: "/docs/linux/man/3-explain_output/"
description: "explain_output – output error messages"
---

<p>explain_output – output error messages</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libexplain/output.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>These functions may be used to write error messages.</p> <h3>explain_output_message</h3>
<p>void explain_output_message(const char *text);</p>
<p>The explain_output_message function is used to print text. It is printed via the registered output class, see <i>explain_output_register</i>(3) for how.</p>
<dl> 
<dt><i>text</i></dt> 
<dd>The text of the message to be printed. It has not been wrapped (yet).</dd>
</dl> <h3>explain_output_error</h3>
<p>void explain_output_error(const char *fmt, ...);</p>
<p>The explain_output_error function is used to print a formatted error message. The printing is done via the <i>explain_output_message</i>(3) function.</p>
<dl> 
<dt><i>fmt</i></dt> 
<dd>The format text of the message to be printed. See <i><a href="/docs/linux/man/3-printf/">printf</a></i>(3) for more information.</dd>
</dl> <h3>explain_output_error_and_die</h3>
<p>void explain_output_error_and_die(const char *fmt, ...);</p>
<p>The explain_output_error_and_die function is used to print text, and then terminate immediately. The printing is done via the <i>explain_output_message</i>(3) function, process termination is via the <i>explain_output_exit_failure</i>(3) function.</p>
<dl> 
<dt><i>fmt</i></dt> 
<dd>The format text of the message to be printed. See <a href="/docs/linux/man/3-printf/">printf</a>(3) for more information.</dd>
</dl> <h3>explain_output_warning</h3>
<p>void explain_output_warning(const char *fmt, ...);</p>
<p>The explain_output_warning function is used to print a formatted error message, including the word “warning”. The printing is done via the <i>explain_output_message</i>(3) function.</p>
<dl> 
<dt><i>fmt</i></dt> 
<dd>The format text of the message to be printed. See <i><a href="/docs/linux/man/3-printf/">printf</a></i>(3) for more information.</dd>
</dl> <h3>explain_output_exit</h3>
<p>void explain_output_exit(int status);</p>
<p>The explain_output_exit function is used to terminate execution. It is executed via the registered output class, <i>explain_output_register</i>(3) for how.</p>
<dl> 
<dt><i>status</i></dt> 
<dd>The exist status requested.</dd>
</dl> <h3>explain_output_exit_failure</h3>
<p>void explain_output_exit_failure(void);</p>
<p>The explain_output_exit_failure function is used to terminate execution, with exit status EXIT_FAILURE. It is executed via the registered output class, see <i>explain_output_register</i>(3) for how.</p> <h3>explain_option_hanging_indent_set</h3>
<p>void explain_option_hanging_indent_set(int columns);</p>
<p>The explain_option_hanging_indent_set function is used to cause the output wrapping to use hanging indents. By default no hanging indent is used, but this can sometimes obfuscate the end of one error message and the beginning of another. A hanging indent results in continuation lines starting with white space, similar to RFC822 headers.</p>
<p>This can be set using the “hanging‐indent=<i>n</i>” string in the EXPLAIN_OPTIONS environment variable. See <i>explain</i>(3) for more information.</p>
<p>Using this function will override any environment variable setting.</p>
<dl> 
<dt><i>columns</i></dt> 
<dd>The number of columns of hanging indent to be used. A value of 0 means no hanging indent (all lines flush with left margin). A common value to use is 4: it doesn't consume too much of each line, and it is a clear indent.</dd>
</dl> <h2>OUTPUT REDIRECTION</h2>
<p>It is possible to change how and where libexplain sends its output, and even how it calls the <i><a href="/docs/linux/man/2-exit/">exit</a></i>(2) function. This functionality is used by the explain_*_or_die and explain_*_on_error functions.</p>
<p>By default, libexplain will wrap and print error messages on stderr, and call the <i><a href="/docs/linux/man/2-exit/">exit</a></i>(2) system call to terminate execution.</p>
<p>Clients of the libexplain library may choose to use some message handling facilities provided by libexplain, or they may choose to implement their own.</p>
<dl> 
<dt><b>syslog</b></dt> 

</dl>
<p>To cause all output to be sent to syslog, use</p>
<p>explain_output_register(explain_output_syslog_new());</p>
<p>This is useful for servers and daemons.</p> <dl> 
<dt><b>stderr and syslog</b></dt> 

</dl>
<p>The “tee” output class can be used to duplicate output. To cause all output to be sent to both stderr and syslog, use</p> <pre>explain_output_register
(
    explain_output_tee_new
    (
        explain_output_stderr_new(),
        explain_output_syslog_new()
    )
);
</pre> <p>If you need more than two, use several instances of “tee”, cascaded.</p> <dl> 
<dt><b>stderr and a file</b></dt> 

</dl>
<p>To cause all output to be sent to both stderr and a regular file, use</p> <pre>explain_output_register
(
    explain_output_tee_new
    (
        explain_output_stderr_new(),
        explain_output_file_new(filename, 0)
    )
);
</pre> <p>See the &lt;libexplain/output.h&gt; file for extensive documentation.</p> <h3>explain_output_new</h3>
<p>explain_output_t *explain_output_new(const explain_output_vtable_t *vtable);</p>
<p>The explain_output_new function may be used to create a new dynamically allocated instance of explain_output_t.</p>
<dl> 
<dt><i>vtable</i></dt> 
<dd>The struct containing the pointers to the methods of the derived class.</dd> 
<dt><i>returns</i></dt> 
<dd>NULL on error (i.e. malloc failed), or a pointer to a new dynamically allocated instance of the class.</dd>
</dl> <h3>explain_output_stderr_new</h3>
<p>explain_output_t *explain_output_stderr_new(void);</p>
<p>The explain_output_stderr_new function may be used to create a new dynamically allocated instance of an explain_output_t class that writes to stderr, and exits via <i><a href="/docs/linux/man/2-exit/">exit</a></i>(2);</p>
<p>This is the default output handler.</p>
<dl> 
<dt><i>returns</i></dt> 
<dd>NULL on error (i.e. malloc failed), or a pointer to a new dynamically allocated instance of the stderr class.</dd>
</dl> <h3>explain_output_syslog_new</h3>
<p>explain_output_t *explain_output_syslog_new(void);</p>
<p>The explain_output_syslog_new function may be used to create a new dynamically allocated instance of an explain_output_t class that writes to syslog, and exits via <i><a href="/docs/linux/man/2-exit/">exit</a></i>(2);</p>
<p>The following values are used:</p>
 <pre>option = 0
facility = LOG_USER
level = LOG_ERR
</pre> <p>See <i><a href="/docs/linux/man/3-syslog/">syslog</a></i>(3) for more information.</p>
<dl> 
<dt><i>returns</i></dt> 
<dd>NULL on error (i.e. <i><a href="/docs/linux/man/3-malloc/">malloc</a></i>(3) failed), or a pointer to a new dynamically allocated instance of the syslog class.</dd>
</dl> <h3>explain_output_syslog_new1</h3>
<p>explain_output_t *explain_output_syslog_new1(int level);</p>
<p>The explain_output_syslog_new1 function may be used to create a new dynamically allocated instance of an explain_output_t class that writes to syslog, and exits via <i><a href="/docs/linux/man/2-exit/">exit</a></i>(2);</p>
<p>The following values are used:</p>
 <pre>option = 0
facility = LOG_USER
</pre> <p>See <i><a href="/docs/linux/man/3-syslog/">syslog</a></i>(3) for more information.</p>
<dl> 
<dt><i>level</i></dt> 
<dd>The syslog level to be used, see <a href="/docs/linux/man/3-syslog/">syslog</a>(3) for a definition.</dd> 
<dt><i>returns</i></dt> 
<dd>NULL on error (i.e. <i><a href="/docs/linux/man/3-malloc/">malloc</a></i>(3) failed), or a pointer to a new dynamically allocated instance of the syslog class.</dd>
</dl> <h3>explain_output_syslog_new3</h3>
<p>explain_output_t *explain_output_syslog_new3(int option, int facility, int level);</p>
<p>The explain_output_syslog_new3 function may be used to create a new dynamically allocated instance of an explain_output_t class that writes to syslog, and exits via <i><a href="/docs/linux/man/2-exit/">exit</a></i>(2);</p>
<p>If you want different facilities or levels, create multiple instances.</p>
<dl> 
<dt><i>option</i></dt> 
<dd>The syslog option to be used, see <a href="/docs/linux/man/3-syslog/">syslog</a>(3) for a definition.</dd> 
<dt><i>facility</i></dt> 
<dd>The syslog facility to be used, see <a href="/docs/linux/man/3-syslog/">syslog</a>(3) for a definition.</dd> 
<dt><i>level</i></dt> 
<dd>The syslog level to be used, see <a href="/docs/linux/man/3-syslog/">syslog</a>(3) for a definition.</dd> 
<dt><i>returns</i></dt> 
<dd>NULL on error (i.e. <i><a href="/docs/linux/man/3-malloc/">malloc</a></i>(3) failed), or a pointer to a new dynamically allocated instance of the syslog class.</dd>
</dl> <h3>explain_output_file_new</h3>
<p>explain_output_t *explain_output_file_new(const char *filename, int append);</p>
<p>The explain_output_file_new function may be used to create a new dynamically allocated instance of an explain_output_t class that writes to a file, and exits via <i><a href="/docs/linux/man/2-exit/">exit</a></i>(2).</p>
<dl> 
<dt><i>filename</i></dt> 
<dd>The file to be opened and written to.</dd> 
<dt><i>append</i></dt> 
<dd>true (non‐zero) if messages are to be appended to the file, false (zero) if the file is to be replaced with new contents.</dd> 
<dt><i>returns</i></dt> 
<dd>NULL on error (i.e. <i><a href="/docs/linux/man/3-malloc/">malloc</a></i>(3) or <i><a href="/docs/linux/man/2-open/">open</a></i>(2) failed), or a pointer to a new dynamically allocated instance of the syslog class.</dd>
</dl> <h3>explain_output_tee_new</h3>
<p>explain_output_t *explain_output_tee_new(explain_output_t *first, explain_output_t *second);</p>
<p>The explain_output_tee_new function may be used to create a new dynamically allocated instance of an explain_output_t class that writes to <b>two</b> other output classes.</p>
<dl> 
<dt><i>first</i></dt> 
<dd>The first output class to write to.</dd> 
<dt><i>second</i></dt> 
<dd>The second output class to write to.</dd> 
<dt><i>returns</i></dt> 
<dd>NULL on error (i.e. <i><a href="/docs/linux/man/3-malloc/">malloc</a></i>(3) failed), or a pointer to a new dynamically allocated instance of the syslog class.</dd>
</dl>
<p>The output subsystem will “own” the <i>first</i> and <i>second</i> objects after this call. You may not make any reference to these pointers ever again. The output subsystem will destroy these objects and free the memory when it feels like it.</p> <h3>explain_output_register</h3>
<p>void explain_output_register(explain_output_t *op);</p>
<p>The explain_output_register function is used to change libexplain's default output handling facilities with something else. The NULL pointer restores libexplain's default processing.</p>
<p>If no output class is registered, the default is to wrap and print to stderr, and to exit via the <i><a href="/docs/linux/man/2-exit/">exit</a></i>(2) system call.</p>
<dl> 
<dt><i>op</i></dt> 
<dd>Pointer to the explain_output_t instance to be operated on.</dd>
</dl>
<p>The output subsystem will “own” the pointer after this call. You may not make any reference to this pointer ever again. The output subsystem will destroy the object and free the memory when it feels like it.</p> <h2>COPYRIGHT</h2>
<p>libexplain version 1.4 <br/> Copyright (C) 2010 Peter Miller</p> <h2>AUTHOR</h2>
<p>Written by Peter Miller &lt;pmiller@opensource.org.au&gt;</p>
