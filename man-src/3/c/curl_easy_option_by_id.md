---
title: "curl_easy_option_by_id(3)"
name: "curl_easy_option_by_id"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curl_easy_option_by_id/"
description: "curl_easy_option_by_id – find an easy setopt option by id"
---

<p>curl_easy_option_by_id – find an easy setopt option by id</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
const struct curl_easyoption *curl_easy_option_by_id(CURLoption id);</code></pre><h2>DESCRIPTION</h2>
<p>Given a <i>CURLoption</i> <b>id</b>, this function returns a pointer to the <i>curl_easyoption</i> struct, holding information about the <i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> option using that id. The option id is the <i>CURLOPT_</i> prefixed ones provided in the standard curl/curl.h header file. This function returns the non-alias version of the cases where there is an alias function as well.</p>
<p>If libcurl has no option with the given id, this function returns NULL.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  const struct curl_easyoption *opt = curl_easy_option_by_id(CURLOPT_URL);
  if(opt) {
    printf(&quot;This option wants type %x\n&quot;, opt-&gt;type);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.73.0</p> <h2>RETURN VALUE</h2>
<p>A pointer to the <i>curl_easyoption</i> struct for the option or NULL.</p> <h2>SEE ALSO</h2>
<p><b>curl_easy_option_by_name</b>(3), <b>curl_easy_option_next</b>(3), <b><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a></b>(3)</p>
