---
title: "ofilterbuf(3)"
name: "ofilterbuf"
section: "3"
letter: "o"
url: "/docs/linux/man/3-ofilterbuf/"
description: "FBB::OFilterBuf – Base class for std::ostream filtering"
---

<p>FBB::OFilterBuf – Base class for std::ostream filtering</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bobcat/ofilterbuf&gt;
Linking option: -lbobcat</code></pre><h2>DESCRIPTION</h2>
<p>The <b>FBB::OFilterBuf</b> class is a specialization of the <i>std::streambuf</i> class and can be used as a base class for classes implementing <i>ostream</i>-filtering.</p>
<p>Ostream filtering is defined here as the process by which inserted characters are subject to processing before they are passed on to another (filtered) <i>ostream</i> object (or they may be rejected). The filtering may also result in inserting additional information into the filtered <i>ostream</i>.</p>
<p><i>Chaining</i> of filters is also possible: the filtered <i>ostream</i> may itself use an <i>OFilterBuf</i> to filter its received information before passing it on to yet another <i>ostream</i>.</p>
<p>As <i>OFilterBuf</i> inherits from <i>std::streambuf</i> an <i>OFilterBuf</i> object can be used to provide an <i>ostream</i> object with a <i>std::streambuf</i>. Information inserted into such a stream travels the following route:</p>
<dl> 
<dt>o</dt> 
<dd>The information is converted to characters using the standard conversion facilities implemented by <i>std::ostream</i> objects. E.g., when inserting the value <i>123</i> this value is converted to the characters <i>’1’, ’2’</i> and <i>’3’</i>, respectively.</dd> 
<dt>o</dt> 
<dd>Each of the characters is then offered (in turn) to the <i>std::streambuf</i> that is associated with the <i>ostream</i> object. In particular, the <i>std::streambuf</i>’s <i>overflow()</i> member is called.</dd> 
<dt>o</dt> 
<dd><i>OFstreamBuf</i>’s default <i>overflow()</i> function ignores characters, but specializations can override <i>overflow()</i> to process the received characters <i>ad lib</i>.</dd> 
<dt>o</dt> 
<dd>A overriding <i>overflow()</i> function has access to the member <i>OFstreambuf::out()</i> which is a reference to the <i>std::ostream</i> receiving the filtered information. To implement a simple copy-filter (i.e., all characters are accepted as-is) a class must be derived from <i>OFilterBuf</i> providing an overriding implementation of <i>overflow()</i>, e.g., as follows: <pre>    int DerivedClass::overflow(int ch)
    {
        out().put(ch);
    }
        </pre> Next this <i>std::streambuf</i> specialization can be associated with an <i>ostream</i> into which information to be `copy filtered’ can be inserted (cf. the EXAMPLE section below).</dd>
</dl> <h2>NAMESPACE</h2>
<p><b>FBB</b> <br/> All constructors, members, operators and manipulators, mentioned in this man-page, are defined in the namespace <b>FBB</b>.</p> <h2>INHERITS FROM</h2>
<p>std::streambuf</p> <h2>CONSTRUCTORS</h2>
<p>As <i>OFilterBuf</i> should be used as a base class all its constructors are protected.</p>
<dl> 
<dt>o</dt> 
<dd><b>OFilterBuf()</b>: <br/> This constructor creates a <i>OFilterBuf</i> object without associating it with a destination (filtered) <i>ostream</i>.</dd> 
<dt>o</dt> 
<dd><b>OFilterBuf(std::string const &amp;fname,</b> <b>openmode mode = std::ios::out)</b>: <br/> This constructor creates a <i>OFilterBuf</i> object and opens a private <i>std::ofstream</i> object whose filename is provided and that should receive the filtered information.</dd> 
<dt>o</dt> 
<dd><b>OFilterBuf(std::ostream &amp;out)</b>: <br/> This constructor creates a <i>OFilterBuf</i> object and will insert any filtered information into the provided <i>ostream</i> object.  </dd>
</dl>
<p>Copy and move constructors (and assignment operators) are not available.</p> <h2>PROTECTED MEMBER FUNCTIONS</h2>
<p>Except for the public members inherited from <b>std::ostreambuf</b> all of <i>OFilterBuf’s</i> members are protected.</p>
<p>Derived classes should provide their own implementation of <i>int</i> <i>underflow(int ch)</i> to implement filtering.</p>
<dl> 
<dt>o</dt> 
<dd><b>void reset(std::string const &amp;fname, openmode mode = std::ios::out)</b>: <br/> This member flushes the current destination (filtered) <i>std::ostream</i> and associates the <i>OFilterBuf</i> object with an <i>std::ofstream</i> object whose filename is provided and that should receive subsequently filtered information.</dd> 
<dt>o</dt> 
<dd><b>void reset(std::ostream &amp;out)</b>: <br/> This member flushes the current destination (filtered) <i>std::ostream</i> object and associates the <i>OFilterBuf</i> object with the provided <i>ostream</i> object.</dd> 
<dt>o</dt> 
<dd><b>std::ostream &amp;out() const</b>: <br/> This member is available to derived classes to insert information into the destination (filtered) stream.  </dd>
</dl> <h2>EXAMPLE</h2>
<pre>    #include &lt;iostream&gt;
    #include &lt;cctype&gt;
    #include &lt;bobcat/ofilterbuf&gt;
    struct NoDigits: public FBB::OFilterBuf
    {
        NoDigits(std::ostream &amp;out)
        :
            OFilterBuf(out)
        {}
        private:
            int overflow(int ch) override
            {
                if (not isdigit(ch))
                    out().put(ch);
                return ch;
            }
    };
    using namespace FBB;
    using namespace std;
    int main()
    {
        NoDigits nod(cout);     // no digits to cout
        ostream out(&amp;nod);
        out &lt;&lt; cin.rdbuf();      // rm digits from cin
    }
        </pre>
 <h2>FILES</h2>
<p><i>bobcat/ofilterbuf</i> - defines the class interface</p> <h2>SEE ALSO</h2>
<p><b>bobcat</b>(7), <b>ifilterbuf</b>(3bobcat)</p> <h2>BUGS</h2>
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
