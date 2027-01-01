---
title: "digestbuf(3)"
name: "digestbuf"
section: "3"
letter: "d"
url: "/docs/linux/man/3-digestbuf/"
description: "FBB::DigestBuf – Computes Message Digests from information inserted into a std::ostream"
---

<p>FBB::DigestBuf – Computes Message Digests from information inserted into a std::ostream</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bobcat/digestbuf&gt;
Linking option: -lbobcat -lcrypto</code></pre><h2>DESCRIPTION</h2>
<p><b>FBB::DigestBuf</b> objects are <b>std::streambuf</b> objects that can be used to initialize <i>std::ostream</i> objects with.</p>
<p>The message digest of all information inserted into such an <i>std::ostream</i> is computed.</p>
<p>All the message digests defined by the OpenSSL library that can be selected by name may be used in combination with <i>DigestBuf</i> objects.</p>
<p>The currently supported message digest algorithms are shown by the <i>openssl list -digest-commands</i>. The names of the digest algorithms can be used to select a digest algorithms for the class’s constructor, below.</p> <h2>NAMESPACE</h2>
<p><b>FBB</b> <br/> All constructors, members, operators and manipulators, mentioned in this man-page, are defined in the namespace <b>FBB</b>.</p> <h2>INHERITS FROM</h2>
<p><b>std::streambuf</b></p> <h2>CONSTRUCTORS</h2>
<dl> 
<dt>o</dt> 
<dd><b>DigestBuf(char const *digestName, size_t bufsize = 1024)</b>: <br/> This constructor initializes the streambuf, setting it up for the message digest algorithm specified with <i>type</i>. The message digest algorithms specified in the <b>DESCRIPTION</b> section may be used here. E.g., to use the sha256 algorithm specify <i>&quot;sha256&quot;</i>.</dd> 
 
<dd>The <i>bufsize</i> argument specifies the size of the internal buffer used by <i>DigestBuf</i> to store incoming characters temporarily. The provided default argument should be OK in all normal cases.  </dd>
</dl>
<p>The copy and move constructors and assignment operators are not available.</p> <h2>OVERLOADED OPERATOR</h2>
<dl> 
<dt>o</dt> 
<dd><b>std::ostream &amp;operator&lt;&lt;(std::ostream &amp;out,</b> <b>DigestBuf const &amp;digestbuf)</b>: <br/> The insertion operator is a free function defined in the namespace <i>FBB</i>. It inserts a hash value as a series of hexadecimally displayed values into the provided <i>ostream</i>. See the example below for an illustration.  </dd>
</dl> <h2>MEMBER FUNCTIONS</h2>
<p>All members of <b>std::streambuf</b> are available, as <b>FBB::DigestBuf</b> inherits from this class.</p>
<dl> 
<dt>o</dt> 
<dd><b>void eoi()</b>: <br/> This member finishes the computation of the message digest computation. It is needed as the <i>DigestBuf</i> object has no external means for deciding whether all information to compute the digest for has yet been received or not. The general approach to follow when computing a message digest is therefore: <pre>    1. create a DigestBuf object
    2. use it to create a std::ostream object
    3. insert information into the ostream object
    4. call the DigestBuf object’s eoi() member or insert the
        eoi manipulator into the ostream (see below)
    5. obtain/process the hash value from the DigestBuf object.
        </pre>  </dd> 
<dt>o</dt> 
<dd><b>std::string const &amp;hash() const</b>: <br/> This member returns the hash value computed by the <i>DigestBuf</i> object. Its value is only defined after having called <i>close()</i>. The hash value is returned in a <i>std::string</i> object. This string’s <i>length()</i> member contains the number of characters used by the hash value, and its <i>data()</i> member refers to the hash value’s characters. Note that a hash value’s character value may be 0 (not to be confused with <i>’0’</i>).</dd> 
<dt>o</dt> 
<dd><b>void reset()</b>: <br/> This member reinitializes the message digest computation. One a message digest has been computed for, say a stream <i>streamA</i> this member can be called after which the digest for a stream <i>streamB</i> can be computed using the same <i>DigestBuf</i> object.  </dd>
</dl> <h2>MANIPULATOR</h2>
<dl> 
<dt>o</dt> 
<dd><b>FBB::eoi</b>: <br/> The <i>eoi</i> manipulator can be inserted into the <i>ostream</i> to complete the digest. It performs the same actions as the <i>eoi</i> member. If inserted into a plain <i>std::ostream</i> nothing happens.  </dd>
</dl> <h2>EXAMPLE</h2>
<pre>#include &lt;iostream&gt;
#include &lt;ostream&gt;
#include &lt;bobcat/digestbuf&gt;
using namespace std;
using namespace FBB;
int main(int argc, char **argv)
try
{
    DigestBuf digestbuf(argc == 1 ? &quot;sha256&quot; : argv[1]);
    ostream out(&amp;digestbuf);
    string hw(&quot;hello world\n&quot;);
    out &lt;&lt; hw &lt;&lt; eoi;
    cout &lt;&lt; &quot;&gt;&quot; &lt;&lt; digestbuf &lt;&lt; &quot;&lt;&quot; &lt;&lt; endl;
    digestbuf.reset();
    out.write(hw.c_str(), hw.length()) &lt;&lt; eoi;
    cout &lt;&lt; &quot;&gt;&quot; &lt;&lt; digestbuf &lt;&lt; &quot;&lt;&quot; &lt;&lt; endl;
}
catch(exception const &amp;err)
{
    cout &lt;&lt; err.what() &lt;&lt; endl;
    return 1;
}
</pre>
 <h2>FILES</h2>
<p><i>bobcat/digestbuf</i> - defines the class interface</p> <h2>SEE ALSO</h2>
<p><b>bobcat</b>(7), <b>hmacbuf</b>(3bobcat), <b>std::streambuf</b></p> <h2>BUGS</h2>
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
