---

title: "iv_popen_request_submit(3)"
name: "iv_popen_request_submit"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iv_popen_request_submit/"
description: "IV_POPEN_REQUEST_INIT, iv_popen_request_submit, iv_popen_request_close – popen(3) for ivykis applications"
---

<p>IV_POPEN_REQUEST_INIT, iv_popen_request_submit, iv_popen_request_close – <b><a href="/docs/linux/man/3-popen/">popen</a></b>(3) for ivykis applications</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;iv_popen.h&gt;
struct iv_popen_request {
        char            *file;
        char            **argv;
        char            *type;
};
void IV_POPEN_REQUEST_INIT(struct iv_popen_request *this);
int iv_popen_request_submit(struct iv_popen_request *this);
void iv_popen_request_close(struct iv_popen_request *this);</code></pre><h2>DESCRIPTION</h2>
<p><b>iv_popen</b> provides <b><a href="/docs/linux/man/3-ivykis/">ivykis</a></b>(3) applications with an asynchronous version of <b><a href="/docs/linux/man/3-popen/">popen</a></b>(3) that is integrated with the ivykis event loop.</p>
<p>After initialising a <b>struct iv_popen_request</b> object using <b>IV_POPEN_REQUEST_INIT</b> and assigning its <b>-&gt;file</b> and <b>-&gt;argv</b> and <b>-&gt;type</b> members, one can call <b>iv_popen_request_submit</b> on it to fork off a child process which will call <b>execvp(2)</b> on <b>-&gt;file</b> and <b>-&gt;argv,</b> while in the parent process returning a file descriptor that is connected to the child's standard input (if <b>-&gt;type</b> equals &quot;w&quot;) or standard output (if <b>-&gt;type</b> equals &quot;r&quot;).</p>
<p>When the application is done with the child process, it should call <b>iv_popen_request_close,</b> and close the file descriptor returned by <b>iv_popen_request_submit</b> (this is not done automatically).</p>
<p><b>iv_popen</b> will continue to monitor the child's process state while it is running, by registering an <b><a href="/docs/linux/man/3-iv_wait/">iv_wait</a></b>(3) interest for its process ID.</p>
<p>If the child process has not yet terminated when <b>iv_popen_request_close</b> is called, <b>iv_popen</b> will attempt to terminate the child process in the background by sending it a series of SIGTERM and SIGKILL signals.</p>
<p><b>iv_popen_request_close</b> must be called from the same thread that <b>iv_popen_request_submit</b> was called from on this object.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ivykis/">ivykis</a></b>(3), <b><a href="/docs/linux/man/3-iv_wait/">iv_wait</a></b>(3), <b>execvp</b>(2), <b><a href="/docs/linux/man/3-popen/">popen</a></b>(3)</p>
