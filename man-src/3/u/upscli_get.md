---
title: "upscli_get(3)"
name: "upscli_get"
section: "3"
letter: "u"
url: "/docs/linux/man/3-upscli_get/"
description: "upscli_get – Retrieve data from an UPS"
---

<p>upscli_get – Retrieve data from an UPS</p> <h2>SYNOPSIS</h2>
<pre><code>        #include &lt;upsclient.h&gt;
        int upscli_get(
                UPSCONN_t *ups,
                size_t numq,
                const char **query,
                size_t *numa,
                char ***answer)</code></pre><h2>DESCRIPTION</h2>
<p>The <b>upscli_get()</b> function takes the pointer <i>ups</i> to a UPSCONN_t state structure, and the pointer <i>query</i> to an array of <i>numq</i> query elements. It builds a properly-formatted request from those elements and transmits it to <b><a href="/docs/linux/man/8-upsd/">upsd</a></b>(8).</p>
<p>Upon success, the response will be split into separate components. A pointer to those components will be returned in <i>answer</i>. The number of usable answer components will be returned in <i>numa</i>.</p> <h2>USES</h2>
<p>This function implements the &quot;GET&quot; command in the NUT protocol. As a result, you can use it to request many different things from the server.</p>
<p>Some examples are:</p>

<p>•GET NUMLOGINS &lt;ups&gt;</p>

<p>•GET UPSDESC &lt;ups&gt;</p>

<p>•GET VAR &lt;ups&gt; &lt;var&gt;</p>

<p>•GET TYPE &lt;ups&gt; &lt;var&gt;</p>

<p>•GET DESC &lt;ups&gt; &lt;var&gt;</p>

<p>•GET CMDDESC &lt;ups&gt; &lt;cmd&gt;</p> <h2>QUERY FORMATTING</h2>
<p>To generate a request for GET NUMLOGINS su700, you would populate query and numq as follows:</p>
 <pre>        size_t numq;
        const char *query[2];
        query[0] = &quot;NUMLOGINS&quot;;
        query[1] = &quot;su700&quot;;
        numq = 2;</pre> <p>All escaping of special characters and quoting of elements with spaces is handled for you inside this function.</p> <h2>ANSWER FORMATTING</h2>
<p>The raw response from upsd to the above query would be NUMLOGINS su700 1.</p>
<p>Since this is split up for you, the values work out like this:</p>
 <pre>        size_t numa;
        numa = 3;
        answer[0] = &quot;NUMLOGINS&quot;
        answer[1] = &quot;su700&quot;
        answer[2] = &quot;1&quot;</pre> <p>Notice that the value which you seek typically starts at answer[numq].</p> <h2>ERROR CHECKING</h2>
<p>This function will check your query against the response from <b><a href="/docs/linux/man/8-upsd/">upsd</a></b>(8) data server.</p>
<p>For example, if you send &quot;VAR&quot; &quot;su700&quot; &quot;ups.status&quot;, it will expect to see those at the beginning of the response.</p>
<p>If the results from upsd do not pass this case-insensitive test against your request, this function will return an error. When this happens, <b><a href="/docs/linux/man/3-upscli_upserror/">upscli_upserror</a></b>(3) will return <i>UPSCLI_ERR_PROTOCOL</i>.</p> <h2>ANSWER ARRAY LIFETIME</h2>
<p>The pointers contained within the <i>answer</i> array are only valid until the next call to an <i>upsclient</i> function which references them. If you need to use data from multiple calls, you must copy it somewhere else first.</p>
<p>The <i>answer</i> array and its elements may change locations, so you must not rely on previous addresses. You must only use the addresses which were returned by the most recent call. You also must not attempt to use more than <i>numa</i> elements in <i>answer</i>. Such behavior is undefined, and may yield bogus data or a crash.</p>
<p>The array will be deleted after calling <b><a href="/docs/linux/man/3-upscli_disconnect/">upscli_disconnect</a></b>(3). Any access after that point is also undefined.</p> <h2>RETURN VALUE</h2>
<p>The <b>upscli_get()</b> function returns <i>0</i> on success, or <i>-1</i> if an error occurs.</p>
<p>If <b>upsd</b> disconnects, you may need to handle or ignore SIGPIPE in order to prevent your program from terminating the next time that the library writes to the disconnected socket.</p>
<p>The following code in your initialization function will allow the <b>upscli_get()</b> call to return an error in that case:</p>
 <pre>        #include &lt;signal.h&gt;
        ...
        signal (SIGPIPE, SIG_IGN);
        ...</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-upscli_list_start/">upscli_list_start</a></b>(3), <b><a href="/docs/linux/man/3-upscli_list_next/">upscli_list_next</a></b>(3), <b><a href="/docs/linux/man/3-upscli_strerror/">upscli_strerror</a></b>(3), <b><a href="/docs/linux/man/3-upscli_upserror/">upscli_upserror</a></b>(3)</p>
