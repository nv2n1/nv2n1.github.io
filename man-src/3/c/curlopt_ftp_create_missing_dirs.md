---
title: "curlopt_ftp_create_missing_dirs(3)"
name: "curlopt_ftp_create_missing_dirs"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_ftp_create_missing_dirs/"
description: "curlopt_ftp_create_missing_dirs – create missing directories for FTP and SFTP"
---

<p>CURLOPT_FTP_CREATE_MISSING_DIRS – create missing directories for FTP and SFTP</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
#define CURLFTP_CREATE_DIR_NONE  0L
#define CURLFTP_CREATE_DIR       1L
#define CURLFTP_CREATE_DIR_RETRY 2L
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_FTP_CREATE_MISSING_DIRS,
                          long create);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a long telling libcurl to <i>create</i> the dir. If the value is <i>CURLFTP_CREATE_DIR</i> (1), libcurl may create any remote directory that it fails to &quot;move&quot; into.</p>
<p>For FTP requests, that means a CWD command fails. CWD being the command that changes working directory.</p>
<p>For SFTP requests, libcurl may create the remote directory if it cannot obtain a handle to the target-location. The creation fails if a file of the same name as the directory to create already exists or lack of permissions prevents creation.</p>
<p>Setting <i>create</i> to <i>CURLFTP_CREATE_DIR_RETRY</i> (2), tells libcurl to retry the CWD command again if the subsequent <b>MKD</b> command fails. This is especially useful if you are doing many simultaneous connections against the same server and they all have this option enabled, as then CWD may first fail but then another connection does <b>MKD</b> before this connection and thus <b>MKD</b> fails but trying CWD works.</p> <h2>DEFAULT</h2>
<p>CURLFTP_CREATE_DIR_NONE (0)</p> <h2>PROTOCOLS</h2>
<p>This functionality affects ftp only</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL,
                     &quot;ftp://example.com/non-existing/new.txt&quot;);
    curl_easy_setopt(curl, CURLOPT_FTP_CREATE_MISSING_DIRS,
                     CURLFTP_CREATE_DIR_RETRY);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>HISTORY</h2>
<p><b>CURLFTP_CREATE_</b>* enums became <i>long</i> types in 8.16.0, prior to this version a <i>long</i> cast was necessary when passed to <i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i>.</p> <h2>AVAILABILITY</h2>
<p>Added in curl 7.10.7</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_ftp_filemethod/">CURLOPT_FTP_FILEMETHOD</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_ftp_use_epsv/">CURLOPT_FTP_USE_EPSV</a></b>(3)</p>
