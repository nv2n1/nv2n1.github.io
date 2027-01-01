---
title: "iquotedprintablestream(3)"
name: "iquotedprintablestream"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iquotedprintablestream/"
description: "FBB::IQuotedPrintableStream – Std::istream performing quoted-printable encoding and decoding"
---

<p>FBB::IQuotedPrintableStream – Std::istream performing quoted-printable encoding and decoding</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bobcat/iquotedprintablestream&gt;
Linking option: -lbobcat</code></pre><h2>DESCRIPTION</h2>
<p><b>FBB::IQuotedPrintableStream</b> objects may be used to quoted-printable encode or decode information that is available on a separate <i>std::istream</i>.</p>
<p>The <i>class IQuotedPrintableStream</i> is a class template, using a <i>FBB::CodeType</i> template non-type parameter. Objects of the class <i>FBB::IQuotedPrintableStream&lt;FBB::ENCODE&gt;</i> encode the information they receive, objects of the class <i>FBB::IQuotedPrintableStream&lt;FBB::DECODE&gt;</i> decode the information they receive.</p> <h2>NAMESPACE</h2>
<p><b>FBB</b> <br/> All constructors, members, operators and manipulators, mentioned in this man-page, are defined in the namespace <b>FBB</b>.</p> <h2>INHERITS FROM</h2>
<p><b>FBB::IQuotedPrintableBuf</b> (private), <br/> <b>std::istream</b></p> <h2>CONSTRUCTORS</h2>
<dl> 
<dt>o</dt> 
<dd><b>IQuotedPrintableStream&lt;CodeType&gt;(std::istream &amp;in, size_t bufSize =</b> <b>1000)</b>: <br/> This constructor initializes a <i>std::istream</i> providing it with an <b>FBB::IQuotedPrintableBuf</b> stream buffer. The <b>IQuotedPrintableBuf</b>’s constructor receives all arguments that are passed to this constructor.</dd> 
 
<dd>- <i>IQuotedPrintableStream&lt;ENCODE&gt;</i> objects perform quoted printable encodi ng; <br/> - <i>IQuotedPrintableStream&lt;DECODE&gt;</i> objects perform quoted printable decoding; <br/> - <i>IQuotedPrintableStream&lt;CodeType&gt;</i> objects obtain the bytes to encode or decode from <i>std::istream &amp;in</i>; <br/> - The internally used <i>IFilterBuf</i> is initialized with a buffer of size <i>bufSize</i>, using a lower bound of 100.</dd> 
 
<dd>The constructor uses a configurable buffer size for reading. Characters that were read into the buffer but are not part of the actual quoted printable encoded data are unavailable after completing the quoted printable decoding. If information beyond the quoted printable input block should remain available, then specify a buffer size of 1.  </dd>
</dl>
<p>Copy and move constructors (and assignment operators) are not available.</p> <h2>INHERITED MEMBERS</h2>
<p>Since the class uses public derivation from <b>std::istream</b>, all members of this class can be used.</p> <h2>EXAMPLE</h2>
<pre>#include &lt;iostream&gt;
#include &lt;bobcat/iquotedprintablestream&gt;
using namespace std;
using namespace FBB;
int main()
{
    IQuotedPrintableStream&lt;ENCODE&gt; in(cin);
    cout &lt;&lt; in.rdbuf();         // quoted printable encode the info on
                                // cin.
}
</pre>

<p>See also the example in the <b>iquotedprintablebuf</b>(3bobcat) man-page.</p> <h2>FILES</h2>
<p><i>bobcat/iquoted printablestream</i> - defines the class interface</p> <h2>SEE ALSO</h2>
<p><b>bobcat</b>(7), <b>iquotedprintablebuf</b>(3bobcat)</p> <h2>BUGS</h2>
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
