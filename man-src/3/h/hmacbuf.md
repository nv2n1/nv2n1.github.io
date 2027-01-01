---
title: "hmacbuf(3)"
name: "hmacbuf"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hmacbuf/"
description: "FBB::HMacBuf – Computes HMAC Message Digests from information inserted into a std::ostream"
---

<p>FBB::HMacBuf – Computes HMAC Message Digests from information inserted into a std::ostream</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bobcat/hmacbuf&gt;
Linking option: -lbobcat -lcrypto</code></pre><h2>DESCRIPTION</h2>
<p><b>FBB::HMacBuf</b> objects are <b>std::streambuf</b> objects that can be used to initialize <i>std::ostream</i> objects with.</p>
<p>All information inserted into such a <i>std::ostream</i> is used to compute a message HMAC.</p>
<p>All the message digest and cipher algorithms defined by the OpenSSL library that can be selected by name, may be used in combination with <i>HMacBuf</i> objects.</p>
<p>For the currently supported message digest algorithms issue the command</p>
<pre>    openssl list -digest-commands
        </pre><p>For the currently supported message cipher algorithms issue the command</p><pre>    openssl list -cipher-commands
        </pre><p>The defaults used by <i>HMacBuf</i> constructors are the <i>sha256</i> digest algorithm and the <i>aes-128-cbc</i> cipher algorithm.</p><h2>NAMESPACE</h2>
<p><b>FBB</b> <br/> All constructors, members, operators and manipulators, mentioned in this man-page, are defined in the namespace <b>FBB</b>.</p> <h2>INHERITS FROM</h2>
<p><b>std::streambuf</b></p> <h2>CONSTRUCTORS</h2>
<dl> 
<dt>o</dt> 
<dd><b>HMacBuf()</b>: <br/> The default constructor defines a <i>HmacBuf</i> object. It can be used once a non-default constructed <i>HMacBuf</i> object has been move-assigned to it;</dd> 
<dt>o</dt> 
<dd><b>HMacBuf(HMacBuf &amp;&amp;tmp)</b>: <br/> The move constructor initialized a <i>HmacBuf</i> object by moving <i>tmp</i> into the current <i>HMacBuf</i> object;</dd> 
<dt>o</dt> 
<dd><b>HMacBuf(std::string const &amp;key, char const *digest, size_t bufsize)</b>: <br/> This constructor initializes the streambuf, setting it up for the message digest algorithm specified with <i>digest</i>. E.g., to use the sha256 algorithm specify <i>&quot;sha256&quot;</i>.</dd> 
 
<dd>The constructor’s first argument defines the key to be used when computing the HMAC message digest. The key’s length must be 16 characters. An exception is thrown if an empty key is specified.</dd> 
 
<dd>The <i>bufsize</i> argument specifies the size (in bytes) of the internal buffer used by <i>HMacBuf</i> to store incoming characters temporarily. A value of 1024 should be OK for all normal cases;</dd> 
<dt>o</dt> 
<dd><b>HMacBuf(std::string const &amp;key, char const *cipher = &quot;aes-128-cbc&quot;,</b> <b>char const *digest = &quot;sha256&quot;, size_t bufsize = 1024)</b>: <br/> Like the previous constructor, but this one offers defaults for the cipher and digest algorithms and buffer size. When specifying another cipher algorithm the key length must match the cipher requirement. Usually the cipher’s name contains a number (like 128), which can be divided by 8 to obtain the required key length of fixed-key length ciphers.  </dd>
</dl> <h2>OVERLOADED OPERATOR</h2>
<dl> 
<dt>o</dt> 
<dd><b>HMacBuf &amp;operator=(HMacBuf &amp;&amp;rhs)</b>: <br/> The move assignment operator moves the <i>rhs HMacBuf</i> object into the current object;</dd> 
<dt>o</dt> 
<dd><b>std::ostream &amp;operator&lt;&lt;(std::ostream &amp;out,</b> <b>HMacBuf const &amp;hmacbuf)</b>: <br/> The insertion operator is a free function defined in the namespace <i>FBB</i>. It inserts a hash value as a series of hexadecimally displayed values into the provided <i>ostream</i>. See the example below for an illustration.  </dd>
</dl> <h2>MEMBER FUNCTIONS</h2>
<p>All members of <b>std::streambuf</b> are available, as <b>FBB::HMacBuf</b> inherits from this class.</p>
<dl> 
<dt>o</dt> 
<dd><b>std::string const &amp;hash() const</b>: <br/> This member returns the hash value computed by the <i>HMacBuf</i> object. Its value is only defined after having called <i>close()</i>. The hash value is returned in a <i>std::string</i> object. This string’s <i>length()</i> member contains the number of characters used by the hash value, and its <i>data()</i> member refers to the hash value’s characters. Note that a hash value’s character value may be 0 (not to be confused with <i>’0’</i>).</dd> 
 
<dd>When called from a default constructed <i>HMacBuf</i> object an empty string is returned;</dd> 
<dt>o</dt> 
<dd><b>void reset()</b>: <br/> This member reinitializes the message hmac computation. One a message hmac has been computed for, say a stream <i>streamA</i> this member can be called after which the hmac for a stream <i>streamB</i> can be computed using the same <i>HMacBuf</i> object.</dd> 
 
<dd>No action is performed When called from a default constructed <i>HMacBuf</i> object;</dd> 
<dt>o</dt> 
<dd><b>void eoi()</b>: <br/> This member can be called to complete the message digest computation. Instead of calling this member the <i>eoi</i> manipulator (see below) can be used.  </dd>
</dl> <h2>MANIPULATOR</h2>
<dl> 
<dt>o</dt> 
<dd><b>FBB::eoi</b>: <br/> The <i>eoi</i> manipulator can be inserted into the <i>ostream</i> to complete the digest computation. If it is inserted into a plain <i>std::ostream</i> nothing happens.</dd> 
 
<dd><i>eoi</i> can also be called as a function, receiving the stream that uses the <i>HMacBuf</i> as its <i>streambuf</i>, but it must be called either way as the <i>HMacBuf</i> object itself cannot decide whether all information to compute the digest for has yet been received or not. The general approach for computing a message hmac is therefore: <pre>    1. create a HMacBuf object
    2. use it to create a std::ostream object
    3. insert information into the ostream object
    4. call the HMacBuf object’s eoi() member or insert eoi into the ostream
       object
    5. obtain/process the hash value from the HMacBuf object.
        </pre>  </dd>
</dl> <h2>EXAMPLE</h2>
<pre>#include &lt;fstream&gt;
#include &lt;iostream&gt;
#include &lt;bobcat/hmacbuf&gt;
using namespace std;
using namespace FBB;
int main(int argc, char **argv)
try
{
                        // using the default (sha256) digest algorithm
    if (argc == 1)
        throw Exception{} &lt;&lt;
                &quot;Usage: arg1: 16-byte key, arg2: file to process,\n&quot;
                &quot;       arg3 (opt) buf size (default 1024)&quot;;
    HMacBuf hmacbuf{ argv[1], &quot;aes-128-cbc&quot;, &quot;sha256&quot;,
                     argc == 3 ? 1024 : stoul(argv[3]) };
    HMacBuf empty;                              // Demo: an empty HMacBuf
    empty = HMacBuf{ argv[1], &quot;sha256&quot;, 100 };  // Demo: move assignmeent
    ostream out(&amp;hmacbuf);              // the ostream receiving the
                                        // input to compute the hmac of
    ifstream in{ argv[2] };             // the file to process
    out &lt;&lt; in.rdbuf() &lt;&lt; eoi;           // compute the hmac
                                        // and show the hmac value
    cout &lt;&lt; &quot;  computed hmac value: &gt;&quot; &lt;&lt; hmacbuf &lt;&lt; &quot;&lt;\n&quot;;
    in.seekg(0);                        // to illustrate ’reset’: do it
    hmacbuf.reset();                    // again
    out &lt;&lt; in.rdbuf();
    eoi(out);                           // calling eoi as a function
    cout &lt;&lt; &quot;recomputed hmac value: &gt;&quot; &lt;&lt; hmacbuf &lt;&lt; &quot;&lt;\n&quot;;
}
catch(exception const &amp;err)
{
    cout &lt;&lt; err.what() &lt;&lt; endl;
    return errno;
}
</pre>
 <h2>FILES</h2>
<p><i>bobcat/hmacbuf</i> - defines the class interface</p> <h2>SEE ALSO</h2>
<p><b>bobcat</b>(7), <b><a href="/docs/linux/man/3-digestbuf/">digestbuf</a></b>(3bobcat), <b>std::streambuf</b></p> <h2>BUGS</h2>
<p>None reported</p> <h2>BOBCAT PROJECT FILES</h2>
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
