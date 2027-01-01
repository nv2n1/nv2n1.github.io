---
title: "ifilterbuf(3)"
name: "ifilterbuf"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ifilterbuf/"
description: "FBB::IFilterBuf – Filtering stream buffer initialized by a std::istream object"
---

<p>FBB::IFilterBuf – Filtering stream buffer initialized by a std::istream object</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bobcat/ifilterbuf&gt;
Linking option: -lbobcat</code></pre><h2>DESCRIPTION</h2>
<p><b>FBB::IFilterBuf</b> objects may be used as a <b>std::streambuf</b> for <i>std::istream</i> objects, filtering the information produced by those objects.</p>
<p>Because <i>IFilterBuf</i> is a <i>streambuf</i> its member <i>underflow</i> is automatically called when reading operations are requested from the <i>stream</i> object using the <i>IFilterBuf</i> as its <i>streambuf</i>. If no chars are currently available (i.e., <i>srcBegin == srcEnd</i>, see the description of the <i>filter</i> member below), then <i>filter</i> is called, which may store characters in a (local) buffer of at most <i>maxSize</i> characters (see the description of the <i>IFilterBuf</i> constructor below). Once this buffer has been filled <i>filter</i> updates the <i>*srcBegin</i> and <i>*srcEnd</i> pointers so that they point to, respectively, the the location of the first character in the local buffer and beyond the location of the last character in the local buffer.</p>
<p>The class <i>IFilterBuf</i> was designed with the <b>openSSL BIO</b> (cf. <b>bio</b>(3ssl)) in mind. Since the BIO concept was developed in the context of the <b>C</b> programming language, BIOs do not support <b>C++</b> streams. Nonetheless, the concept of a filtering device is an attractive one, and is offered by the <b>FBB::IFilterBuf</b> class.</p>
<p>In addition to filtering, <b>IFilterBuf</b> offers flexible internal buffer management: derived classes can put characters back on the internal buffer until the beginning of the buffer has been reached, but may then continue pushing characters on the buffer until the buffer has reached its maximum size. This maximum size is defined by the constructor’s <i>maxSize</i> parameter (see below).</p>
<p>The class <b>IFilterBuf</b> is an abstract base class. It is used via classes that are derived from <b>IFilterBuf</b>, implementing its pure virtual <i>load</i> member (see below at <b>PRIVATE VIRTUAL MEMBER FUNCTIONS</b>).</p> <h2>NAMESPACE</h2>
<p><b>FBB</b> <br/> All constructors, members, operators and manipulators, mentioned in this man-page, are defined in the namespace <b>FBB</b>.</p> <h2>INHERITS FROM</h2>
<p><b>std::streambuf</b></p> <h2>MEMBER FUNCTIONS</h2>
<p>All members of <b>std::streambuf</b> are available, as <b>IFilterBuf</b> inherits from this class.</p> <h2>PROTECTED CONSTRUCTOR</h2>
<dl> 
<dt>o</dt> 
<dd><b>IFilterBuf(size_t maxSize = 1000)</b>: <br/> This constructor initializes the streambuf. While the streambuf is being used, its internally used buffer is gradually filled. It may be filled with up to <i>maxSize</i> characters, but the actual number of characters that is stored in the buffer is determined by the member <i>filter</i> (see below) and by using the member <i>streambuf::sputbackc</i>.  </dd>
</dl>
<p>Copy and move constructors (and assignment operators) are not available.</p> <h2>PROTECTED MEMBER FUNCTION</h2>
<dl> 
<dt>o</dt> 
<dd><b>void setBuffer()</b>: <br/> This member initializes the base class’s buffer pointers (i.e., <i>eback, gptr,</i> and <i>egptr</i>) with the initial range of characters retrieved by <i>filter</i> (see below).</dd> 
 
<dd>Derived classes do not have to call this member, but if they do they should only call <i>setBuffer</i> once from their constructors. Once <i>setBuffer</i> has been called, the <i>peek</i> member of the <i>std::istream</i> that is available to <b>IFilterBuf</b> objects can be called to inspect the next available character, even if no other stream operation has as yet been performed. If it is not called by the derived class’s constructor, then <i>peek</i> returns 0 until at least one character has been retrieved from the <i>istream</i> object.  </dd>
</dl> <h2>PRIVATE VIRTUAL MEMBER FUNCTIONS</h2>
<dl> 
<dt>o</dt> 
<dd><b>virtual bool filter(char const **srcBegin, char const **srcEnd) = 0</b>: <br/> The <i>filter</i> member is declared as a pure virtual member: derived classes <i>must</i> override <i>filter</i> with their own implementation.</dd> 
 
<dd>Derived class objects are responsible for obtaining information (in any amount) from the device with which they interact. This information is then passed on to the <i>IFilterBuf</i> via two pointers, pointing, respectively, to the first available character and beyond the last available character. The characters indicated by this range are subsequently transferred by the <b>IFilterBuf</b> object to its own buffer, from where they are then retrieved (or to where they can be pushed back) by the application.</dd> 
 
<dd>The <i>filter</i> member allows implementations to filter and/or modify the information that is obtained by this member. The <b>EXAMPLE</b> section below provides an example filtering out a configurable set of characters from a provided <i>std::istream</i>. Bobcat’s classes <b>ISymCryptStreambuf</b>(3bobcat) and <b>IBase64Buf</b>(3bobcat) provide additional examples of classes derived from <b>IFilterBuf</b>.</dd> 
 
<dd>The <i>filter</i> member should return <i>false</i> if no (more) information is available. It should return <i>true</i> if information is available, in which case <i>*srcBegin</i> and <i>*srcEnd</i> should be pointing to, respectively, the first character and beyond the last character made available by <i>filter</i>;</dd> 
<dt>o</dt> 
<dd><b>int pbackfail(int ch) override</b>: <br/> If <i>IFilterBuf’s</i> internally used buffer has reached its maximmum size then EOF is returned. Otherwise, <i>ch</i> is inserted at the beginning of the internally used buffer, becoming the next character that’s retrieved from the object’s buffer;</dd> 
<dt>o</dt> 
<dd><b>std::streamsize showmanyc() override</b>: <br/> The sum of the number of not yet processed characters in the internally used buffer and the number of not yet processed characters returned by the latest <i>filter</i> call is returned;</dd> 
<dt>o</dt> 
<dd><b>int underflow() override</b>: <br/> Once the internally used buffer is empty <i>filter</i> is called to obtain a new series of filtered characters. If <i>filter</i> returns <i>false</i> <i>underflow</i> returns EOF. Otherwise the series of characters returned by <i>filter</i> are transferred to the <i>IFilterBuf’s</i> internal buffer to be processed by the <i>std::istream</i> that’s initialized with the <i>IFilterBuf</i> object.  </dd>
</dl> <h2>EXAMPLE</h2>
<p>Here is a class, derived from <i>IFilterBuf</i>, filtering out a predefined set of characters. It is used twice to filter digits and vowels, illustrating chaining of <b>IFilterBuf</b> objects.</p>

<pre>#include &lt;iostream&gt;
#include &lt;fstream&gt;
#include &lt;istream&gt;
#include &lt;string&gt;
#include &lt;bobcat/ifilterbuf&gt;
using namespace std;
using namespace FBB;
class CharFilterStreambuf: public IFilterBuf
{
    istream &amp;d_in;         // stream to read from
    string d_rmChars;      // chars to rm
    string d_buffer;       // locally buffered chars
    size_t const d_maxSize = 100;
    public:
        CharFilterStreambuf(istream &amp;in, string const &amp;rmChars);
    private:
        bool filter(char const **srcBegin,
                    char const **srcEnd) override;
};
CharFilterStreambuf::CharFilterStreambuf(istream &amp;in,
                                         string const &amp;rmChars)
:
    d_in(in),
    d_rmChars(rmChars)
{
    setBuffer();        // required if peek() must return the 1st
}                       // available character right from the start
bool CharFilterStreambuf::filter(char const **srcBegin,
                                 char const **srcEnd)
{
    d_buffer.clear();
    while (d_buffer.size() != d_maxSize)
    {
        char ch;
        if (not d_in.get(ch))
            break;
        if (d_rmChars.find(ch) != string::npos) // found char to rm
            continue;
        d_buffer.push_back(ch);
    }
    if (d_buffer.empty())
        return false;
    *srcBegin = d_buffer.data();
    *srcEnd = d_buffer.data() + d_buffer.size();
    return true;
}
int main(int argc, char **argv)
{
    if (argc == 1)
    {
        cout &lt;&lt; &quot;arg[1]: file to process, arg[2]: processed file\n&quot;;
        return 0;
    }
    ifstream in{ argv[1] };
    CharFilterStreambuf buf1(in, &quot;1234567890&quot;);
    istream in1(&amp;buf1);
    CharFilterStreambuf buf2(in1, &quot;AEIOUaeiou&quot;);
    istream in2(&amp;buf2);
    ofstream out{ argv[2] };
    out &lt;&lt; in2.rdbuf();
}
</pre>
 <h2>FILES</h2>
<p><i>bobcat/ifdbuf</i> - defines the class interface</p> <h2>SEE ALSO</h2>
<p><b>bobcat</b>(7), <b>isymcryptstreambuf</b>(3bobcat), <b>ibase64buf</b>(3bobcat), <b>ofilterbuf</b>(3bobcat). <b>std::streambuf</b></p> <h2>BUGS</h2>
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
