---
title: "ne_status(3)"
name: "ne_status"
section: "3"
letter: "n"
url: "/docs/linux/man/3-ne_status/"
description: "ne_status – HTTP status structure"
---

<p>ne_status – HTTP status structure</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ne_utils.h&gt;
typedef struct {
    int major_version;
    int minor_version;
    int code;
    int klass;
    char *reason_phrase;
} ne_status;</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ne_status</b> type represents an HTTP response status; used in response messages giving a result of request. The <i>major_version</i> and <i>minor_version</i> fields give the protocol version supported by the server issuing the response. The <i>code</i> field gives the status code of the result (lying between 100 and 599 inclusive), and the <i>klass</i> field gives the class, which is equal to the most significant digit of the status. The <i>reason_phrase</i> field gives a human-readable string describing the status, which is purely informational (and optional) - any interpretation of the response status must be done using the <i>klass</i> and/or <i>code</i> fields.</p>
<p>There are five classes of response status code defined for HTTP/1.1 (see <b>RFC 9110 §15</b>[1]):</p>
<p>1xx</p>
<p>Informational response.</p>
<p>2xx</p>
<p>Success: the operation was successful</p>
<p>3xx</p>
<p>Redirection</p>
<p>4xx</p>
<p>Client error: the request made was incorrect in some manner.</p>
<p>5xx</p>
<p>Server error</p> <h2>NOTES</h2>
<p>The <i>klass</i> field is named “klass” not “class” so that the header can be used from a C++ program, in which “class” is a reserved word.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ne_get_status/">ne_get_status</a></b>(3).</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2026 Joe Orton</p> <h2>REFERENCES</h2>
<dl> 
<dt> 1.</dt> 
<dd>RFC 9110 §15</dd>
</dl>
<p>https://www.rfc-editor.org/rfc/rfc9110#name-status-codes</p>
