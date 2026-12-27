---
title: "CURLOPT_TFTP_NO_OPTIONS(3)"
name: "curlopt_tftp_no_options"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_tftp_no_options/"
description: "CURLOPT_TFTP_NO_OPTIONS – send no TFTP options requests"
---

<p>CURLOPT_TFTP_NO_OPTIONS – send no TFTP options requests</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_TFTP_NO_OPTIONS, long onoff);</code></pre><h2>DESCRIPTION</h2>
<p>Set <i>onoff</i> to 1L to exclude all TFTP options defined in RFC 2347, RFC 2348 and RFC 2349 from read and write requests.</p>
<p>This option improves interoperability with legacy servers that do not acknowledge or properly implement TFTP options. When this option is used <i><a href="/docs/linux/man/3-curlopt_tftp_blksize/">CURLOPT_TFTP_BLKSIZE</a>(3)</i> is ignored.</p> <h2>DEFAULT</h2>
<p>0</p> <h2>PROTOCOLS</h2>
<p>This functionality affects tftp only</p> <h2>EXAMPLE</h2>
<pre>size_t write_callback(char *ptr, size_t size, size_t nmemb, void *fp)
{
  return fwrite(ptr, size, nmemb, (FILE *)fp);
}
int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result = CURLE_OK;
    FILE *fp = fopen(&quot;foo.bin&quot;, &quot;wb&quot;);
    if(fp) {
      curl_easy_setopt(curl, CURLOPT_WRITEDATA, (void *)fp);
      curl_easy_setopt(curl, CURLOPT_WRITEFUNCTION, write_callback);
      curl_easy_setopt(curl, CURLOPT_URL, &quot;tftp://example.com/foo.bin&quot;);
      /* do not send TFTP options requests */
      curl_easy_setopt(curl, CURLOPT_TFTP_NO_OPTIONS, 1L);
      /* Perform the request */
      result = curl_easy_perform(curl);
      fclose(fp);
    }
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.48.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_tftp_blksize/">CURLOPT_TFTP_BLKSIZE</a></b>(3)</p>
