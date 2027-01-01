---
title: "ofoldstream(3)"
name: "ofoldstream"
section: "3"
letter: "o"
url: "/docs/linux/man/3-ofoldstream/"
description: "FBB::OFoldStream – Folds long lines"
---

<p>FBB::OFoldStream – Folds long lines</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bobcat/ofoldstream&gt;
Linking option: -lbobcat</code></pre><h2>DESCRIPTION</h2>
<p><b>FBB::OFoldStream</b> folds long lines written to it. The <i>OFoldStream</i> writes the (folded) lines to a second <i>ostream</i> which is either used by or opened by the <i>OFoldStream</i> object.</p>
<p><i>OFoldStream</i> objects never fold lines in the middle of series of non-blank characters but will always break a line at white space characters. The resulting lines will always appear to the right of a configurable left margin and to the left of a configurable right margin. There is a somewhat pathological exception to this: if a word is too long to fit in between the margins then the word will exceed the right hand margin.</p>
<p>The indentation used for the left margins is configurable to either blanks (the default) or tabs. When tabs are used the width of a tab character is configurable, using a default of 8 positions in the destination stream.</p>
<p><i>OFoldStream</i> is implemented as a wrapper class around <i>std::ostream</i> and <i>FBB::OFoldBuf</i> and a more complete description of the folding process can be found in the <b>ofoldbuf</b>(3bobcat) man page.</p> <h2>NAMESPACE</h2>
<p><b>FBB</b> <br/> All constructors, members, operators and manipulators, mentioned in this man-page, are defined in the namespace <b>FBB</b>.</p> <h2>INHERITS FROM</h2>
<p>std::ostream, <br/> (and privately from FBB::OFoldBuf)</p> <h2>ENUMERATION</h2>
<p>The enumeration <i>TabsOrBlanks</i> is used to select tabs or blanks when writing the indentation. The default is blanks. When tabs are selected the display width of tabs characters can be configured as well (using the default of 8 positions for each tab-character). The enumeration has two values:</p>
<dl> 
<dt>o</dt> 
<dd><b>BLANKS</b>: <br/> The default, indicating that the left margin is specified and written as a number of blanks;</dd> 
<dt>o</dt> 
<dd><b>TABS</b>: <br/> Indicating that the left margin is specified and written as a number of tab-characters.  </dd>
</dl>
<p>The enumeration <i>TrailingBlanks</i> is used to configure the <i>OFoldStream</i> object with respect to any trailing blanks that may appear on the final line. It is the same enumeration type as used with <i>OFoldBuf</i> (cf. <b>ofoldbuf</b>(3bobcat)) having two values:</p>
<dl> 
<dt>o</dt> 
<dd><b>IGNORE_TRAILING_BLANKS</b>: <br/> This indicates that trailing blanks appearing at the final line if it is not terminated by a newline should not be written to the destination <i>std::ostream</i>. This is the default used by <i>OFoldStream</i> objects.</dd> 
<dt>o</dt> 
<dd><b>KEEP_TRAILING_BLANKS</b>: <br/> This indicates that trailing blanks at the final line if it is not terminated by a newline should be written to the destination <i>std::ostream</i>  </dd>
</dl> <h2>CONSTRUCTORS</h2>
<dl> 
<dt>o</dt> 
<dd><b>OFoldStream()</b>: <br/> This constructor initializes an <i>OFoldStream</i> object but does not associate it with a destination stream. It uses the values 0, 80, <i>BLANKS</i>, and <i>IGNORE_TRAILING_BLANKS</i>for, resp. its left margin, right margin left-margin characters and <i>TrailingBlanks</i> handling mode.</dd> 
<dt>o</dt> 
<dd><b>OFoldStream(char const *fname,</b> <b>size_t leftIndent = 0, size_t rightMargin = 80,</b> <b>TabsOrBlanks tob = BLANKS,</b> <b>TrailingBlanks tb = IGNORE_TRAILING_BLANKS)</b>: <br/> This constructor initializes an <i>OFoldStream</i> object and opens (using <i>std::ios::out</i>) the destination stream using the name specified as its <i>fname</i> argument.</dd> 
<dt>o</dt> 
<dd><b>OFoldStream(std::ostream &amp;stream,</b> <b>size_t leftIndent = 0, size_t rightMargin = 80,</b> <b>TabsOrBlanks tob = BLANKS,</b> <b>TrailingBlanks tb = IGNORE_TRAILING_BLANKS)</b>: <br/> This constructor initializes an <i>OFoldStream</i> object and uses as its destination stream the <i>std::ostream stream</i>.  </dd>
</dl>
<p>The destructor writes any buffered information to the destination stream and will then flush the destination stream.</p>
<p>Copy and move constructors (and assignment operators) are not available.</p> <h2>MEMBER FUNCTIONS</h2>
<p>All members of <b>std::ostream</b> are available, as <b>FBB::OFoldStream</b> inherits from this class.</p>
<dl> 
<dt>o</dt> 
<dd><b>void close()</b>: <br/> This member flushes any pending information to the destination stream and then closes the destination stream.</dd> 
<dt>o</dt> 
<dd><b>void open(char const *fname, openmode mode = std::ios::out)</b>: <br/> This member associates the <i>OFilterStream</i> object with an <i>std::ofstream</i> object whose filename is provided and that should receive the folded information.</dd> 
<dt>o</dt> 
<dd><b>void open(std::ostream &amp;out)</b>: <br/> This member associates the <i>OFilterStream</i> object with the provided <i>ostream</i> object.</dd> 
<dt>o</dt> 
<dd><b>void setMargins(size_t leftMargin, size_t rightMargin)</b>: <br/> This member can be used to modify the left- and right folding margins. Note that the left margin may also be modified using the <i>FBB::lm</i> and <i>FBB::mlm</i> manipulators.</dd> 
<dt>o</dt> 
<dd><b>void setTrailingBlanks(TrailingBlanks tb)</b>: <br/> This member can be used to modify the currently used <i>TrailingBlanks</i> parameter.</dd> 
<dt>o</dt> 
<dd><b>void useBlanks()</b>: <br/> This member can be used to select blanks to be used when inserting left margins.</dd> 
<dt>o</dt> 
<dd><b>void useTabs(size_t tabWidth = 8)</b>: <br/> This member can be used to select tab-characters to be used when inserting left margins. The second parameter is used to specify the display width of a tab-character.  </dd>
</dl> <h2>STATIC MEMBER FUNCTIONS</h2>
<dl> 
<dt>o</dt> 
<dd><b>size_t leftMargin(std::ostream const &amp;os)</b>: <br/> This member returns the current left margin setting of the <i>OFoldStream</i> object passed to it as its argument. The member defines a <i>std::ostream</i> parameter since in many cases the <i>OFoldStream</i> object will be used in functions themselves defining <i>std::ostream</i> parameters. Internally, the <i>std::ostream</i>’s <i>std::streambuf</i> is down cast to an <i>OFoldBuf</i> and an <i>FBB::Exception</i> exception is thrown if that cast fails.</dd> 
<dt>o</dt> 
<dd><b>size_t rightMargin(std::ostream const &amp;os)</b>: <br/> This member returns the current right margin setting of the <i>OFoldStream</i> object passed to it as its argument. The member’s parameter is down cast in the same way as <i>leftMargin()</i>’s argument: an <i>FBB::Exception</i> exception is thrown if that cast fails.  </dd>
</dl> <h2>EXAMPLE</h2>
<pre>#include &lt;iostream&gt;
#include &lt;string&gt;
#include &lt;bobcat/ofoldstream&gt;
using namespace std;
using namespace FBB;
void margins(ostream &amp;out)
{
    cout &lt;&lt; OFoldStream::leftMargin(out) &lt;&lt; &quot;, &quot; &lt;&lt;
            OFoldStream::rightMargin(out) &lt;&lt; endl;
}
int main()
{
    OFoldStream out(cout, 4, 40);
    out &lt;&lt; lm(4);
    string line;
    while (getline(cin, line))
        out &lt;&lt; line &lt;&lt; ’\n’;
    margins(out);
}
</pre>
 <h2>FILES</h2>
<p><i>bobcat/ofoldstream</i> - defines the class interface</p> <h2>SEE ALSO</h2>
<p><b>bobcat</b>(7), <b>lm</b>(3bobcat), <b>mlm</b>(3bobcat), <b>ofoldbuf</b>(3bobcat)</p> <h2>BUGS</h2>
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
