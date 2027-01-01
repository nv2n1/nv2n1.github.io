---
title: "osymcryptstream(3)"
name: "osymcryptstream"
section: "3"
letter: "o"
url: "/docs/linux/man/3-osymcryptstream/"
description: "FBB::OSymCryptStream – std::ostream performing symmetric en/decryption"
---

<p>FBB::OSymCryptStream – std::ostream performing symmetric en/decryption</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bobcat/osymcryptstream&gt;
Linking option: -lbobcat -lcrypto</code></pre><h2>DESCRIPTION</h2>
<p><b>FBB::OSymCryptStream</b> objects can be used to encrypt or decrypt information, that is available on separate <i>std::istream</i> streams.</p>
<p>The class <i>OSymCryptStream</i> is a class template, using a <i>FBB::CryptType</i> template non-type parameter. Objects of the class <i>FBB::OSymCryptStream&lt;FBB::ENCRYPT&gt;</i> encrypt the information they receive, objects of the class <i>FBB::OSymCryptStream&lt;FBB::DECRYPT&gt;</i> decrypt the information they receive.</p>
<p>All symmetric encryption methods defined by the OpenSSL library that can be selected by name may be used to en/decrypt information. To select a particular encryption method an identifier is passed to the constructor. E.g., <i>&quot;aes-256-gcm&quot;</i>. For the currently supported cipher algorithms issue the command</p>
<pre>    openssl list -cipher-algorithms
        </pre>

<p><i>OSymCryptStream</i> objects read the information to en/decrypt from an external source (e.g., from <i>std::istream</i> objects). The characters that are encrypted or decrypted by <i>OSymCryptStream</i> objects are written to <i>std::ostream</i> objects which are at construction-time specified as <i>ostream</i> references or by filename.</p> <h2>NAMESPACE</h2>
<p><b>FBB</b> <br/> All constructors, members, operators and manipulators, mentioned in this man-page, are defined in the namespace <b>FBB</b>.</p> <h2>INHERITS FROM</h2>
<p><b>FBB::OSymCryptStreambuf</b> (private), <br/> <b>std::istream</b></p> <h2>CONSTRUCTORS</h2>
<dl> 
<dt>o</dt> 
<dd><b>OSymCryptStream&lt;CryptType&gt;(std::ostream &amp;outStream,</b> <b>std::string const &amp;cipherName,</b> <b>std::string const &amp;key,</b> <b>std::string const &amp;iv,</b> <b>size_t inBufSize = 100)</b>: <br/> This constructor defines a <i>std::streambuf</i> encrypting or decrypting the characters it receives.</dd> 
 
<dd>- <i>OSymCryptStream&lt;FBB::ENCRYPT&gt;</i> objects perform encryption; <br/> <i>OSymCryptStream&lt;FBB::DECRYPT&gt;</i> objects perform decryption;</dd> 
 
<dd>- <i>OSymCryptStream&lt;CryptType&gt;</i> objects write the encrypted or decrypted characters to <i>outStream</i>; <br/> - The encryption method to use is specified by the <i>cipherName</i> parameter. E.g., <i>&quot;AES-256-GCM&quot;</i>; <br/> - The symmetric key to use is specified by the <i>key</i> parameter; <br/> - The initialization vector is specified by the <i>iv</i> parameter; <br/> - The <i>FBB::OSymCryptStreambuf</i> internally used buffer will hold <i>inBufSize</i> characters. The default value is the smallest value that is used. When specifying a smaller <i>bufSize</i> value the default value is used;  </dd> 
<dt>o</dt> 
<dd><b>OSymCryptStream&lt;CryptType&gt;(std::string const &amp;outStreamName,</b> <b>std::string const &amp;cipherName,</b> <b>std::string const &amp;key,</b> <b>std::string const &amp;iv,</b> <b>size_t inBufSize = 100)</b>: <br/> Same constructor as the previous one, but this constructor’s first parameter specifies the name of the file to receive the encrypted or decrypted characters.  </dd>
</dl>
<p>If the construction fails an exception is thrown, mentioning the openssl function that failed to complete (see also <i>errorMsg</i> below).</p>
<p>The move constructor is available, the copy constructor and assignment operators are not available,</p> <h2>INHERITED MEMBERS</h2>
<p>Since the class is publicly derived from <b>std::ostream</b>, all <i>std::ostream</i> members can be used.</p> <h2>MEMBER FUNCTIONS</h2>
<dl> 
<dt>o</dt> 
<dd><b>static std::string errorMsg()</b>: <br/> If an openssl function fails an exception is thrown mentioning the name of the failing function. In those cases the function <i>errorMsg</i> can be called returning a <i>std::string</i> containing the openssl error code (returned by <i>ERR_get_error</i>) and its textual representation (returned by <i>ERR_error_string</i>). If the reported error code is zero, then in fact no error has occurred and the exception was spuriously reported;</dd> 
<dt>o</dt> 
<dd><b>static size_t keyLength(std::string const &amp;cipherName)</b>: <br/> returns the minimum key length required for cipher <i>cipherName</i>;</dd> 
<dt>o</dt> 
<dd><b>static size_t ivLength(std::sting const &amp;cipherName)</b>: <br/> returns the minimum length of the initialization vector that is required for cipher <i>cipherName</i>.  </dd>
</dl>
<p>The latter two functions throw exceptions if <i>cipherName</i> does not contain the name of a supported cipher algorithm.</p> <h2>MANIPULATOR</h2>
<dl> 
<dt>o</dt> 
<dd><b>std::ostream &amp;FBB::eoi(std::ostream &amp;out)</b>: <br/> By inserting the <i>eoi</i> manipulator into an <i>OSymCryptStream</i> object insertion is considered complete. It completes the insertion of information into the <i>std::ostream</i> specified at construction time as the <i>OSymCryptStream’s</i> first argument. That way, you don’t have to wait until the <i>OSymCryptStream</i> object’s destructor flushes that stream. In the following example using the <i>eoi</i> manipulator is illustrated in the (commented out lines near line 40): <pre>    //in.seekg(0);              // when activated, this won’t
    //enc &lt;&lt; in.rdbuf();        // be processed due to ’&lt;&lt; eoi’
        </pre> Activating those lines will not result in processing the <i>in</i> stream twice.  </dd>
</dl> <h2>EXAMPLE</h2>
<pre>#include &lt;iostream&gt;
#include &lt;fstream&gt;
#include &lt;string&gt;
#include &lt;bobcat/osymcryptstream&gt;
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
    cout &lt;&lt; &quot;encryption key ? &quot;;
    cin &gt;&gt; key;
    while (key.size() &lt; 32)
        key += key;
    string iv = &quot; 0123456789ab&quot; &quot;456&quot;;
    char cipherName[] =
        &quot;AES-256-GCM&quot;
        //&quot;AES-256-CBC&quot;
    ;
    ifstream in{ argv[2] };
    ofstream out{ argv[3] };
    if (*argv[1] == ’e’)
    {
        OSymCryptStream&lt;ENCRYPT&gt; enc{ out, cipherName, key, iv, 100 };
            // comment out the above statement and uncomment the next
            // to use the constructor expecting a string as 1st arg:
//      OSymCryptStream&lt;ENCRYPT&gt; enc{ argv[3], cipherName, key, 
//                                    iv, 100 };
        enc &lt;&lt; in.rdbuf() &lt;&lt; eoi;
        //in.seekg(0);              // when activated, this won’t
        //enc &lt;&lt; in.rdbuf();        // be processed due to ’&lt;&lt; eoi’
    }
    else
    {
        OSymCryptStream&lt;DECRYPT&gt; decrypt{ out, cipherName, key, 
                                                           iv, 100 };
            // comment out the above statement and uncomment the next
            // to use the constructor expecting a string as 1st arg:
//      OSymCryptStream&lt;DECRYPT&gt; decrypt{ argv[3], cipherName, key, 
//                                        iv, 100 };
        decrypt &lt;&lt; in.rdbuf() &lt;&lt; eoi;
    }
}
catch (exception const &amp;exc)
{
    cerr &lt;&lt; exc.what() &lt;&lt; ’\n’;
}</pre>
 <h2>FILES</h2>
<p><i>bobcat/osymcryptstream</i> - defines the class interface</p> <h2>SEE ALSO</h2>
<p><b>bobcat</b>(7), <b>isymcryptstream</b>(3bobcat), <b>isymcryptstreambuf</b>(3bobcat), <b>osymcryptstreambuf</b>(3bobcat)</p> <h2>BUGS</h2>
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
