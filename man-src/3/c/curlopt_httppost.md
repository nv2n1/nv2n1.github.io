---
title: "curlopt_httppost(3)"
name: "curlopt_httppost"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_httppost/"
description: "curlopt_httppost – multipart formpost content"
---

<p>CURLOPT_HTTPPOST – multipart formpost content</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_HTTPPOST,
                          struct curl_httppost *formpost);</code></pre><h2>DESCRIPTION</h2>
<p><b>This option is deprecated.</b> Use <i>CURLOPT_MIMEPOST(3)</i> instead.</p>
<p>Tells libcurl you want a <b>multipart/formdata</b> HTTP POST to be made and you instruct what data to pass on to the server in the <i>formpost</i> argument. Pass a pointer to a linked list of <i>curl_httppost</i> structs as parameter. The easiest way to create such a list, is to use <i><a href="/docs/linux/man/3-curl_formadd/">curl_formadd</a>(3)</i> as documented. The data in this list must remain intact as long as the curl transfer is alive and is using it.</p>
<p>Using POST with HTTP 1.1 implies the use of a &quot;Expect: 100-continue&quot; header. You can disable this header with <i><a href="/docs/linux/man/3-curlopt_httpheader/">CURLOPT_HTTPHEADER</a>(3)</i>.</p>
<p>When setting <i><a href="/docs/linux/man/3-curlopt_httppost/">CURLOPT_HTTPPOST</a>(3)</i>, libcurl automatically sets <i><a href="/docs/linux/man/3-curlopt_nobody/">CURLOPT_NOBODY</a>(3)</i> to 0.</p> <h2>DEFAULT</h2>
<p>NULL</p> <h2>PROTOCOLS</h2>
<p>This functionality affects http only</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  struct curl_httppost *formpost;
  struct curl_httppost *lastptr;
  /* Fill in the file upload field. This makes libcurl load data from
     the given filename when curl_easy_perform() is called. */
  curl_formadd(&amp;formpost,
               &amp;lastptr,
               CURLFORM_COPYNAME, &quot;sendfile&quot;,
               CURLFORM_FILE, &quot;postit2.c&quot;,
               CURLFORM_END);
  /* Fill in the filename field */
  curl_formadd(&amp;formpost,
               &amp;lastptr,
               CURLFORM_COPYNAME, &quot;filename&quot;,
               CURLFORM_COPYCONTENTS, &quot;postit2.c&quot;,
               CURLFORM_END);
  /* Fill in the submit field too, even if this is rarely needed */
  curl_formadd(&amp;formpost,
               &amp;lastptr,
               CURLFORM_COPYNAME, &quot;submit&quot;,
               CURLFORM_COPYCONTENTS, &quot;send&quot;,
               CURLFORM_END);
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_HTTPPOST, formpost);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
  curl_formfree(formpost);
}</pre> <h2>DEPRECATED</h2>
<p>Deprecated in 7.56.0.</p> <h2>AVAILABILITY</h2>
<p>Added in curl 7.1</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b>CURLOPT_MIMEPOST</b>(3), <b><a href="/docs/linux/man/3-curlopt_post/">CURLOPT_POST</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_postfields/">CURLOPT_POSTFIELDS</a></b>(3), <b><a href="/docs/linux/man/3-curl_formadd/">curl_formadd</a></b>(3), <b><a href="/docs/linux/man/3-curl_formfree/">curl_formfree</a></b>(3), <b>curl_mime_init</b>(3)</p>
