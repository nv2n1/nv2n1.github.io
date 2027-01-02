---
title: "ms_loginit_l(3)"
name: "ms_loginit_l"
section: "3"
letter: "m"
url: "/docs/linux/man/3-ms_loginit_l/"
description: "ms_log – Central logging facility for libmseed"
---

<p>ms_log – Central logging facility for libmseed</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libmseed.h&gt;
int  ms_log (int level, const char *format, ...);
int  ms_log_l (MSLogParam *logp, int level, const char *format, ...);
void ms_loginit (void (*log_print)(char*), const char *logprefix,
                 void (*diag_print)(char*), const char *errprefix);
MSLogParam * ms_loginit_l (MSLogParam *logp,
               void (*log_print)(char*), const char *logprefix,
               void (*diag_print)(char*), const char *errprefix);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ms_log</b> functions are the central logging facility for all output from libmseed functions. They are also intended to be used by libmseed based programs if desired.</p>
<p>Three message levels are recognized: <br/> 0 : Normal log messages, printed using log_print with logprefix <br/> 1 : Diagnostic messages, printed using diag_print with logprefix <br/> 2+ : Error messages, printed using diag_print with errprefix</p>
<p>It is the task of the <b>ms_log</b> functions to format a message using <b>printf</b> conventions and pass the formatted string to the appropriate printing function (<i>log_print</i> or <i>diag_print</i>).</p>
<p><b>ms_log</b> will process messages using the global logging parameters.</p>
<p><b>ms_log_l</b> is a reentrant version of <b>ms_log</b>. It will use the logging parameters specified in the supplied MSLogParam struct. If <b>logp</b> is NULL global parameters will be used, this would be equivalent to a call to ms_log(). This is intended for use only when complicated logging schemes are desired, e.g. in a threaded application. Note that it is not possible to set thread specific logging parameters for the internal library functions because global parameters are used.</p>
<p>The <b>ms_loginit</b> functions are used to set the log and error printing functions and the log and error message prefixes used by the <b>ms_log</b> functions.</p>
<p><b>ms_loginit</b> will operate on the global logging parameters.</p>
<p><b>ms_loginit_l</b> is a reentrant version of <b>ms_loginit</b>. It will initialize or change the logging parameters specified in the MSLogParam struct. If <i>logp</i> is NULL a new MSLogParam struct will be allocated. A pointer to the created or re-initialized MSLogParam struct will be returned. The returned pointer is suitable for use with <b>ms_log_l</b>.</p>
<p>Use NULL for the print function pointers or the prefixes if they should not be changed from previously set or default values.</p>
<p>The default values for the logging parameters are: <br/> log_print = fprintf (printing to standard out) <br/> log_prefix = &quot;&quot; <br/> diag_print = fprintf (printing to standard error) <br/> err_prefix = &quot;Error: &quot;</p>
<p>By setting the printing functions it is possible to re-direct all of the output from these logging routines. This is useful when the libmseed based software is embedded in a system with its own logging facilities.</p>
<p>Most of the libmseed internal messages are logged at either the diagnostic or error level.</p>
 <h2>RETURN VALUES</h2>
<p><b>ms_log</b> and <b>ms_log_l</b> return the number of characters formatted on success, and a negative value on error.</p>
<p><b>ms_loginit_l</b> returns a pointer to the MSLogParam struct that it operated on. If the input MSLogParam struct is NULL a new struct will be allocated with <b>malloc()</b></p>
 <h2>EXAMPLE</h2>
<p>Unless a complicated logging scheme is needed most uses of this logging facility will be limited to the ms_loginit and ms_log functions.</p>
<p>An example of setting the printing functions:</p>

<pre>#include &lt;libmseed.h&gt;
void log_print (const char *message);
void diag_print (const char *message);
main () {
  ms_loginit (&amp;log_print, &quot;LOG: &quot;, &amp;diag_print, &quot;ERR: &quot;);
  /* Normal log message, &quot;LOG: &quot; will be prefixed */
  ms_log (0, &quot;Normal log message for %s0, argv[0]);
  /* Diagnostic message, &quot;LOG: &quot; will be prefixed */
  ms_log (1, &quot;Diagnostic message for %s0, argv[0]);
  /* Error message, &quot;ERR: &quot; will be prefixed */
  ms_log (2, &quot;Error message for %s0, argv[0]);
}
void log_print (const char *message) {
  /* Send message to external log message facility */
  send_log(message);
}
void diag_print (const char *message) {
  /* Send message to external error message facility */
  send_error(message);
}</pre>
 <h2>AUTHOR</h2>
<pre>Chad Trabant
IRIS Data Management Center</pre>
