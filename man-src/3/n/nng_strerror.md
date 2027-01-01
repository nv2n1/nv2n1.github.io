---
title: "nng_strerror(3)"
name: "nng_strerror"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_strerror/"
description: "nng_strerror – return an error description"
---

<p>nng_strerror – return an error description</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
const char * nng_strerror(int err);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_strerror() returns the human-readable description of the given error in err.</p>

<p><br/>
<b>Note</b></p><p>The returned error message is provided in US English, but in the <br/> future locale-specific strings may be presented instead.</p>
 
<p><br/>
<b>Note</b></p><p>The specific strings associated with specific error messages are <br/> subject to change. Therefore applications must not depend on the message, but may use them verbatim when supplying information to end-users, such as in diagnostic messages or log entries.</p>
 <h2>RETURN VALUES</h2>
<p>This function returns the human-readable error message, terminated by a NUL byte.</p> <h2>SEE ALSO</h2>
<p>libnng(3), nng(7)</p>
