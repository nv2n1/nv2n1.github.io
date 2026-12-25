---
title: "curlopt_postfields(3)"
name: "curlopt_postfields"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_postfields/"
description: "curlopt_postfields – data to POST to server"
---

<p>CURLOPT_POSTFIELDS – data to POST to server</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_POSTFIELDS, char *postdata);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a char pointer as parameter, pointing to the data buffer to use in an HTTP POST operation or an MQTT subscribe. The data must be formatted and encoded the way you want the server to receive it. libcurl does not convert or encode it in any way. For example, a web server may assume that this data is URL encoded.</p>
<p>The data pointed to is NOT copied by the library: as a consequence, it must be preserved by the calling application until the associated transfer finishes. This behavior can be changed (so libcurl does copy the data) by instead using the <i><a href="/docs/linux/man/3-curlopt_copypostfields/">CURLOPT_COPYPOSTFIELDS</a>(3)</i> option.</p>
<p>This POST is a normal <b>application/x-www-form-urlencoded</b> kind (and libcurl sets that Content-Type by default when this option is used), which is commonly used by HTML forms. Change Content-Type with <i><a href="/docs/linux/man/3-curlopt_httpheader/">CURLOPT_HTTPHEADER</a>(3)</i>.</p>
<p>You can use <i><a href="/docs/linux/man/3-curl_easy_escape/">curl_easy_escape</a>(3)</i> to URL encode your data, if necessary. It returns a pointer to an encoded string that can be passed as <i>postdata</i>.</p>
<p>Using <i><a href="/docs/linux/man/3-curlopt_postfields/">CURLOPT_POSTFIELDS</a>(3)</i> implies setting <i><a href="/docs/linux/man/3-curlopt_post/">CURLOPT_POST</a>(3)</i> to 1.</p>
<p>If <i><a href="/docs/linux/man/3-curlopt_postfields/">CURLOPT_POSTFIELDS</a>(3)</i> is explicitly set to NULL then libcurl gets the POST data from the read callback. To send a zero-length (empty) POST, set <i><a href="/docs/linux/man/3-curlopt_postfields/">CURLOPT_POSTFIELDS</a>(3)</i> to an empty string, or set <i><a href="/docs/linux/man/3-curlopt_post/">CURLOPT_POST</a>(3)</i> to 1 and <i><a href="/docs/linux/man/3-curlopt_postfieldsize/">CURLOPT_POSTFIELDSIZE</a>(3)</i> to 0.</p>
<p>libcurl assumes this option points to a null-terminated string unless you also set <i><a href="/docs/linux/man/3-curlopt_postfieldsize/">CURLOPT_POSTFIELDSIZE</a>(3)</i> to specify the length of the provided data, which then is strictly required if you want to send off null bytes included in the data.</p>
<p>Using POST with HTTP 1.1 implies the use of a &quot;Expect: 100-continue&quot; header, and libcurl adds that header automatically if the POST is either known to be larger than 1MB or if the expected size is unknown. You can disable this header with <i><a href="/docs/linux/man/3-curlopt_httpheader/">CURLOPT_HTTPHEADER</a>(3)</i> as usual.</p>
<p>To make <b>multipart/formdata</b> posts, check out the <i>CURLOPT_MIMEPOST(3)</i> option combined with <i>curl_mime_init(3)</i>.</p>
<p>Using this option multiple times makes the last set pointer override the previous ones. Set it to NULL to disable its use again.</p> <h2>DEFAULT</h2>
<p>NULL</p> <h2>PROTOCOLS</h2>
<p>This functionality affects http and mqtt</p> <h2>EXAMPLE</h2>
<pre>/* send an application/x-www-form-urlencoded POST */
int main(void)
{
  CURLcode result = CURLE_OK;
  CURL *curl = curl_easy_init();
  if(curl) {
    const char *data = &quot;data to send&quot;;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com&quot;);
    /* size of the POST data if strlen() is not good enough */
    curl_easy_setopt(curl, CURLOPT_POSTFIELDSIZE, 12L);
    /* pass in a pointer to the data - libcurl does not copy */
    curl_easy_setopt(curl, CURLOPT_POSTFIELDS, data);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
  /* send an application/json POST */
  curl = curl_easy_init();
  if(curl) {
    const char *json = &quot;{\&quot;name\&quot;: \&quot;daniel\&quot;}&quot;;
    struct curl_slist *slist1 = NULL;
    slist1 = curl_slist_append(slist1, &quot;Content-Type: application/json&quot;);
    slist1 = curl_slist_append(slist1, &quot;Accept: application/json&quot;);
    /* set custom headers */
    curl_easy_setopt(curl, CURLOPT_HTTPHEADER, slist1);
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com&quot;);
    /* pass in a pointer to the data - libcurl does not copy */
    curl_easy_setopt(curl, CURLOPT_POSTFIELDS, json);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.1</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_copypostfields/">CURLOPT_COPYPOSTFIELDS</a></b>(3), <b>CURLOPT_MIMEPOST</b>(3), <b><a href="/docs/linux/man/3-curlopt_postfieldsize/">CURLOPT_POSTFIELDSIZE</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_readfunction/">CURLOPT_READFUNCTION</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_upload/">CURLOPT_UPLOAD</a></b>(3)</p>
