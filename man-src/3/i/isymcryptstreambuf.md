---
title: "isymcryptstreambuf(3)"
name: "isymcryptstreambuf"
section: "3"
letter: "i"
url: "/docs/linux/man/3-isymcryptstreambuf/"
description: "FBB::ISymCryptStreambuf – Streambuf performing symmetric en/decryption"
---

<p>FBB::ISymCryptStreambuf – Streambuf performing symmetric en/decryption</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bobcat/isymcryptstreambuf&gt;
Linking option: -lbobcat -lcrypto</code></pre><h2>DESCRIPTION</h2>
<p><b>FBB::ISymCryptStreambuf</b> objects can be used as <i>std::streambuf</i> objects of <i>std::istream</i> objected, and encrypt or decrypt information that is made available via separate <i>std::istream</i> streams.</p>
<p>The class <i>ISymCryptStreambuf</i> is a class template, using a <i>FBB::CryptType</i> template non-type parameter. Objects of the class <i>FBB::ISymCryptStreambuf&lt;FBB::ENCRYPT&gt;</i> encrypt the information they receive, objects of the class <i>FBB::ISymCryptStreambuf&lt;FBB::DECRYPT&gt;</i> decrypt the information they receive.</p>
<p>All symmetric encryption methods defined by the OpenSSL library that can be selected by name may be used to en/decrypt information. To select a particular encryption method an identifier is passed to the constructor. E.g., <i>&quot;aes-256-gcm&quot;</i>. For an overview of the currently supported cipher algorithms issue the command</p>
<pre>    openssl list -cipher-algorithms
        </pre>

<p><i>ISymCryptStreambuf</i> objects read the information to en/decrypt from <i>std::istream</i> objects, which are at construction-time specified as <i>istream</i> references or by filename. The characters that are thereupon extracted or read from <i>ISymCryptStream</i> objects are en/decrypted, and could, e.g., be written to some output stream.</p> <h2>NAMESPACE</h2>
<p><b>FBB</b> <br/> All constructors, members, operators and manipulators, mentioned in this man-page, are defined in the namespace <b>FBB</b>.</p> <h2>INHERITS FROM</h2>
<p><b>FBB::ISymCryptBase</b> (public)</p>
<p>The class <i>FBB::ISymCryptBase</i> is an `internal use only’ class, derived from <i>std::streambuf</i>, and therefore <i>ISymCryptStreambuf</i> is a <i>std::streambuf</i> class.</p> <h2>CONSTRUCTORS</h2>
<dl> 
<dt>o</dt> 
<dd><b>ISymCryptStreambuf&lt;CryptType&gt;(std::istream &amp;inStream,</b> <b>std::string const &amp;cipherName,</b> <b>std::string const &amp;key,</b> <b>std::string const &amp;iv,</b> <b>size_t inBufSize = 100)</b>: <br/> This constructor defines a <i>std::streambuf</i> object encrypting or decrypting the characters which are read from <i>inStream</i>.</dd> 
 
<dd>- <i>ISymCryptStreambuf&lt;FBB::ENCRYPT&gt;</i> objects perform encryption; <br/> <i>ISymCryptStreambuf&lt;FBB::DECRYPT&gt;</i> objects perform decryption;</dd> 
 
<dd>- <i>ISymCryptStreambuf&lt;CryptType&gt;</i> objects receive the characters to encrypt or decrypt from <i>std::istream &amp;in</i>; <br/> - The encryption method to use is specified by the <i>cipherName</i> parameter. E.g., <i>&quot;AES-256-GCM&quot;</i>; <br/> - The symmetric key to use is specified by the <i>key</i> parameter; <br/> - The initialization vector is specified by the <i>iv</i> parameter; <br/> - The <i>FBB::ISymCryptStreambufbuf</i> internally used buffer will hold <i>inBufSize</i> characters. The default value is the smallest value that is used. When specifying a smaller <i>bufSize</i> value than the default value then the default value is used;  </dd> 
<dt>o</dt> 
<dd><b>ISymCryptStreambuf&lt;CryptType&gt;(std::string const &amp;inStreamName,</b> <b>std::string const &amp;cipherName,</b> <b>std::string const &amp;key,</b> <b>std::string const &amp;iv,</b> <b>size_t inBufSize = 100)</b>: <br/> Same constructor as the previous one, but this constructor’s first parameter specifies the name of the file containing the characters to encrypt or decrypt.  </dd>
</dl>
<p>If the construction fails an exception is thrown, mentioning the openssl function that failed to complete (see also <i>errorMsg</i> below).</p>
<p>The move constructor is available, the copy constructor and assignment operators are not available,</p> <h2>INHERITED MEMBERS</h2>
<p>Since the class is publicly derived from <b>std::istreambuf</b>, all <i>std::streambuf</i> members can can be used.</p> <h2>MEMBER FUNCTIONS</h2>
<dl> 
<dt>o</dt> 
<dd><b>static std::string errorMsg()</b>: <br/> If an openssl function fails an exception is thrown mentioning the name of the failing function. In those cases the function <i>errorMsg</i> can be called returning a <i>std::string</i> containing the openssl error code (returned by <i>ERR_get_error</i>) and its textual representation (returned by <i>ERR_error_string</i>). If the reported error code is zero, then in fact no error has occurred and the exception was spuriously reported;</dd> 
<dt>o</dt> 
<dd><b>static size_t keyLength(std::string const &amp;cipherName)</b>: <br/> returns the minimum key length required for cipher <i>cipherName</i>;</dd> 
<dt>o</dt> 
<dd><b>static size_t ivLength(std::sting const &amp;cipherName)</b>: <br/> returns the minimum length of the initialization vector that is required for cipher <i>cipherName</i>.  </dd>
</dl>
<p>The latter two functions throw exceptions if <i>cipherName</i> does not contain the name of a supported cipher algorithm.</p> <h2>EXAMPLE</h2>
<p>See the example in the <b>isymcryptstream</b>(3bobcat) man-page. Instead of defining an <i>ISymCryptStream</i> an <i>ISymCryptStreamBuf</i> can be defined, passing its address to a <i>std::istream</i> which can then be used as the <i>ISymCryptStream</i> used in the example.</p> <h2>FILES</h2>
<p><i>bobcat/isymcryptstream</i> - defines the class interface</p> <h2>SEE ALSO</h2>
<p><b>bobcat</b>(7), <b>isymcryptstream</b>(3bobcat), <b>osymcryptstream</b>(3bobcat), <b>osymcryptstreambuf</b>(3bobcat)</p> <h2>BUGS</h2>
<p>None Reported.</p> <h2>BOBCAT PROJECT FILES</h2>
<dl> 
<dt>o</dt> 
<dd><i>https://fbb-git.gitlab.io/bobcat/</i>: gitlab project page;  </dd>
</dl>
<p>Debian Bobcat project files:</p>
<dl> 
<dt>o</dt> 
<dd><i>libbobcat6</i>: debian package containing the shared library, changelog and copyright note;</dd> 
<dt>o</dt> 
<dd><i>libbobcat-dev</i>: debian package containing the static library, headers, manual pages, and developer info;  </dd>
</dl> <h2>BOBCAT</h2>
<p>Bobcat is an acronym of `Brokken’s Own Base Classes And Templates’.</p> <h2>COPYRIGHT</h2>
<p>This is free software, distributed under the terms of the GNU General Public License (GPL).</p> <h2>AUTHOR</h2>
<p>Frank B. Brokken (<b>f.b.brokken@rug.nl</b>).</p>
