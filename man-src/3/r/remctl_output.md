---
title: "remctl_output(3)"
name: "remctl_output"
section: "3"
letter: "r"
url: "/docs/linux/man/3-remctl_output/"
description: "remctl_output – Retrieve the results of a remctl command"
---

<p>remctl_output – Retrieve the results of a remctl command</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;remctl.h&gt;
struct remctl_output *remctl_output(struct remctl *r);</code></pre><h2>DESCRIPTION</h2>
<p><b>remctl_output()</b> retrieves the next output token from the remote remctl server. <i>r</i> is a remctl client object created with <b>remctl_new()</b>, which should have previously been used as the argument to <b>remctl_open()</b> and then either <b>remctl_command()</b> or <b>remctl_commandv()</b>.</p>
<p>The returned remctl_output struct has the following members:</p>

<pre>    struct remctl_output {
        enum remctl_output_type type;
        char *data;
        size_t length;
        int stream;                 /* 1 == stdout, 2 == stderr */
        int status;                 /* Exit status of remote command. */
        int error;                  /* Remote error code. */
    };
</pre>
<p>where the type field will have one of the following values:</p>

<pre>    REMCTL_OUT_OUTPUT
    REMCTL_OUT_STATUS
    REMCTL_OUT_ERROR
    REMCTL_OUT_DONE
</pre>
<p>A command rejected by the remctl server will return a single output token of type REMCTL_OUT_ERROR. A successful command will return zero or more REMCTL_OUT_OUTPUT tokens representing the output of the command followed by a REMCTL_OUT_STATUS token giving the exit status of the command. Therefore, for each command issued, the caller should call <b>remctl_command()</b> or <b>remctl_commandv()</b> and then call <b>remctl_output()</b> repeatedly to retrieve each output token until <b>remctl_output()</b> returns a token of type REMCTL_OUT_ERROR or REMCTL_OUT_STATUS.</p>
<p>A REMCTL_OUT_OUTPUT token will have data in the data field, whose length is given by the length field. The output stream will be given by the stream field, with a value of 1 indicating standard output and a value of 2 indicating standard error. All other stream values are reserved for future use.</p>
<p>A REMCTL_OUT_STATUS token will hold the exit status of the remote command in the status field. Following the standard Unix convention, a 0 status should normally be considered success and any non-zero status should normally be considered failure, although a given command may have its own exit status conventions.</p>
<p>A REMCTL_OUT_ERROR token will have the error message from the server in the data field (with length stored in length) and the protocol error code in the error field. The latter is the most reliable indicator of the error; the message stored in the error field is free-form text, may or may not be localized, and should not be used for programmatic comparisons. For the possible error code values and their meanings, see the remctl protocol specification.</p>
<p>If <b>remctl_output()</b> is called when there is no pending output from the remote server (after a REMCTL_OUT_ERROR or REMCTL_OUT_STATUS token has already been returned, for example), a token of type REMCTL_OUT_DONE will be returned. REMCTL_OUT_DONE tokens do not use any of the other fields of the remctl_output struct.</p>
<p>The returned remctl_output struct must not be freed by the caller. It will be invalidated on any subsequent call to any other remctl API function other than <b>remctl_error()</b> on the same remctl client object; the caller should therefore copy out of the remctl_output struct any data it wishes to preserve before making any subsequent remctl API calls.</p> <h2>RETURN VALUE</h2>
<p><b>remctl_output()</b> returns a pointer to a remctl_output struct on success and NULL on failure. On failure, the caller should call <b>remctl_error()</b> to retrieve the error message.</p> <h2>AUTHOR</h2>
<p>Russ Allbery &lt;eagle@eyrie.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2007, 2009 The Board of Trustees of the Leland Stanford Junior University</p>
<p>Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved. This file is offered as-is, without any warranty.</p>
<p>SPDX-License-Identifier: FSFAP</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-remctl_new/">remctl_new</a></b>(3), <b><a href="/docs/linux/man/3-remctl_open/">remctl_open</a></b>(3), <b><a href="/docs/linux/man/3-remctl_command/">remctl_command</a></b>(3), <b>remctl_commandv</b>(3), <b><a href="/docs/linux/man/3-remctl_error/">remctl_error</a></b>(3)</p>
<p>The current version of the remctl library and complete details of the remctl protocol are available from its web page at &lt;https://www.eyrie.org/~eagle/software/remctl/&gt;.</p>
