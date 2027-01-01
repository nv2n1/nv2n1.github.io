---
title: "ibase64stream(3)"
name: "ibase64stream"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ibase64stream/"
description: "FBB::IBase64Stream – Std::istream performing base64 encoding and decoding"
---

<p>FBB::IBase64Stream – Std::istream performing base64 encoding and decoding</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bobcat/ibase64stream&gt;
Linking option: -lbobcat</code></pre><h2>DESCRIPTION</h2>
<p><b>FBB::IBase64Stream</b> objects may be used to base64 encode or decrypt information that is available on a separate <i>std::istream</i>.</p>
<p>The <i>class IBase64Stream</i> is a class template, using a <i>FBB::CryptType</i> template non-type parameter. Objects of the class <i>FBB::IBase64Stream&lt;FBB::ENCRYPT&gt;</i> base64 encode the information they receive, objects of the class <i>FBB::IBase64Stream&lt;FBB::DECRYPT&gt;</i> base64 decode the information they receive.</p> <h2>NAMESPACE</h2>
<p><b>FBB</b> <br/> All constructors, members, operators and manipulators, mentioned in this man-page, are defined in the namespace <b>FBB</b>.</p> <h2>INHERITS FROM</h2>
<p><b>FBB::IBase64Buf</b> (private), <br/> <b>std::istream</b></p> <h2>CONSTRUCTORS</h2>
<dl> 
<dt>o</dt> 
<dd><b>IBase64Stream&lt;CryptType&gt;(std::istream &amp;in, size_t bufSize = 1000)</b>: <br/> This constructor initializes a <i>std::istream</i> providing it with an <i>FBB::IBase64Buf</i> stream buffer. The <i>IBase64Buf</i>’s constructor receives all arguments that are passed to this constructor.</dd> 
 
<dd>- <i>IBase64Stream&lt;ENCRYPT&gt;</i> objects perform base64 encoding; <br/> - <i>IBase64Stream&lt;DECRYPT&gt;</i> objects perform base64 decoding; <br/> - <i>IBase64Stream&lt;CryptType&gt;</i> objects obtain the bytes to encode or decode from <i>std::istream &amp;in</i>; <br/> - The internally used <i>IFilterBuf</i> is initialized with a buffer of size <i>bufSize</i>, using a lower bound of 100.</dd> 
 
<dd>The constructor uses a configurable buffer size for reading. Characters that were read into the buffer but are not part of the actual base64 encoded data are unavailable after completing the base64 decrypting. If information beyond the base64 input block should remain available, then specify a buffer size of 1.  </dd>
</dl>
<p>Copy and move constructors (and assignment operators) are not available.</p> <h2>INHERITED MEMBERS</h2>
<p>Since the class uses public derivation from <b>std::istream</b>, all members of this class can be used.</p> <h2>EXAMPLE</h2>
<pre>#include &lt;iostream&gt;
#include &lt;bobcat/ibase64stream&gt;
using namespace std;
using namespace FBB;
int main()
{
    IBase64Stream&lt;ENCRYPT&gt; in(cin);
}
</pre>
 <h2>FILES</h2>
<p><i>bobcat/ibase64stream</i> - defines the class interface</p> <h2>SEE ALSO</h2>
<p><b>bobcat</b>(7), <b>ibase64buf</b>(3bobcat)</p> <h2>BUGS</h2>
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
