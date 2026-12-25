---
title: "curlopt_netrc(3)"
name: "curlopt_netrc"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_netrc/"
description: "curlopt_netrc – enable use of .netrc"
---

<p>CURLOPT_NETRC – enable use of .netrc</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_NETRC, long level);</code></pre><h2>DESCRIPTION</h2>
<p>This parameter controls the preference <i>level</i> of libcurl between using usernames and passwords from your <i>~/.netrc</i> file, relative to usernames and passwords in the URL supplied with <i><a href="/docs/linux/man/3-curlopt_url/">CURLOPT_URL</a>(3)</i>. If the <i>NETRC</i> environment variable is set, that filename is used as the netrc file. (Added in 8.16.0)</p>
<p>On Windows, libcurl primarily checks for <i>.netrc</i> in <i>%HOME%</i>. If <i>%HOME%</i> is not set on Windows, libcurl falls back to <i>%USERPROFILE%</i>. If the file does not exist, it falls back to check if there is instead a file named <i>_netrc</i> - using an underscore instead of period.</p>
<p>You can also tell libcurl a different filename to use with <i><a href="/docs/linux/man/3-curlopt_netrc_file/">CURLOPT_NETRC_FILE</a>(3)</i>.</p>
<p>libcurl uses a username (and supplied or prompted password) supplied with <i><a href="/docs/linux/man/3-curlopt_userpwd/">CURLOPT_USERPWD</a>(3)</i> or <i><a href="/docs/linux/man/3-curlopt_username/">CURLOPT_USERNAME</a>(3)</i> in preference to any of the options controlled by this parameter.</p>
<p>Only machine name, username and password are taken into account (init macros and similar things are not supported).</p>
<p>The netrc file provides credentials for a hostname independent of which protocol and port number that are used.</p>
<p>When providing a username in the URL and a <i>.netrc</i> file, libcurl looks for and uses the password for that specific user for the given host if such an entry appears in the file before a &quot;generic&quot; <i>machine</i> entry without <i>login</i> specified.</p>
<p>libcurl does not verify that the file has the correct properties set (as the standard Unix ftp client does). It should only be readable by user.</p>
<p><i>level</i> is a long that should be set to one of the values described below.</p>
<dl> 
<dt>CURL_NETRC_IGNORED (0)</dt> 
<dd>libcurl ignores the <i>.netrc</i> file. This is the default.</dd> 
<dt>CURL_NETRC_OPTIONAL (1)</dt> 
<dd>The use of the <i>.netrc</i> file is optional, and information in the URL is to be preferred. The file is scanned for the host and username (to find the password only) or for the host only, to find the first username and password after that <i>machine</i>, which ever information is not specified.</dd> 
<dt>CURL_NETRC_REQUIRED (2)</dt> 
<dd>The use of the <i>.netrc</i> file is required, and any credential information present in the URL is ignored. The file is scanned for the host and username (to find the password only) or for the host only, to find the first username and password after that <i>machine</i>, which ever information is not specified.</dd>
</dl> <h2>FILE FORMAT</h2>
<p>The <b>.netrc</b> file format is simple: you specify lines with a machine name and follow the login and password that are associated with that machine.</p>
<p>Each field is provided as a sequence of letters that ends with a space or newline. Starting in 7.84.0, libcurl also supports quoted strings. They start and end with double quotes and support the escaped special letters &quot;, n, r, and t. Quoted strings are the only way a space character can be used in a username or password.</p>
<dl> 
<dt>machine &lt;name&gt;</dt> 
<dd>Provides credentials for a host called <b>name</b>. libcurl searches the .netrc file for a machine token that matches the hostname specified in the URL. Once a match is made, the subsequent tokens are processed, stopping when the end of file is reached or another &quot;machine&quot; is encountered.</dd> 
<dt>default</dt> 
<dd>This is the same as machine name except that default matches any name. There can be only one default token, and it must be after all machine tokens. To provide a default anonymous login for hosts that are not otherwise matched, add a line similar to this in the end:  <pre>default login anonymous password user@domain</pre> </dd> 
<dt>login &lt;name&gt;</dt> 
<dd>The username string for the remote machine.</dd> 
<dt>password &lt;secret&gt;</dt> 
<dd>Supply a password. If this token is present, curl supplies the specified string if the remote server requires a password as part of the login process. Note that if this token is present in the .netrc file you really should make sure the file is not readable by anyone besides the user.</dd> 
<dt>macdef &lt;name&gt;</dt> 
<dd>Define a macro. This feature is not supported by libcurl. In order for the rest of the .netrc to still work fine, libcurl properly skips every definition done with &quot;macdef&quot; that it finds.</dd>
</dl> <h2>DEFAULT</h2>
<p>CURL_NETRC_IGNORED</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;ftp://example.com/&quot;);
    curl_easy_setopt(curl, CURLOPT_NETRC, CURL_NETRC_OPTIONAL);
    result = curl_easy_perform(curl);
  }
}</pre> <h2>HISTORY</h2>
<p><b>CURL_NETRC_</b>* enums became <i>long</i> types in 8.13.0, prior to this version a <i>long</i> cast was necessary when passed to <i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i>.</p> <h2>AVAILABILITY</h2>
<p>Added in curl 7.1</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_netrc_file/">CURLOPT_NETRC_FILE</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_username/">CURLOPT_USERNAME</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_userpwd/">CURLOPT_USERPWD</a></b>(3)</p>
