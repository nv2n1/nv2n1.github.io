---
title: "curlopt_ftp_filemethod(3)"
name: "curlopt_ftp_filemethod"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_ftp_filemethod/"
description: "curlopt_ftp_filemethod – select directory traversing method for FTP"
---

<p>CURLOPT_FTP_FILEMETHOD – select directory traversing method for FTP</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_FTP_FILEMETHOD,
                          long method);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a long telling libcurl which <i>method</i> to use to reach a file on a FTP(S) server.</p>
<p>This option exists because some server implementations are not compliant to what the standards say should work.</p>
<p>The argument should be one of the following alternatives:</p>
<dl> 
<dt>CURLFTPMETHOD_MULTICWD</dt> 
<dd>libcurl does a single CWD operation for each path part in the given URL. For deep hierarchies this means many commands. This is how RFC 1738 says it should be done. This is the default but the slowest behavior.</dd> 
<dt>CURLFTPMETHOD_NOCWD</dt> 
<dd>libcurl makes no CWD at all. libcurl does SIZE, RETR, STOR etc and gives a full path to the server for all these commands. This is the fastest behavior since it skips having to change directories.</dd> 
<dt>CURLFTPMETHOD_SINGLECWD</dt> 
<dd>libcurl does one CWD with the full target directory and then operates on the file &amp;&quot;normally&quot; (like in the multicwd case). This is somewhat more standards compliant than 'nocwd' but without the full penalty of 'multicwd'.</dd>
</dl> <h2>DEFAULT</h2>
<p>CURLFTPMETHOD_MULTICWD</p> <h2>PROTOCOLS</h2>
<p>This functionality affects ftp only</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;ftp://example.com/1/2/3/4/new.txt&quot;);
    curl_easy_setopt(curl, CURLOPT_FTP_FILEMETHOD, CURLFTPMETHOD_SINGLECWD);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>HISTORY</h2>
<p><b>CURLFTPMETHOD_</b>* enums became <i>long</i> types in 8.16.0, prior to this version a <i>long</i> cast was necessary when passed to <i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i>.</p> <h2>AVAILABILITY</h2>
<p>Added in curl 7.15.1</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_dirlistonly/">CURLOPT_DIRLISTONLY</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_ftp_skip_pasv_ip/">CURLOPT_FTP_SKIP_PASV_IP</a></b>(3)</p>
