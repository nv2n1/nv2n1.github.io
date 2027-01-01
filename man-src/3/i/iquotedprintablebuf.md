---
title: "iquotedprintablebuf(3)"
name: "iquotedprintablebuf"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iquotedprintablebuf/"
description: "FBB::IQuotedPrintableBuf – Input Filtering stream buffer doing quoted printable conversions"
---

<p>FBB::IQuotedPrintableBuf – Input Filtering stream buffer doing quoted printable conversions</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bobcat/iquotedprintablebuf&gt;
Linking option: -lbobcat</code></pre><h2>DESCRIPTION</h2>
<p>The information made available by <b>IQuotedPrintableBuf</b> objects is either quoted-printable encoded or decoded. The information to convert is read by <b>IQuotedPrintableBuf</b> objects via <i>std::istream</i> objects.</p>
<p>The class <b>IQuotedPrintableBuf</b> is a class template, using a <i>FBB::CryptType</i> template non-type parameter. Objects of the class <b>FBB::IQuotedPrintableBuf&lt;FBB::ENCODE&gt;</b> encode the information they receive, objects of the class <b>FBB::IQuotedPrintableBuf&lt;FBB::DECODE&gt;</b> decode the information they receive. See also section <b>ENUMERATION</b> below.</p>
<p>Quoted-printable encoding is sometimes used in e-mail attachments (See also https://en.wikipedia.org/wiki/Quoted-printable and https://www.ietf.org/rfc/rfc2045.txt (section 6.7)). Its main characteristics are:</p>
<dl> 
<dt>o</dt> 
<dd>Lines are at most 76 characters long;</dd> 
<dt>o</dt> 
<dd>Lines longer than 76 characters are split into sub-lines, using <i>=\n</i> combinations to indicate `soft line breaks’. Lines not ending in soft line breaks indicate true end of lines.</dd> 
<dt>o</dt> 
<dd>All printable characters, except for the <i>=</i> character and (final) blank characters just before the end of lines, are copied as-is, all other characters are escaped by writing <i>=XX</i> sequences, with XX being the ascii-character representation of the hexadecimal value of the escaped character (e.g., the <i>=</i> character is encoded as <i>=3D</i>, a final space before end-of-line is encoded as <i>=20</i>, a final tab as <i>=09</i>). Only capital letters are used when escaping characters.  </dd>
</dl> <h2>NAMESPACE</h2>
<p><b>FBB</b> <br/> All constructors, members, operators and manipulators, mentioned in this man-page, are defined in the namespace <b>FBB</b>.</p> <h2>INHERITS FROM</h2>
<p><b>FBB::IFilterBuf</b></p> <h2>MEMBER FUNCTIONS</h2>
<p>All members of <b>FBB::IFilterBuf</b> are available, as <b>IQuotedPrintableBuf</b> inherits from this class.</p>
<p>Overloaded move and/or copy assignment operators are not available.</p> <h2>ENUMERATION</h2>
<p><b>IQuotedPrintableBuf</b> objects either encode or decode quoted-printable information. <b>IQuotedPrintableBuf</b> objects of the class <b>FBB::IQuotedPrintableBuf&lt;FBB::ENCODE&gt;</b> encode the data they receive, <b>IQuotedPrintableBuf</b> objects of the class <b>FBB::IQuotedPrintableBuf&lt;FBB::DECODE&gt;</b> decode the data they receive.</p>
<p>The values <i>ENCODE</i> and <i>DECODE</i> are defined in the <i>enum CryptType</i>, defined in the <i>FBB</i> namespace.</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>o</dt> 
<dd><b>IQuotedPrintableBuf&lt;CryptType&gt;(std::istream &amp;in, size_t bufSize</b> <b>= 1000)</b>: <br/> This constructor initializes the streambuf.</dd> 
 
<dd>- <i>IQuotedPrintableBuf&lt;ENCODE&gt;</i> objects perform quoted-printable encoding; <br/> - <i>IQuotedPrintableBuf&lt;DECODE&gt;</i> objects perform quoted-printable decoding; <br/> - <i>IQuotedPrintableBuf&lt;CryptType&gt;</i> objects obtain the bytes to encode or decode from <i>std::istream &amp;in</i>; <br/> - The <i>IFilterBuf</i> base class is initialized with a buffer of size <i>bufSize</i>, using a lower bound of 100 characters.</dd> 
 
<dd>The constructor uses a configurable buffer size for reading. Characters read into the buffer which are not part of the actual quoted-printable encoded data are unavailable after completing the quoted-printable decoding. If information beyond the quoted-printable input block should remain available, then a buffer size of 1 should be specified.  </dd>
</dl>
<p>Copy and move constructors (and assignment operators) are not available.</p> <h2>EXAMPLE</h2>
<p>The example shows the construction of <i>IQuotedPrintableBuf&lt;ENCODE&gt;</i> objects <i>encode</i> which are used to initialize a <i>std::istream</i> object. The information read from this <i>istream</i> is quoted-printable encoded.</p>
<p><i>IQuotedPrintableBuf&lt;DECODE&gt;</i> objects read quoted-printable encoded information from <i>std::istream</i> objects, decoding the information.</p>
<p>The <i>std::istream din</i> object is initialized with the <i>IQuotedPrintableBuf&lt;DECODE&gt;</i> object, and its content is sent to <i>std::cout</i>. The information that is presented at <i>std::cin</i> and that appears at <i>std::cout</i> should be identical.</p>

<pre>#include &lt;iostream&gt;
#include &lt;istream&gt;
#include &lt;bobcat/iquotedprintablebuf&gt;
using namespace std;
using namespace FBB;
int main(int argc, char **argv)
{
    if (argc == 1)
    {
        cout &lt;&lt; &quot;Usage: &quot; &lt;&lt; argv[0] &lt;&lt; &quot; [edb] &lt; infile &gt; outfile\n&quot;
                    &quot;to quoted printable -e-ncode, -d-ecode or -b-oth\n&quot;;
        return 0;
    }
    switch (argv[1][0])
    {
        case ’e’:
        {
            IQuotedPrintableBuf&lt;ENCODE&gt; encode(cin);
            istream ein(&amp;encode);
            cout &lt;&lt; ein.rdbuf();
        }
        break;
        case ’d’:
        {
            IQuotedPrintableBuf&lt;DECODE&gt; decode(cin);
            istream din(&amp;decode);
            cout &lt;&lt; din.rdbuf();
        }
        break;
        case ’b’:
        {
            IQuotedPrintableBuf&lt;ENCODE&gt; encode(cin);
            istream ein(&amp;encode);
            IQuotedPrintableBuf&lt;DECODE&gt; decode(ein);
            istream din(&amp;decode);
            cout &lt;&lt; din.rdbuf();
        }
        break;
    }
}
</pre>
 <h2>FILES</h2>
<p><i>bobcat/iquotedprintablebuf</i> - defines the class interface</p> <h2>SEE ALSO</h2>
<p><b>bobcat</b>(7), <b>isymcryptstreambuf</b>(3bobcat), <b>iquotedprintablestream</b>(3bobcat), <b>ifilterbuf</b>(3bobcat), <b>ofilterbuf</b>(3bobcat), <b>std::streambuf</b>.</p> <h2>BUGS</h2>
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
