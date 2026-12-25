---
title: "curlopt_ftpport(3)"
name: "curlopt_ftpport"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_ftpport/"
description: "curlopt_ftpport – make FTP transfer active"
---

<p>CURLOPT_FTPPORT – make FTP transfer active</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_FTPPORT, char *spec);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a pointer to a null-terminated string as parameter. It specifies that the FTP transfer should be made actively and the given string is used to get the IP address to use for the FTP PORT instruction.</p>
<p>The PORT instruction tells the remote server to do a TCP connect to our specified IP address. The string may be a plain IP address, a hostname, a network interface name (under Unix) or a '-' symbol to let the library use your system's default IP address. Default FTP operations are passive, and does not use the PORT command.</p>
<p>The address can be followed by a ':' to specify a port, optionally followed by a '-' to specify a port range. If the port specified is 0, the operating system picks a free port. If a range is provided and all ports in the range are not available, libcurl reports CURLE_FTP_PORT_FAILED for the handle. Invalid port/range settings are ignored. IPv6 addresses followed by a port or port range have to be in brackets. IPv6 addresses without port/range specifier can be in brackets.</p>
<p>Examples with specified ports:</p>

<pre>eth0:0
192.168.1.2:32000-33000
curl.se:32123
[::1]:1234-4567</pre>
<p>We strongly advise against specifying the address with a name, as it causes libcurl to do a blocking name resolve call to retrieve the IP address. That name resolve operation does <b>not</b> use DNS-over-HTTPS even if <i>CURLOPT_DOH_URL(3)</i> is set.</p>
<p>Using anything else than &quot;-&quot; for this option should typically only be done if you have special knowledge and confirmation that it works.</p>
<p>The application does not have to keep the string around after setting this option.</p>
<p>Using this option multiple times makes the last set string override the previous ones. You disable PORT again and go back to using the passive version by setting this option to NULL.</p> <h2>DEFAULT</h2>
<p>NULL</p> <h2>PROTOCOLS</h2>
<p>This functionality affects ftp only</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL,
                     &quot;ftp://example.com/old-server/file.txt&quot;);
    curl_easy_setopt(curl, CURLOPT_FTPPORT, &quot;-&quot;);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.1</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_accepttimeout_ms/">CURLOPT_ACCEPTTIMEOUT_MS</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_ftp_use_eprt/">CURLOPT_FTP_USE_EPRT</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_ftp_use_epsv/">CURLOPT_FTP_USE_EPSV</a></b>(3)</p>
