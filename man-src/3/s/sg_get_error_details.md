---
title: "sg_get_error_details(3)"
name: "sg_get_error_details"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sg_get_error_details/"
description: "sg_get_error, sg_get_error_arg, sg_get_error_errno, sg_str_error, sg_get_error_details, sg_strperror – get last error status"
---

<p>sg_get_error, sg_get_error_arg, sg_get_error_errno, sg_str_error, sg_get_error_details, sg_strperror – get last error status</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;statgrab.h&gt;
sg_error sg_get_error
(void);
const char *sg_get_error_arg
(void);
int sg_get_error_errno
(void);
sg_error sg_get_error_details
(sg_error_details *err_details);
const char *sg_str_error
(sg_error code);
char *sg_strperror
(char **buf, const sg_error_details * const err_details);</code></pre><h2>DESCRIPTION</h2>
<p>There are four functions to get information about the last occurred error: <b>sg_get_error</b>, <b>sg_get_error_arg</b>, <b>sg_get_error_errno</b> and <b>sg_get_error_details</b>. The remaining functions are intended to improve the machine-human-interface (e.g. the error log or a message box): <b>sg_str_error</b> delivers a human readable error name and <b>sg_strperror</b> prepares a full blown error message for printing.</p>
<p>The error argument (<b>sg_get_error_arg</b>) is stored thread local and is reused every time an error occures. If a later usage is intended, duplicating it is a suitable strategy. Same for the error_arg of sg_error_details delivered by <b>sg_get_error_details</b>.</p>
<p>When someone calls the function <b>sg_get_error_details</b> with a NULL pointer, the last error is overridden with a new one describing that <b>sg_get_error_details</b> is called with invalid arguments. Please be careful.</p>
<p>The function <b>sg_strperror</b> is allowed to be called with or without (err_details is NULL) collected error details. In the latter case, the last occurred error of this thread is used to prepare the error message. Be aware, the the buffer pointer must be non-NULL (points to an existing char * lvalue), but the char * lvalue it points to, must be NULL. When invoked correctly, there are only two possible error conditions let <b>sg_strperror</b> fail: ENOMEM (out of memory) and EINVAL (invalid error code).</p>
<p><b>Example</b></p>

<pre>if( NULL == sg_get_cpu_stats() ) {
    char *buf = NULL;
    if( NULL != sg_strperror( &amp;buf, NULL ) ) {
        fprintf( stderr, &quot;error getting CPU stats: %s\n&quot;, buf );
        free(buf);
        exit(255);
    }
    else {
        fprintf( stderr, &quot;error getting CPU stats and error information\n&quot; );
        exit(255);
    }
}
        </pre> <h2>RETURN VALUES</h2>
<p>The error details contains following information:</p>

<pre>typedef struct sg_error_details {
        sg_error error;
        int errno_value;
        const char *error_arg;
} sg_error_details;
    </pre>
<dl> 
<dt>error</dt> 
<dd>The statgrab library error code.</dd> 
<dt>errno_value</dt> 
<dd>The operating system error code.</dd> 
<dt>error_arg</dt> 
<dd>Additional information set when the error was reported.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-statgrab/">statgrab</a></b>(3)</p> <h2>WEBSITE</h2>
<p>⟨https://libstatgrab.org/⟩</p>
