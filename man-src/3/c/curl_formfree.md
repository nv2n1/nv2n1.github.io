---

title: "curl_formfree(3)"
name: "curl_formfree"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curl_formfree/"
description: "curl_formfree – free a previously build multipart form post chain"
---

<p>curl_formfree – free a previously build multipart form post chain</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
void curl_formfree(struct curl_httppost *form);</code></pre><h2>DESCRIPTION</h2>
<p>This function is deprecated. Do not use. See <i>curl_mime_init(3)</i> instead.</p>
<p>curl_formfree() is used to clean up data previously built/appended with <i><a href="/docs/linux/man/3-curl_formadd/">curl_formadd</a>(3)</i>. This must be called when the data has been used, which typically means after <i><a href="/docs/linux/man/3-curl_easy_perform/">curl_easy_perform</a>(3)</i> has been called.</p>
<p>The pointer to free is the same pointer you passed to the <i><a href="/docs/linux/man/3-curlopt_httppost/">CURLOPT_HTTPPOST</a>(3)</i> option, which is the <i>firstitem</i> pointer from the <i><a href="/docs/linux/man/3-curl_formadd/">curl_formadd</a>(3)</i> invoke(s).</p>
<p><b>form</b> is the pointer as returned from a previous call to <i><a href="/docs/linux/man/3-curl_formadd/">curl_formadd</a>(3)</i> and may be NULL.</p>
<p>Passing in a NULL pointer in <i>form</i> makes this function return immediately with no action.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects http only</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    struct curl_httppost *formpost;
    struct curl_httppost *lastptr;
    /* Fill in a file upload field */
    curl_formadd(&amp;formpost,
                 &amp;lastptr,
                 CURLFORM_COPYNAME, &quot;file&quot;,
                 CURLFORM_FILE, &quot;nice-image.jpg&quot;,
                 CURLFORM_END);
    curl_easy_setopt(curl, CURLOPT_HTTPPOST, formpost);
    curl_easy_perform(curl);
    /* then cleanup the formpost chain */
    curl_formfree(formpost);
  }
}</pre> <h2>DEPRECATED</h2>
<p>Deprecated in 7.56.0.</p> <h2>AVAILABILITY</h2>
<p>Added in curl 7.1</p> <h2>RETURN VALUE</h2>
<p>None</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curl_formadd/">curl_formadd</a></b>(3), <b>curl_mime_free</b>(3), <b>curl_mime_init</b>(3)</p>
