---
title: "curlopt_new_directory_perms(3)"
name: "curlopt_new_directory_perms"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_new_directory_perms/"
description: "curlopt_new_directory_perms – permissions for remotely created directories"
---

<p>CURLOPT_NEW_DIRECTORY_PERMS – permissions for remotely created directories</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_NEW_DIRECTORY_PERMS,
                          long mode);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a long as a parameter, containing the value of the permissions that is set on newly created directories on the remote server. The default value is <i>0755</i>, but any valid value can be used. The only protocols that can use this are <i>sftp://</i>, <i>scp://</i>, and <i>file://</i>.</p> <h2>DEFAULT</h2>
<p>0755</p> <h2>PROTOCOLS</h2>
<p>This functionality affects file, scp and sftp</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL,
                     &quot;sftp://upload.example.com/newdir/file.zip&quot;);
    curl_easy_setopt(curl, CURLOPT_FTP_CREATE_MISSING_DIRS, 1L);
    curl_easy_setopt(curl, CURLOPT_NEW_DIRECTORY_PERMS, 0644L);
    result = curl_easy_perform(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.16.4</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_ftp_create_missing_dirs/">CURLOPT_FTP_CREATE_MISSING_DIRS</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_new_file_perms/">CURLOPT_NEW_FILE_PERMS</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_upload/">CURLOPT_UPLOAD</a></b>(3)</p>
