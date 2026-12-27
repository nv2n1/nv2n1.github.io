---
title: "CURLOPT_ALTSVC(3)"
name: "curlopt_altsvc"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_altsvc/"
description: "CURLOPT_ALTSVC – alt-svc cache filename"
---

<p>CURLOPT_ALTSVC – alt-svc cache filename</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_ALTSVC, char *filename);</code></pre><h2>DESCRIPTION</h2>
<p>Pass in a pointer to a <i>filename</i> to instruct libcurl to use that file as the Alt-Svc cache to read existing cache contents from and possibly also write it back to after a transfer, unless <b>CURLALTSVC_READONLYFILE</b> is set in <i>CURLOPT_ALTSVC_CTRL(3)</i>.</p>
<p>Specify a blank filename (&quot;&quot;) to make libcurl not load from a file at all.</p>
<p>The application does not have to keep the string around after setting this option.</p>
<p>Using this option multiple times makes the last set string override the previous ones. Set it to NULL to disable its use again.</p> <h2>SECURITY CONCERNS</h2>
<p>libcurl cannot fully protect against attacks where an attacker has write access to the same directory where it is directed to save files. This is particularly sensitive if you save files using elevated privileges.</p>
<p>libcurl creates the file to store the alt-svc cache in using default file permissions, meaning that on *nix systems you may need to restrict your umask to prevent other users on the same system to access the file.</p> <h2>DEFAULT</h2>
<p>NULL. The alt-svc cache is not read nor written to file.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects http only</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_ALTSVC_CTRL, CURLALTSVC_H1);
    curl_easy_setopt(curl, CURLOPT_ALTSVC, &quot;altsvc-cache.txt&quot;);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>HISTORY</h2>
<p><b>CURLALTSVC_</b>* macros became <i>long</i> types in 8.16.0, prior to this version a <i>long</i> cast was necessary when passed to <i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i>.</p> <h2>FILE FORMAT</h2>
<p>A text based file with one line per alt-svc entry and each line consists of nine space-separated fields.</p>
<p>An example line could look like</p>

<pre>h2 www.example.com 8443 h3 second.example.com 443 &quot;20190808 06:18:37&quot; 1 0</pre>
<p>The fields of that line are:</p>
<dl> 
<dt>h2</dt> 
<dd>ALPN id for the source origin</dd> 
<dt>www.example.comp</dt> 
<dd>Hostname for the source origin</dd> 
<dt>8443</dt> 
<dd>Port number for the source origin</dd> 
<dt>h3</dt> 
<dd>ALPN id for the destination host</dd> 
<dt>second.example.com</dt> 
<dd>Hostname for the destination host</dd> 
<dt>443</dt> 
<dd>Port number for the destination host</dd> 
<dt>2019*</dt> 
<dd>Expiration date and time of this entry within double quotes. The date format is &quot;YYYYMMDD HH:MM:SS&quot; and the time zone is GMT.</dd> 
<dt>1</dt> 
<dd>Boolean (1 or 0) if &quot;persist&quot; was set for this entry</dd> 
<dt>0</dt> 
<dd>Integer priority value (not currently used)</dd>
</dl> <h2>AVAILABILITY</h2>
<p>Added in curl 7.64.1</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b>CURLOPT_ALTSVC_CTRL</b>(3), <b>CURLOPT_CONNECT_TO</b>(3), <b><a href="/docs/linux/man/3-curlopt_cookiefile/">CURLOPT_COOKIEFILE</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_resolve/">CURLOPT_RESOLVE</a></b>(3)</p>
