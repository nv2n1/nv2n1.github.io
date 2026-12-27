---
title: "CURLOPT_HSTS(3)"
name: "curlopt_hsts"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_hsts/"
description: "CURLOPT_HSTS – HSTS cache filename"
---

<p>CURLOPT_HSTS – HSTS cache filename</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_HSTS, char *filename);</code></pre><h2>DESCRIPTION</h2>
<p>Make the <i>filename</i> point to a filename to load an existing HSTS cache from, and to store the cache in when the easy handle is closed. Setting a filename with this option also enables HSTS for this handle (the equivalent of setting <i>CURLHSTS_ENABLE</i> with <i>CURLOPT_HSTS_CTRL(3)</i>).</p>
<p>If the given file does not exist or contains no HSTS entries at startup, the HSTS cache starts empty. Setting the filename to NULL allows HSTS without reading from or writing to any file. NULL also makes libcurl clear the list of files to read HSTS data from, if any such were previously set.</p>
<p>If this option is set multiple times, libcurl loads cache entries from each given file but only stores the last used name for later writing.</p>
<p>Since libcurl 8.20.0, each in-memory HSTS cache (per easy handle or shared cache) holds no more than the most recently added 10,000 HSTS hostnames.</p> <h2>FILE FORMAT</h2>
<p>The HSTS cache is saved to and loaded from a text file with one entry per physical line. Each line in the file has the following format:</p>

<pre>[host] [stamp]</pre>
<p>[host] is the domain name for the entry and the name is dot-prefixed if it is an entry valid for all subdomains to the name as well or only for the exact name.</p>
<p>[stamp] is the time (in UTC) when the entry expires and it uses the format &quot;YYYYMMDD HH:MM:SS&quot;.</p>
<p>Lines starting with &quot;#&quot; are treated as comments and are ignored. There is currently no length or size limit.</p> <h2>DEFAULT</h2>
<p>NULL, no filename</p> <h2>SECURITY CONCERNS</h2>
<p>We strongly urge users to stick to <i>HTTPS://</i> URLs, which makes this option unnecessary.</p>
<p>libcurl cannot fully protect against attacks where an attacker has write access to the same directory where it is directed to save files. This is particularly sensitive if you save files using elevated privileges.</p>
<p>libcurl creates the file to store HSTS data in using default file permissions, meaning that on *nix systems you may need to restrict your umask to prevent other users on the same system to access the file.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects http only</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com&quot;);
    curl_easy_setopt(curl, CURLOPT_HSTS, &quot;/home/user/.hsts-cache&quot;);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.74.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b>CURLOPT_ALTSVC</b>(3), <b>CURLOPT_HSTS_CTRL</b>(3), <b><a href="/docs/linux/man/3-curlopt_resolve/">CURLOPT_RESOLVE</a></b>(3)</p>
