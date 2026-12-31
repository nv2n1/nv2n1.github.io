---
title: "upscli_list_next(3)"
name: "upscli_list_next"
section: "3"
letter: "u"
url: "/docs/linux/man/3-upscli_list_next/"
description: "upscli_list_next – Retrieve list items from a UPS"
---

<p>upscli_list_next – Retrieve list items from a UPS</p> <h2>SYNOPSIS</h2>
<pre><code>        #include &lt;upsclient.h&gt;
        int upscli_list_next(
                UPSCONN_t *ups,
                size_t numq,
                const char **query,
                size_t *numa,
                char ***answer)</code></pre><h2>DESCRIPTION</h2>
<p>The <b>upscli_list_next()</b> function takes the pointer <i>ups</i> to a UPSCONN_t state structure, and the pointer <i>query</i> to an array of <i>numq</i> query elements. It performs a read from the network and expects to find either another list item or the end of a list.</p>
<p>You must call <b><a href="/docs/linux/man/3-upscli_list_start/">upscli_list_start</a></b>(3) before calling this function.</p>
<p>This function will return <i>1</i> and set values in <i>numa</i> and <i>answer</i> if a list item is received. If the list is done, it will return <i>0</i>, and the values in <i>numa</i> and <i>answer</i> are undefined.</p>
<p>Calling this function after it returns something other than <i>1</i> is undefined behavior.</p> <h2>QUERY FORMATTING</h2>
<p>You may not change the values of <i>numq</i> or <i>query</i> between the call to <b><a href="/docs/linux/man/3-upscli_list_start/">upscli_list_start</a></b>(3) and the first call to this function. You also may not change the values between calls to this function.</p> <h2>ANSWER FORMATTING</h2>
<p>The contents of <i>numa</i> and <i>answer</i> work just like a call to <b><a href="/docs/linux/man/3-upscli_get/">upscli_get</a></b>(3). The values returned by <b><a href="/docs/linux/man/8-upsd/">upsd</a></b>(8) are identical to a single item request, so this is not surprising.</p> <h2>ERROR CHECKING</h2>
<p>This function checks the response from <b><a href="/docs/linux/man/8-upsd/">upsd</a></b>(8) against your query. If the response is not part of the list you have requested, it will return an error code.</p>
<p>When this happens, <b><a href="/docs/linux/man/3-upscli_upserror/">upscli_upserror</a></b>(3) will return UPSCLI_ERR_PROTOCOL.</p> <h2>RETURN VALUE</h2>
<p>The <b>upscli_list_next()</b> function returns <i>1</i> when list data is present, <i>0</i> if the list is finished, or <i>-1</i> if an error occurs.</p>
<p>It is possible to have an empty list. The function will return <i>0</i> for its first call in that case.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-upscli_list_start/">upscli_list_start</a></b>(3), <b><a href="/docs/linux/man/3-upscli_strerror/">upscli_strerror</a></b>(3), <b><a href="/docs/linux/man/3-upscli_upserror/">upscli_upserror</a></b>(3)</p>
