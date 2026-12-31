---
title: "upscli_list_start(3)"
name: "upscli_list_start"
section: "3"
letter: "u"
url: "/docs/linux/man/3-upscli_list_start/"
description: "upscli_list_start – Begin multi-item retrieval from a UPS"
---

<p>upscli_list_start – Begin multi-item retrieval from a UPS</p> <h2>SYNOPSIS</h2>
<pre><code>        #include &lt;upsclient.h&gt;
        int upscli_list_start(UPSCONN_t *ups, size_t numq, const char **query)</code></pre><h2>DESCRIPTION</h2>
<p>The <b>upscli_list_start()</b> function takes the pointer <i>ups</i> to a UPSCONN_t state structure, and the pointer <i>query</i> to an array of <i>numq</i> query elements. It builds a properly-formatted request from those elements and transmits it to <b><a href="/docs/linux/man/8-upsd/">upsd</a></b>(8).</p>
<p>Upon success, the caller must call <b><a href="/docs/linux/man/3-upscli_list_next/">upscli_list_next</a></b>(3) to retrieve the elements of the list. Failure to retrieve the list will most likely result in the client getting out of sync with the server due to buffered data.</p> <h2>USES</h2>
<p>This function implements the &quot;LIST&quot; command in the protocol. As a result, you can use it to request many different things from the server. Some examples are:</p>

<p>•LIST UPS</p>

<p>•LIST VAR &lt;ups&gt;</p>

<p>•LIST RW &lt;ups&gt;</p>

<p>•LIST CMD &lt;ups&gt;</p>

<p>•LIST ENUM &lt;ups&gt; &lt;var&gt;</p>

<p>•LIST RANGE &lt;ups&gt; &lt;var&gt;</p> <h2>QUERY FORMATTING</h2>
<p>To see the list of variables on a UPS called <i>su700</i>, the protocol command would be LIST VAR su700. To start that list with this function, you would populate query and numq as follows:</p>
 <pre>        size_t numq;
        const char *query[2];
        query[0] = &quot;VAR&quot;;
        query[1] = &quot;su700&quot;;
        numq = 2;</pre> <p>All escaping of special characters and quoting of elements with spaces are handled for you inside this function.</p> <h2>ERROR CHECKING</h2>
<p>This function checks the response from <b><a href="/docs/linux/man/8-upsd/">upsd</a></b>(8) against your query. If it is not starting a list, or is starting the wrong type of list, it will return an error code.</p>
<p>When this happens, <b><a href="/docs/linux/man/3-upscli_upserror/">upscli_upserror</a></b>(3) will return UPSCLI_ERR_PROTOCOL.</p> <h2>RETURN VALUE</h2>
<p>The <b>upscli_list_start()</b> function returns <i>0</i> on success, or <i>-1</i> if an error occurs.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-upscli_fd/">upscli_fd</a></b>(3), <b><a href="/docs/linux/man/3-upscli_get/">upscli_get</a></b>(3), <b><a href="/docs/linux/man/3-upscli_readline/">upscli_readline</a></b>(3), <b><a href="/docs/linux/man/3-upscli_sendline/">upscli_sendline</a></b>(3), <b><a href="/docs/linux/man/3-upscli_ssl/">upscli_ssl</a></b>(3), <b><a href="/docs/linux/man/3-upscli_strerror/">upscli_strerror</a></b>(3), <b><a href="/docs/linux/man/3-upscli_upserror/">upscli_upserror</a></b>(3)</p>
