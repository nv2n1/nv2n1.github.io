---
title: "curlopt_conv_from_network_function(3)"
name: "curlopt_conv_from_network_function"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_conv_from_network_function/"
description: "curlopt_conv_from_network_function – convert data from network to host encoding"
---

<p>CURLOPT_CONV_FROM_NETWORK_FUNCTION – convert data from network to host encoding</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode conv_callback(char *ptr, size_t length);
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_CONV_FROM_NETWORK_FUNCTION,
                          conv_callback);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a pointer to your callback function, which should match the prototype shown above.</p>
<p>Applies to non-ASCII platforms. <i><a href="/docs/linux/man/3-curl_version_info/">curl_version_info</a>(3)</i> returns the <b>CURL_VERSION_CONV</b> feature bit set if this option is provided.</p>
<p>The data to be converted is in a buffer pointed to by the <i>ptr</i> parameter. The amount of data to convert is indicated by the <i>length</i> parameter. The converted data overlays the input data in the buffer pointed to by the ptr parameter. <i>CURLE_OK</i> must be returned upon successful conversion. A CURLcode return value defined by curl.h, such as <i>CURLE_CONV_FAILED</i>, should be returned if an error was encountered.</p>
<p><i><a href="/docs/linux/man/3-curlopt_conv_from_network_function/">CURLOPT_CONV_FROM_NETWORK_FUNCTION</a>(3)</i> converts to host encoding from the network encoding. It is used when commands or ASCII data are received over the network.</p>
<p>If you set a callback pointer to NULL, or do not set it at all, the built-in libcurl iconv functions are used. If HAVE_ICONV was not defined when libcurl was built, and no callback has been established, the conversion returns the <b>CURLE_CONV_REQD</b> error code.</p>
<p>If <b>HAVE_ICONV</b> is defined, <b>CURL_ICONV_CODESET_OF_HOST</b> must also be defined. For example:</p>

<pre>#define CURL_ICONV_CODESET_OF_HOST &quot;IBM-1047&quot;</pre>
<p>The iconv code in libcurl defaults the network and UTF8 codeset names as follows:</p>

<pre>#define CURL_ICONV_CODESET_OF_NETWORK &quot;ISO8859-1&quot;
#define CURL_ICONV_CODESET_FOR_UTF8  &quot;UTF-8&quot;</pre>
<p>You need to override these definitions if they are different on your system.</p> <h2>DEFAULT</h2>
<p>NULL</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>static CURLcode my_conv_from_ascii_to_ebcdic(char *buffer, size_t length)
{
  int rc = 0;
  /* in-place convert 'buffer' from ASCII to EBCDIC */
  if(rc == 0) {
    /* success */
    return CURLE_OK;
  }
  else {
    return CURLE_CONV_FAILED;
  }
}
int main(void)
{
  CURL *curl = curl_easy_init();
  /* use platform-specific functions for codeset conversions */
  curl_easy_setopt(curl, CURLOPT_CONV_FROM_NETWORK_FUNCTION,
                   my_conv_from_ascii_to_ebcdic);
}</pre> <h2>DEPRECATED</h2>
<p>Not available and deprecated since 7.82.0.</p>
<p>Available only if <b>CURL_DOES_CONVERSIONS</b> was defined when libcurl was built.</p> <h2>AVAILABILITY</h2>
<p>Added in curl 7.15.4</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_conv_from_utf8_function/">CURLOPT_CONV_FROM_UTF8_FUNCTION</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_conv_to_network_function/">CURLOPT_CONV_TO_NETWORK_FUNCTION</a></b>(3)</p>
