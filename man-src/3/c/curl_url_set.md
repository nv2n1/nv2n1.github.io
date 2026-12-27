---
title: "curl_url_set(3)"
name: "curl_url_set"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curl_url_set/"
description: "curl_url_set – set a URL part"
---

<p>curl_url_set – set a URL part</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLUcode curl_url_set(CURLU *url,
                       CURLUPart part,
                       const char *content,
                       unsigned int flags);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>url</i> handle to work on, passed in as the first argument, must be a handle previously created by <i>curl_url(3)</i> or <i>curl_url_dup(3)</i>.</p>
<p>This function sets or updates individual URL components, or parts, held by the URL object the handle identifies.</p>
<p>The <i>part</i> argument should identify the particular URL part (see list below) to set or change, with <i>content</i> pointing to a null-terminated string with the new contents for that URL part. The contents should be in the form and encoding they would use in a URL: URL encoded.</p>
<p>When setting a part in the URL object that was previously already set, it replaces the data that was previously stored for that part with the new <i>content</i>.</p>
<p>The caller does not have to keep <i>content</i> around after a successful call as this function copies the content.</p>
<p>Setting a part to a NULL pointer removes that part's contents from the <i>CURLU</i> handle.</p>
<p>This function has an 8 MB maximum length limit for all provided input strings. In the real world, excessively long fields in URLs cause problems even if this function accepts them.</p>
<p>When setting or updating contents of individual URL parts, <i>curl_url_set(3)</i> might accept data that would not be otherwise possible to set in the string when it gets populated as a result of a full URL parse. Beware. If done so, extracting a full URL later on from such components might render an invalid URL.</p>
<p>The <i>flags</i> argument is a bitmask with independent features.</p> <h2>PARTS</h2>
<dl> 
<dt>CURLUPART_URL</dt> 
<dd>Allows the full URL of the handle to be replaced. If the handle already is populated with a URL, the new URL can be relative to the previous. <p>When successfully setting a new URL, relative or absolute, the handle contents is replaced with the components of the newly set URL.</p> <p>Pass a pointer to a null-terminated string to the <i>url</i> parameter. The string must point to a correctly formatted &quot;RFC 3986+&quot; URL or be a NULL pointer. The URL parser only understands and parses the subset of URLS that are &quot;hierarchical&quot; and therefore contain a <i>://</i> separator - not the ones that are normally specified with only a colon separator.</p> <p>By default this API only parses URLs using schemes for protocols that are supported built-in. To make libcurl parse URLs generically even for schemes it does not know about, the <b>CURLU_NON_SUPPORT_SCHEME</b> flags bit must be set. Otherwise, this function returns <i>CURLUE_UNSUPPORTED_SCHEME</i> for URL schemes it does not recognize.</p> <p>Unless <i>CURLU_NO_AUTHORITY</i> is set, a blank hostname is not allowed in the URL.</p> <p>When a full URL is set (parsed), the hostname component is stored URL decoded.</p> <p>It is considered fine to set a blank URL (&quot;&quot;) as a redirect, but not as a normal URL. Therefore, setting a &quot;&quot; URL works fine if the handle already holds a URL, otherwise it triggers an error.</p> </dd> 
<dt>CURLUPART_SCHEME</dt> 
<dd>Scheme cannot be URL decoded on set. libcurl only accepts setting schemes up to 40 bytes long.</dd> 
<dt>CURLUPART_USER</dt> 
<dd>If only the user part is set and not the password, the URL is represented with a blank password.</dd> 
<dt>CURLUPART_PASSWORD</dt> 
<dd>If only the password part is set and not the user, the URL is represented with a blank user.</dd> 
<dt>CURLUPART_OPTIONS</dt> 
<dd>The options field is an optional field that might follow the password in the userinfo part. It is only recognized/used when parsing URLs for the following schemes: pop3, smtp and imap. This function however allows users to independently set this field.</dd> 
<dt>CURLUPART_HOST</dt> 
<dd>The hostname. If it is International Domain Name (IDN) the string must then be encoded as your locale says or UTF-8 (when WinIDN is used). If it is a bracketed IPv6 numeric address it may contain a zone id (or you can use <i>CURLUPART_ZONEID</i>). <p>Note that if you set an IPv6 address, it gets ruined and causes an error if you also set the CURLU_URLENCODE flag.</p> <p>Unless <i>CURLU_NO_AUTHORITY</i> is set, a blank hostname is not allowed to set.</p> </dd> 
<dt>CURLUPART_ZONEID</dt> 
<dd>If the hostname is a numeric IPv6 address, this field can also be set.</dd> 
<dt>CURLUPART_PORT</dt> 
<dd>The port number cannot be URL encoded on set. The given port number is provided as a string and the decimal number in it must be between 0 and 65535. Anything else returns an error.</dd> 
<dt>CURLUPART_PATH</dt> 
<dd>If a path is set in the URL without a leading slash, a slash is prepended automatically.</dd> 
<dt>CURLUPART_QUERY</dt> 
<dd>The query part gets spaces converted to pluses when asked to URL encode on set with the <i>CURLU_URLENCODE</i> bit. <p>If used together with the <i>CURLU_APPENDQUERY</i> bit, the provided part is appended on the end of the existing query.</p> <p>The question mark in the URL is not part of the actual query contents.</p> </dd> 
<dt>CURLUPART_FRAGMENT</dt> 
<dd>The hash sign in the URL is not part of the actual fragment contents.</dd>
</dl> <h2>FLAGS</h2>
<p>The flags argument is zero, one or more bits set in a bitmask.</p>
<dl> 
<dt>CURLU_APPENDQUERY</dt> 
<dd>Can be used when setting the <i>CURLUPART_QUERY</i> component. The provided new part is then appended at the end of the existing query - and if the previous part did not end with an ampersand (&amp;), an ampersand gets inserted before the new appended part. <p>When <i>CURLU_APPENDQUERY</i> is used together with <i>CURLU_URLENCODE</i>, the first '=' symbol is not URL encoded.</p> </dd> 
<dt>CURLU_NON_SUPPORT_SCHEME</dt> 
<dd>If set, allows <i>curl_url_set(3)</i> to set a non-supported scheme. It then of course cannot know if the provided scheme is a valid one or not.</dd> 
<dt>CURLU_URLENCODE</dt> 
<dd>When set, <i>curl_url_set(3)</i> URL encodes the part on entry, except for <b>scheme</b>, <b>port</b> and <b>URL</b>. <p>When setting the path component with URL encoding enabled, the following characters are left as-is if present:</p>  <pre>! $ &amp; ' ( ) { } [ ] * + , ; = : @</pre> <p>The query part gets space-to-plus converted before the URL conversion is applied.</p> <p>This URL encoding is charset unaware and converts the input in a byte-by-byte manner.</p> </dd> 
<dt>CURLU_DEFAULT_SCHEME</dt> 
<dd>If set, allows the URL to be set without a scheme and then sets that to the default scheme: HTTPS. Overrides the <i>CURLU_GUESS_SCHEME</i> option if both are set.</dd> 
<dt>CURLU_GUESS_SCHEME</dt> 
<dd>If set, allows the URL to be set without a scheme and it instead &quot;guesses&quot; which scheme that was intended based on the hostname. If the outermost subdomain name matches DICT, FTP, IMAP, LDAP, POP3 or SMTP then that scheme is used, otherwise it picks HTTP. Conflicts with the <i>CURLU_DEFAULT_SCHEME</i> option which takes precedence if both are set. <p>If guessing is not allowed and there is no default scheme set, trying to parse a URL without a scheme returns error.</p> <p>If the scheme ends up set as a result of guessing, i.e. it is not actually present in the parsed URL, it can later be figured out by using the <b>CURLU_NO_GUESS_SCHEME</b> flag when subsequently getting the URL or the scheme with <i>curl_url_get(3)</i>.</p> </dd> 
<dt>CURLU_NO_AUTHORITY</dt> 
<dd>If set, skips authority checks. The RFC allows individual schemes to omit the host part (normally the only mandatory part of the authority), but libcurl cannot know whether this is permitted for custom schemes. Specifying the flag permits empty authority sections, similar to how file scheme is handled.</dd> 
<dt>CURLU_PATH_AS_IS</dt> 
<dd>When set for <b>CURLUPART_URL</b>, this skips the normalization of the path. That is the procedure where libcurl otherwise removes sequences of dot-slash and dot-dot etc. The same option used for transfers is called <i>CURLOPT_PATH_AS_IS(3)</i>.</dd> 
<dt>CURLU_ALLOW_SPACE</dt> 
<dd>If set, the URL parser allows space (ASCII 32) where possible. The URL syntax does normally not allow spaces anywhere, but they should be encoded as %20 or '+'. When spaces are allowed, they are still not allowed in the scheme. When space is used and allowed in a URL, it is stored as-is unless <i>CURLU_URLENCODE</i> is also set, which then makes libcurl URL encode the space before stored. This affects how the URL is constructed when <i>curl_url_get(3)</i> is subsequently used to extract the full URL or individual parts. (Added in 7.78.0)</dd> 
<dt>CURLU_DISALLOW_USER</dt> 
<dd>If set, the URL parser does not accept embedded credentials for the <b>CURLUPART_URL</b>, and instead returns <b>CURLUE_USER_NOT_ALLOWED</b> for such URLs.</dd>
</dl> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURLUcode rc;
  CURLU *url = curl_url();
  rc = curl_url_set(url, CURLUPART_URL, &quot;https://example.com&quot;, 0);
  if(!rc) {
    /* change it to an FTP URL */
    rc = curl_url_set(url, CURLUPART_SCHEME, &quot;ftp&quot;, 0);
  }
  curl_url_cleanup(url);
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.62.0</p> <h2>RETURN VALUE</h2>
<p>Returns a <i>CURLUcode</i> error value, which is CURLUE_OK (0) if everything went fine. See the <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i> man page for the full list with descriptions.</p>
<p>The input string passed to <i>curl_url_set(3)</i> must be shorter than eight million bytes. Otherwise this function returns <b>CURLUE_MALFORMED_INPUT</b>.</p>
<p>If this function returns an error, no URL part is set.</p> <h2>SEE ALSO</h2>
<p><b>CURLOPT_CURLU</b>(3), <b>curl_url</b>(3), <b>curl_url_cleanup</b>(3), <b>curl_url_dup</b>(3), <b>curl_url_get</b>(3), <b>curl_url_strerror</b>(3)</p>
