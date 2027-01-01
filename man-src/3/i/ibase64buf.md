---
title: "ibase64buf(3)"
name: "ibase64buf"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ibase64buf/"
description: "FBB::IBase64Buf – Input Filtering stream buffer doing base64 conversion"
---

<p>FBB::IBase64Buf – Input Filtering stream buffer doing base64 conversion</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bobcat/ibase64buf&gt;
Linking option: -lbobcat</code></pre><h2>DESCRIPTION</h2>
<p>The information made available by <b>IBase64Buf</b> objects has been subject to base64 encoding or decoding. The information to be converted is made available to <b>IBase64Buf</b> object via <i>std::istream</i> objects.</p>
<p>The <i>class IBase64Buf</i> is a class template, using a <i>FBB::CryptType</i> template non-type parameter. Objects of the class <i>FBB::IBase64Buf&lt;FBB::ENCRYPT&gt;</i> base64 encode the information they receive, objects of the class <i>FBB::IBase64Buf&lt;FBB::DECRYPT&gt;</i> base64 decode the information they receive. See also section <b>ENUMERATION</b> below.</p> <h2>NAMESPACE</h2>
<p><b>FBB</b> <br/> All constructors, members, operators and manipulators, mentioned in this man-page, are defined in the namespace <b>FBB</b>.</p> <h2>INHERITS FROM</h2>
<p><b>FBB::IFilterBuf</b></p> <h2>ENUMERATION</h2>
<p><b>IBase64Buf</b> objects either base64 encode or decode information. <b>IBase64Buf</b> objects of the class <b>FBB::IBase64Buf&lt;FBB::ENCRYPT&gt;</b> base64 encode the data they receive, <b>IBase64Buf</b> objects of the class <b>FBB::IBase64Buf&lt;FBB::DECRYPT&gt;</b> base64 decode the data they receive.</p>
<p>The values <i>ENCRYPT</i> and <i>DECRYPT</i> are defined in the <i>enum CryptType</i>, which is defined in the <i>FBB</i> namespace.</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>o</dt> 
<dd><b>IBase64Buf&lt;CryptType&gt;(std::istream &amp;in, size_t bufSize = 1000)</b>: <br/> This constructor initializes the streambuf.</dd> 
 
<dd>- <i>IBase64Buf&lt;ENCRYPT&gt;</i> objects perform base64 encoding; <br/> - <i>IBase64Buf&lt;DECRYPT&gt;</i> objects perform base64 decoding; <br/> - <i>IBase64Buf&lt;CryptType&gt;</i> objects obtain the bytes to encode or decode from <i>std::istream &amp;in</i>; <br/> - The <i>IFilterBuf</i> base class is initialized with a buffer of size <i>bufSize</i>, using a lower bound of 100.</dd> 
 
<dd>The constructor uses a configurable buffer size for reading. Characters that were read into the buffer but are not part of the actual base64 encoded data are unavailable after completing the base64 decrypting. If information beyond the base64 input block should remain available, then specify a buffer size of 1.  </dd>
</dl>
<p>Copy and move constructors (and assignment operators) are not available.</p> <h2>MEMBER FUNCTIONS</h2>
<p>All members of <b>FBB::IFilterBuf</b> are available, as <b>IBase64Buf</b> inherits from this class.</p> <h2>EXAMPLE</h2>
<p>The example shows the construction of <i>IBase64Buf&lt;ENCRYPT&gt;</i> objects <i>encode</i> which are used to initialize a <i>std::istream</i> object. The information read from this <i>istream</i> is base64 encoded.</p>
<p><i>IBase64Buf&lt;DECRYPT&gt;</i> objects (<i>decode</i> reads base64 encoded information from <i>std::istream</i> objects and decodes it again).</p>
<p>The <i>std::istream din</i> object is initialized with the <i>IBase64Buf&lt;DECRYPT&gt;</i> object, and its content is sent to <i>std::cout</i>. The information that is presented at <i>std::cin</i> and that appears at <i>std::cout</i> should be identical.</p>

<pre>#include &lt;iostream&gt;
#include &lt;istream&gt;
#include &lt;bobcat/ibase64buf&gt;
using namespace std;
using namespace FBB;
int main(int argc, char **argv)
{
    switch (argv[1][0])
    {
        case ’e’:
        {
            IBase64Buf&lt;ENCRYPT&gt; encode(cin);
            istream ein(&amp;encode);
            cout &lt;&lt; ein.rdbuf();
        }
        break;
        case ’d’:
        {
            IBase64Buf&lt;DECRYPT&gt; decode(cin);
            istream din(&amp;decode);
            cout &lt;&lt; din.rdbuf();
        }
        break;
        case ’b’:
        {
            IBase64Buf&lt;ENCRYPT&gt; encode(cin);
            istream ein(&amp;encode);
            IBase64Buf&lt;DECRYPT&gt; decode(ein);
            istream din(&amp;decode);
            cout &lt;&lt; din.rdbuf();
        }
        break;
        default:
            cout &lt;&lt; &quot;Usage: &quot; &lt;&lt; argv[0] &lt;&lt; &quot; [edb] &lt; infile &gt; outfile\n&quot;
                    &quot;to base64 -e-ncode, -d-ecode or -b-oth\n&quot;;
        break;
    }
}
</pre>
 <h2>FILES</h2>
<p><i>bobcat/ibase64buf</i> - defines the class interface</p> <h2>SEE ALSO</h2>
<p><b>bobcat</b>(7), <b>isymcryptstreambuf</b>(3bobcat), <b>ibase64stream</b>(3bobcat), <b>ifilterbuf</b>(3bobcat), <b>ofilterbuf</b>(3bobcat), <b>std::streambuf</b>.</p> <h2>BUGS</h2>
<p>None reported.</p> <h2>BOBCAT PROJECT FILES</h2>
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
