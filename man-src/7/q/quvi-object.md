---
title: "quvi-object(7)"
name: "quvi-object"
section: "7"
letter: "q"
url: "/docs/linux/man/7-quvi-object/"
description: "quvi-object – Overview of the libquvi quvi-object"
---

<p>quvi-object – Overview of the libquvi quvi-object</p> <h2>DESCRIPTION</h2>
<p><i>quvi-object</i> is a collection of libquvi functions provided for the <b><a href="/docs/linux/man/7-libquvi-scripts/">libquvi-scripts</a></b>(7). These functions vary from HTTP functions to cryptographic functions. All of the <i>quvi-object</i> functions are implemented in C.</p>

<p><br/>
<b>Note</b></p><p>The <i>quvi-object</i> should not be confused with the <b><a href="/docs/linux/man/7-quvi-modules/">quvi-modules</a></b>(7) which are a selection of importable modules implemented in Lua. These modules are intended to be loaded (<i>require</i>) from the <b><a href="/docs/linux/man/7-libquvi-scripts/">libquvi-scripts</a></b>(7).</p>
 <h2>OPTIONS</h2>
<p>Each of the quvi-object functions may be passed a dictionary defining the additional option properties. The following options are supported by all of the functions:</p>
<p>qoo_croak_if_error=&lt;boolean&gt;</p>
<p>By default the library terminates the process if an error occurs. By setting this option to <i>false</i>, it will register the error and continues execution, leaving the error handling for the script to determine. See also &quot;RETURN VALUES&quot;.</p>
<p>The <i>qoo</i> prefix is short for <i>quvi object option</i>. The functions will ignore any unknown options, e.g. the crypto functions would ignore the HTTP options.</p>

<p><br/>
<b>Note</b></p><p>The options have been defined in the <i>quvi/const</i> of the <b><a href="/docs/linux/man/7-quvi-modules/">quvi-modules</a></b>(7)</p>
 <h3>Crypto</h3>
<p>These options are specific to the quvi.crypto.* functions of the quvi-object.</p>
<p>qoo_crypto_algorithm=&lt;value&gt;</p>
<p>Specifies the algorithm that should be used. The <i>value</i> is expected to be a string, e.g. <i>sha1</i> or <i>aes256</i>.</p>
<p>qoo_crypto_cipher_flags=&lt;value&gt;</p>
<p>Specifies the cipher flags (bit OR’d, see <b><a href="/docs/linux/man/7-quvi-modules-3rdparty/">quvi-modules-3rdparty</a></b>(7) for <i>bit operations</i>) to be used with the cipher. These values are identical to those defined by libgcrypt. See the <i>quvi/const</i> of the <b><a href="/docs/linux/man/7-quvi-modules/">quvi-modules</a></b>(7) for a complete list of the available cipher flags.</p>
<p>qoo_crypto_cipher_mode=&lt;value&gt;</p>
<p>Specifies the cipher mode to be used. These are identical to the values defined by libgcrypt. See the <i>quvi/const</i> of the <b><a href="/docs/linux/man/7-quvi-modules/">quvi-modules</a></b>(7) for a complete list of the available cipher modes.</p>
<p>qoo_crypto_cipher_key=&lt;value&gt;</p>
<p>Used to specify the cipher key. It should be noted that the <i>key</i> is expected to be passed in hexadecimal form. See <i>quvi/hex</i> of the <b><a href="/docs/linux/man/7-quvi-modules/">quvi-modules</a></b>(7) for the conversion functions.</p><p>NOTE: The key derivation is left for the script to do</p>
<p>NOTE: The key is not a pass{word,phrase}</p>
<p>See also: http://www.di-mgt.com.au/cryptokeys.html#passwordpassphraseandkey</p> <h3>HTTP</h3>
<p>These options are specific to the quvi.http.* functions of the quvi-object.</p>
<p>qoo_fetch_from_charset=&lt;charset&gt;</p>
<p>Instructs the library to convert from this charset to UTF-8. Using this option may be required with the websites that use a specific (non-UTF8) encoding.</p><p>The purpose of this option is to make sure that the data is encoded to unicode (UTF-8) before any of it is parsed and returned to the application using libquvi.</p>
<p>By default, libquvi converts the data which is in the encoding used for the strings by the C runtime in the current locale into UTF-8. IF this fails, and the <i>from charset</i> option is set, the library will then try to convert to UTF-8 using the <i>from charset</i> value.</p> <p>qoo_http_cookie_mode=&lt;value&gt;</p>
<p>Modify the cookie settings for the libcurl session handle. This feature wraps the cookie features provided by <b>libcurl_easy_setopt</b>(3). See the <i>quvi/const</i> of the <b><a href="/docs/linux/man/7-quvi-modules/">quvi-modules</a></b>(7) for a complete list of the available cookie modes.</p><p>See also <b><a href="/docs/linux/man/3-libcurl-tutorial/">libcurl-tutorial</a></b>(3) which covers the use of cookies with the library in greater detail.</p> <h2>RETURN VALUES</h2>
<p>Each quvi-object function will return a dictionary containing the following values:</p>
<p>error_message</p>
<p>The error message, or an empty value.</p>
<p>quvi_code</p>
<p>The code returned by the library. See also <i>quvi/const</i> of <b><a href="/docs/linux/man/7-quvi-modules/">quvi-modules</a></b>(7).</p>
<p>Refer to the function documentation for the information about the additional values returned in the dictionary.</p> <h2>FUNCTIONS</h2> <h3>Base64</h3>
<p>quvi.base64.encode(&lt;plaintext&gt;[,qoo])</p>
<p>Encode the <i>plaintext</i> to base64 format. The <i>plaintext</i> is expected to be passed in hexadecimal form. See <i>quvi/hex</i> of the <b><a href="/docs/linux/man/7-quvi-modules/">quvi-modules</a></b>(7) for the conversion functions.</p><p>The second argument (<i>qoo</i>) is expected to be a dictionary of additional <i>quvi object options</i>, if defined at all.</p>
<p>The function will return the <i>base64</i> value in the dictionary.</p> <p>quvi.base64.decode(&lt;base64&gt;)</p>
<p>Decode the <i>base64</i> value to plaintext.</p><p>The function will return the <i>plaintext</i> value in the dictionary. The value is returned in hexadecimal form.</p> <h3>Crypto</h3>
<p>The crypto facility of the quvi-object wraps the libgcrypt symmetric cryptography and the hash (message digest) functions.</p>

<p><br/>
<b>Note</b></p><p>The availability of the algorithms is determined by libgcrypt, and how it was built</p>
 <p>quvi.crypto.encrypt(&lt;plaintext&gt;, &lt;qoo&gt;)</p>
<p>Encrypt the <i>plaintext</i>. The <i>plaintext</i> is expected to be passed in hexadecimal form. See <i>quvi/hex</i> of the <b><a href="/docs/linux/man/7-quvi-modules/">quvi-modules</a></b>(7) for the conversion functions.</p><p>The second argument (<i>qoo</i>) is expected to be a dictionary containing the cipher options.</p>
<p>The function will return the <i>ciphertext</i> value in the dictionary. The value is returned in hexadecimal form.</p> <p>quvi.crypto.decrypt(&lt;ciphertext&gt;, &lt;qoo&gt;)</p>
<p>Decrypt the <i>ciphertext</i>. The <i>ciphertext</i> is expected to be passed in hexadecimal form. See <i>quvi/hex</i> of the <b><a href="/docs/linux/man/7-quvi-modules/">quvi-modules</a></b>(7) for the conversion functions.</p><p>The second argument (<i>qoo</i>) is expected to be a dictionary containing the cipher options.</p>
<p>The function will return the <i>plaintext</i> value in the dictionary. This value is returned in hexadecimal form.</p> <p>quvi.crypto.hash(&lt;value&gt;, &lt;qoo&gt;)</p>
<p>Generate a hash from the <i>value</i>. The <i>value</i> is expected to be passed in hexadecimal format. See <i>quvi/hex</i> of the <b><a href="/docs/linux/man/7-quvi-modules/">quvi-modules</a></b>(7) for the conversion functions.</p><p>The second argument (<i>qoo</i>) is expected to be a dictionary containing the hash options, e.g. the algorithm that should be used.</p>
<p>The function will return the <i>digest</i> value in the dictionary. The value is returned in hexadecimal form.</p> <h3>HTTP</h3>
<p>The HTTP functions will return <i>response_code</i> along the other &quot;RETURN VALUES&quot;, and the values specific to the HTTP function.</p>
<p>quvi.http.cookie(&lt;VALUE&gt;,&lt;qoo&gt;)</p>
<p>Modify the libcurl session handle cookie settings that libquvi currently uses.</p><p>The second argument (<i>qoo</i>) is expected to be a dictionary containing the cookie options, e.g. the cookie mode that should be used.</p>
<p>The complete list of the available cookie modes can be found in the <i>quvi/const</i> module of the <b><a href="/docs/linux/man/7-quvi-modules/">quvi-modules</a></b>(7). The mode names are named after their equivalent CURLOPT_COOKIE{SESSION,FILE,LIST,JAR} variable names. For a description of each option, see <b>libcurl_easy_setopt</b>(3).</p>
<p>This function will not return any additional values in the dictionary.</p> 
<p><br/>
<b>Note</b></p><p>libquvi will ignore any calls to quvi.http.cookie unless QUVI_OPTION_ALLOW_COOKIES is QUVI_TRUE</p>
 
<p><br/>
<b>Note</b></p><p>libcurl will parse the received cookies and use them in the subsequent HTTP requests only if libquvi QUVI_OPTION_ALLOW_COOKIES is QUVI_TRUE</p>
 <p>quvi.http.fetch(&lt;URL&gt;[,qoo])</p>
<p>Fetch an URL over an HTTP connection.</p><p>The second argument (<i>qoo</i>) is expected to be a dictionary of additional <i>quvi object options</i>, if defined at all.</p>
<p>The function will return the <i>data</i> value among the values in the returned dictionary.</p> <p>quvi.http.header(&lt;VALUE&gt;[,qoo])</p>
<p>Add, remove or replace internally used libcurl HTTP headers.</p><p>The second argument (<i>qoo</i>) is expected to be a dictionary of additional <i>quvi object options</i>, if defined at all.</p>
<p>This function essentially wraps CURLOPT_HTTPHEADER, and will not return any additional values in the dictionary. See <b><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a></b>(3) for the full description of CURLOPT_HTTPHEADER.</p> 
<p><br/>
<b>Note</b></p><p>To clear the custom headers, pass &quot;&quot; as the VALUE; the custom headers are also cleared automatically when a support script function <i>parse</i> is called</p>
 <p>quvi.http.metainfo(&lt;URL&gt;[,qoo])</p>
<p>Query the HTTP metainfo for the URL.</p><p>The second argument (<i>qoo</i>) is expected to be a dictionary of additional <i>quvi object options</i>, if defined at all.</p>
<p>The function will return the <i>content_length</i> and the <i>content_type</i> values among the values in the returned dictionary.</p> <p>quvi.http.resolve(&lt;URL&gt;[,qoo])</p>
<p>Resolve an URL redirection.</p><p>The second argument (<i>qoo</i>) is expected to be a dictionary of additional <i>quvi object options</i>, if defined at all.</p>
<p>The function will return the <i>resolved_url</i> among the values in the returned dictionary. If the URL did not redirect to another location, the value of the <i>resolved_url</i> is left empty.</p> <h2>EXAMPLES</h2> <h3>Base64</h3>
<p>•Base64 encode a string:</p> <pre>local H = require 'quvi/hex'
local s = H.to_hex('foo') -- Pass in hexadecimal form
local r = quvi.base64.encode(s)
print(r.base64)</pre> 
<p>•Reverse the process:</p> <pre>local r = quvi.base64.decode(r.base64)
local s = H.to_str(r.plaintext)</pre> <h3>Crypto</h3>
<p>•Encrypt plaintext:</p> <pre>local plaintext = 'f34481ec3cc627bacd5dc3fb08f273e6'
local key = '00000000000000000000000000000000'
local C = require 'quvi/const'
local o = {
  [C.qoo_crypto_cipher_mode] = C.qoco_cipher_mode_cbc,
  [C.qoo_crypto_algorithm] = 'aes',
  [C.qoo_crypto_cipher_key = key
}
local r = quvi.crypto.encrypt(plaintext, o)
print(r.ciphertext)</pre> 
<p>•Reverse the process:</p> <pre>local r = quvi.crypto.decrypt(r.ciphertext, o)
print(r.plaintext)</pre> 
<p>•Generate a hash (message digest):</p> <pre>local H = require 'quvi/hex'
local s = H.to_hex('foo') -- Pass in hexadecimal form
local C = require 'quvi/const'
local o = { [C.qoo_crypto_algorithm] = 'sha1' }
local r = quvi.crypto.hash(s, o)
print(r.digest)</pre> 
<p>•Same as above, but use the shorthand function:</p> <pre>local A = require 'quvi/hash'
local r = A.sha1sum('foo')
print(r)</pre> <h3>HTTP</h3>
<p>•Dump the cookies in the memory to stdout:</p> <pre>local C = require 'quvi/const'
local o = { [C.qoo_http_cookie_mode] = C.qohco_mode_jar }
local r = quvi.http.cookie('-', o)</pre> 
<p>•Identical to the above but use the wrapper module:</p> <pre>local K = require 'quvi/http/cookie'
local r = K.jar('-')</pre> 
<p>•Fetch an URL:</p> <pre>local r = quvi.http.fetch('http://example.com')</pre> <p>r.data would now hold the contents. If an error occurred, e.g. connection failed, the library would exit the process with an error.</p> 
<p>•Same as above, but handle the error in the script:</p> <pre>local C = require 'quvi/const'
local o = { [C.qoo_croak_if_error] = false }
local r = quvi.http.fetch('http://example.com', o)
if r.quvi_code ~= C.qerr_ok then
  local s =
    string.format('quvi.http.fetch: %s (libquvi=%d, http/%d)',
                  r.error_message, r.quvi_code, r.response_code)
  error(s)
end</pre> <p>By setting qoo_croak_if_error to <i>false</i>, we tell the library to only register that an error occurred and return the control to the script. Handling of the error is then left for the script to do.</p>

<p><br/>
<b>Note</b>
<br/>
Typically, the scripts would not need to handle the error</p> 
<p>•Force conversion from ISO-8859-1 to UTF-8:</p> <pre>local C = require 'quvi/const'
local o = { [C.qoo_fetch_from_charset] = 'ISO-8859-1' }
local r = quvi.http.fetch('http://example.com', o)</pre> 
<p>•Override user-agent header in the HTTP request:</p> <pre>local r = quvi.http.header('User-Agent: foo/1.0')
r = quvi.http.fetch(...)</pre> 
<p>•Disable an internal header in the HTTP request:</p> <pre>local r = quvi.http.header('Accept:')
r = quvi.http.fetch(...)</pre> 
<p>•Send a cookie in the HTTP request:</p> <pre>local r = quvi.http.header('Cookie: foo=1')
r = quvi.http.fetch(...)</pre> 
<p>•Query metainfo for an URL:</p> <pre>local r = quvi.http.metainfo('http://is.gd/SKyg8m')
print(r.content_length, r.content_type)</pre> 
<p>•Resolve URL redirection:</p> <pre>local r = quvi.http.resolve('http://is.gd/SKyg8m')
if #r.resolved_url &gt;0 then
  print('new location:', r.resolved_url)
end</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-libquvi-scripts/">libquvi-scripts</a></b>(7), <b><a href="/docs/linux/man/3-libquvi/">libquvi</a></b>(3), <b><a href="/docs/linux/man/7-quvi-modules/">quvi-modules</a></b>(7), <b><a href="/docs/linux/man/7-quvi-modules-3rdparty/">quvi-modules-3rdparty</a></b>(7)</p> <h2>FURTHER RESOURCES</h2>
<p>Home</p> <p>http://quvi.sourceforge.net/</p> <p>Development code</p> <p>git://repo.or.cz/libquvi.git</p> <p>gitweb</p> <p>http://repo.or.cz/w/libquvi.git</p> <p>C API reference</p>
<p>The latest C API reference documentation may be viewed online at http://quvi.sourceforge.net/r/api/0.9/.</p>
<p>GLib</p> <p>http://developer.gnome.org/glib/stable/glib-Base64-Encoding.html</p> <p>libcurl</p> <p>http://curl.haxx.se/libcurl/c/curl_easy_setopt.html#CURLOPTUSERAGENT http://curl.haxx.se/libcurl/c/curl_easy_setopt.html#CURLOPTCOOKIE</p> <p>libgcrypt reference manual</p> <p>http://www.gnupg.org/documentation/manuals/gcrypt/</p> <h2>AUTHORS</h2>
<p>Toni Gundogdu &lt;legatvs@gmail.com&gt;</p>
<p>Author.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to the quvi-devel mailing list &lt;quvi-devel@lists.sourceforge.net&gt; where the development and the maintenance is primarily done. You do not have to be subscribed to the list to send a message there.</p> <h2>LICENSE</h2>
<p>libquvi is Free Software licensed under the GNU Affero GPLv3+</p> <h2>LIBQUVI</h2>
<p>Part of the <b><a href="/docs/linux/man/3-libquvi/">libquvi</a></b>(3) suite</p>
