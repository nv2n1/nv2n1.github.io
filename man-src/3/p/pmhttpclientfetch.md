---
title: "pmhttpClientFetch(3)"
name: "pmhttpclientfetch"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmhttpclientfetch/"
description: "pmhttpNewClient, pmhttpFreeClient, pmhttpClientFetch – simple HTTP client interfaces"
---

<p><b>pmhttpNewClient</b>, <b>pmhttpFreeClient</b>, <b>pmhttpClientFetch</b> - simple HTTP client interfaces</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b> <br/> #include &lt;pcp/pmhttp.h&gt;</p>
<p>struct http_client *pmhttpNewClient(void); <br/> void pmhttpFreeClient(struct http_client *<i>client</i>); <br/> int pmhttpClientFetch(struct http_client *<i>client</i>, <br/> const char *<i>url</i>, char *<i>bodybuf</i>, size_t <i>bodylen</i>, char *<i>typebuf</i>, size_t <i>typelen</i>); <br/>
</p>
<p>cc ... -lpcp_web</p> <h2>DESCRIPTION</h2>
<p><b>pmhttpNewClient</b> allocates and initializes an opaque HTTP client that is ready to make requests from a server.</p>
<p>The URL request interface <b>pmhttpClientFetch</b> issues an HTTP GET request to the server specified in the supplied <i>url</i>. The body of the response is returned in the caller supplied <i>bodybuf</i> buffer, of <i>bodylen</i> bytes length. An optional <i>typebuf</i> buffer, of <i>typelen</i> bytes length, can also be supplied and (if non-NULL) will contain the value of the content-type header returned from the server.</p>
<p>The <i>url</i> parameter is an <i>RFC1630</i> format URL. This will typically be prefixed with &quot;http://&quot;, however these interfaces also support Unix domain sockets. Those are instead prefixed by &quot;unix://&quot;, followed by the full filesystem path to the desired Unix domain socket.</p>
<p>To free up resources associated with an HTTP client, including closing any persistent server connection that has been established earlier, is accomplished using the <b>pmhttpFreeClient</b> routine.</p> <h2>DIAGNOSTICS</h2>
<p><b>pmhttpNewClient</b> will return NULL on failure, which can only occur when allocation of memory is not possible.</p>
<p><b>pmhttpClientFetch</b> will return the number of bytes places into the <i>bodybuf</i> buffer, else a negated error code indicating the nature of the failure.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pmdaapache/">pmdaapache</a></b>(1), <b>pmjsonInit</b>(3), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmwebapi/">PMWEBAPI</a></b>(3) and <b>https://tools.ietf.org/html/rfc1630</b>.</p>
