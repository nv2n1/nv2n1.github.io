---
title: "curl_easy_option_by_name(3)"
name: "curl_easy_option_by_name"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curl_easy_option_by_name/"
description: "curl_easy_option_by_name – find an easy setopt option by name"
---

<p>curl_easy_option_by_name – find an easy setopt option by name</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
const struct curl_easyoption *curl_easy_option_by_name(const char *name);</code></pre><h2>DESCRIPTION</h2>
<p>Given a <b>name</b>, this function returns a pointer to the <i>curl_easyoption</i> struct, holding information about the <i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> option using that name. The name should be specified without the <i>CURLOPT_</i> prefix and the name comparison is made case insensitive.</p>
<p>If libcurl has no option with the given name, this function returns NULL.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  const struct curl_easyoption *opt = curl_easy_option_by_name(&quot;URL&quot;);
  if(opt) {
    printf(&quot;This option wants CURLoption %x\n&quot;, (int)opt-&gt;id);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.73.0</p> <h2>RETURN VALUE</h2>
<p>A pointer to the <i>curl_easyoption</i> struct for the option or NULL.</p> <h2>SEE ALSO</h2>
<p><b>curl_easy_option_by_id</b>(3), <b>curl_easy_option_next</b>(3), <b><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a></b>(3)</p>
