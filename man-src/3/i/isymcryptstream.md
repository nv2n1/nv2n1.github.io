---
title: "isymcryptstream(3)"
name: "isymcryptstream"
section: "3"
letter: "i"
url: "/docs/linux/man/3-isymcryptstream/"
description: "FBB::ISymCryptStream – Istream performing symmetric en/decryption"
---

<p>FBB::ISymCryptStream – Istream performing symmetric en/decryption</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bobcat/isymcryptstream&gt;
Linking option: -lbobcat -lcrypto</code></pre><h2>DESCRIPTION</h2>
<p><b>FBB::ISymCryptStream</b> objects can be used to encrypt or decrypt information that is available on separate <i>std::istream</i> streams.</p>
<p>The class <i>ISymCryptStream</i> is a class template, using a <i>FBB::CryptType</i> template non-type parameter. Objects of the class <i>FBB::ISymCryptStream&lt;FBB::ENCRYPT&gt;</i> encrypt the information they receive, objects of the class <i>FBB::ISymCryptStream&lt;FBB::DECRYPT&gt;</i> decrypt the information they receive.</p>
<p>All symmetric encryption methods defined by the OpenSSL library that can be selected by name may be used to en/decrypt information. To select a particular encryption method an identifier is passed to the constructor. E.g., <i>&quot;aes-256-gcm&quot;</i>. For an overview of the currently supported cipher algorithms issue the command</p>
<pre>    openssl list -cipher-algorithms
        </pre>

<p><i>ISymCryptStream</i> objects read the information to en/decrypt from <i>std::istream</i> objects, which are at construction-time specified as <i>istream</i> references or by filename. The characters that are thereupon extracted or read from <i>ISymCryptStream</i> objects are en/decrypted, and could, e.g., be written to some output stream.</p> <h2>NAMESPACE</h2>
<p><b>FBB</b> <br/> All constructors, members, operators and manipulators, mentioned in this man-page, are defined in the namespace <b>FBB</b>.</p> <h2>INHERITS FROM</h2>
<p><b>FBB::ISymCryptStreambuf</b> (private), <br/> <b>std::istream</b></p> <h2>CONSTRUCTORS</h2>
<dl> 
<dt>o</dt> 
<dd><b>ISymCryptStream&lt;CryptType&gt;(std::istream &amp;inStream,</b> <b>std::string const &amp;cipherName,</b> <b>std::string const &amp;key,</b> <b>std::string const &amp;iv,</b> <b>size_t inBufSize = 100)</b>: <br/> This constructor defines a <i>std::istream</i> object encrypting or decrypting the characters which are read from <i>inStream</i>.</dd> 
 
<dd>- <i>ISymCryptStream&lt;FBB::ENCRYPT&gt;</i> objects perform encryption; <br/> <i>ISymCryptStream&lt;FBB::DECRYPT&gt;</i> objects perform decryption;</dd> 
 
<dd>- <i>ISymCryptStream&lt;CryptType&gt;</i> objects receive the characters to encrypt or decrypt from <i>inStream</i>; <br/> - The encryption method to use is specified by the <i>cipherName</i> parameter. E.g., <i>&quot;AES-256-GCM&quot;</i>; <br/> - The symmetric key to use is specified by the <i>key</i> parameter; <br/> - The initialization vector is specified by the <i>iv</i> parameter; <br/> - The <i>FBB::ISymCryptStreambuf</i> internally used buffer will hold <i>inBufSize</i> characters. The default value is the smallest value that is used. When specifying a smaller <i>bufSize</i> value than the default value then the default value is used;  </dd> 
<dt>o</dt> 
<dd><b>ISymCryptStream&lt;CryptType&gt;(std::string const &amp;inStreamName,</b> <b>std::string const &amp;cipherName,</b> <b>std::string const &amp;key,</b> <b>std::string const &amp;iv,</b> <b>size_t inBufSize = 100)</b>: <br/> Same constructor as the previous one, but this constructor’s first parameter specifies the name of the file containing the characters to encrypt or decrypt.  </dd>
</dl>
<p>If the construction fails an exception is thrown, mentioning the openssl function that failed to complete (see also <i>errorMsg</i> below).</p>
<p>The move constructor is available, the copy constructor and assignment operators are not available,</p> <h2>INHERITED MEMBERS</h2>
<p>Since the class is publicly derived from <b>std::istream</b>, all <i>std::istream</i> members can be used.</p> <h2>MEMBER FUNCTIONS</h2>
<dl> 
<dt>o</dt> 
<dd><b>static std::string errorMsg()</b>: <br/> If an openssl function fails an exception is thrown mentioning the name of the failing function. In those cases the function <i>errorMsg</i> can be called returning a <i>std::string</i> containing the openssl error code (returned by <i>ERR_get_error</i>) and its textual representation (returned by <i>ERR_error_string</i>). If the reported error code is zero, then in fact no error has occurred and the exception was spuriously reported;</dd> 
<dt>o</dt> 
<dd><b>static size_t keyLength(std::string const &amp;cipherName)</b>: <br/> returns the minimum key length required for cipher <i>cipherName</i>;</dd> 
<dt>o</dt> 
<dd><b>static size_t ivLength(std::sting const &amp;cipherName)</b>: <br/> returns the minimum length of the initialization vector that is required for cipher <i>cipherName</i>.  </dd>
</dl>
<p>The latter two functions throw exceptions if <i>cipherName</i> does not contain the name of a supported cipher algorithm.</p> <h2>EXAMPLE</h2>
<pre>#include &lt;iostream&gt;
#include &lt;fstream&gt;
#include &lt;string&gt;
#include &lt;bobcat/isymcryptstream&gt;
#include &lt;bobcat/isymcryptstreambuf&gt;
using namespace std;
using namespace FBB;
int main(int argc, char **argv)
try
{
    if (argc == 1)
    {
        cout &lt;&lt; &quot;arg[1]: e - encrypt, d - decrypt,\n&quot;
                &quot;arg[2]: file to process, arg[3]: processed file\n&quot;;
        return 0;
    }
    string key = &quot;0123456789abcdef0123456789abcdef&quot;;
    string iv = &quot; 0123456789ab&quot; &quot;456&quot;;
    char cipherName[] =
        &quot;AES-256-GCM&quot;
        //&quot;AES-256-CBC&quot;
    ;
    ifstream in = Exception::factory&lt;ifstream&gt;(argv[2]);
    ofstream out{ argv[3] };
    ISymCryptStreambuf&lt;ENCRYPT&gt; encbuf{ in, cipherName, key, iv, 100 };
    if (*argv[1] == ’e’)
    {
        ISymCryptStream&lt;ENCRYPT&gt; enc{ in, cipherName, key, iv, 100 };
            // comment out the previous line and uncomment the next
            // to use the constructor expecting a string as 1st arg:
//      ISymCryptStream&lt;ENCRYPT&gt; enc{ argv[2], cipherName, key, 
//                                    iv, 100};
        out &lt;&lt; enc.rdbuf();
    }
    else
    {
        ISymCryptStream&lt;DECRYPT&gt; decrypt{ in, cipherName, key, iv, 100 };
            // comment out the previous line and uncomment the next
            // to use the constructor expecting a string as 1st arg:
//      ISymCryptStream&lt;DECRYPT&gt; decrypt{ argv[2], cipherName, key, 
//                                        iv, 100 };
        out &lt;&lt; decrypt.rdbuf();
    }
}
catch (exception const &amp;exc)
{
    cerr &lt;&lt; exc.what() &lt;&lt; ’\n’;
}
</pre>
 <h2>FILES</h2>
<p><i>bobcat/isymcryptstream</i> - defines the class interface</p> <h2>SEE ALSO</h2>
<p><b>bobcat</b>(7), <b>isymcryptstreambuf</b>(3bobcat), <b>osymcryptstream</b>(3bobcat), <b>osymcryptstreambuf</b>(3bobcat)</p> <h2>BUGS</h2>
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
