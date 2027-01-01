---
title: "ofoldbuf(3)"
name: "ofoldbuf"
section: "3"
letter: "o"
url: "/docs/linux/man/3-ofoldbuf/"
description: "FBB::OFoldBuf – Folds long lines written to ostream"
---

<p>FBB::OFoldBuf – Folds long lines written to ostream</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bobcat/ofoldbuf&gt;
Linking option: -lbobcat</code></pre><h2>DESCRIPTION</h2>
<p><b>FBB::OFoldBuf</b> is a specialization of <i>FBB::OFilterBuf</i> folding long lines written to an <i>std::ostream</i> object. The <i>OFoldBuf</i> writes the (folded) lines to a second <i>ostream</i> (the <i>destination stream</i> which is either used by or opened by the <i>OFoldBuf</i> object).</p>
<p>Internally the <i>OFoldBuf</i> defines its actions using a little finite state automation distinguishing three states (INDENT, WS and NON_WS) and three character categories (<i>\n</i>, other white space characters (space), and non-space characters). The nine combinations resulting from these two sets are discussed below.</p>
<p><i>OFoldBuf</i> objects will never fold lines in the middle of series of non-blank characters (called a `word’ below) but will always break a line at a white space character. The resulting lines will always appear to the right of a configurable left margin and to the left of a configurable right margin. There is a somewhat pathological exception to this: if a word is too long to fit in between the margins then the word will exceed the right hand margin.</p>
<p>The indentation used for the left margins is configurable to either blanks (the default) or tabs. When tabs are used the width of a tab character is configurable, using a default of 8 positions in the destination stream.</p>
<p>What follows is a description of the <i>Finite State Automaton</i> (FSA) defining what happens when various character types appear at its three states. The phrase `... is written’ means that the described information is written to the <i>ostream</i> used or opened by the <i>OFoldBuf</i> object. <i>OFoldBuf</i>’s initial state is <i>INDENT</i>:</p>

<table> <tr> <td>State</td> <td>char.</td> <td>description</td> </tr> <tr> </tr> <tr> <td>INDENT</td> <td>\n</td> <td>a new line character is written</td> </tr> <tr> <td></td> <td>space</td> <td>the indentation is set;</td> </tr> <tr> <td></td> <td></td> <td>the space character is added to the indentation;</td> </tr> <tr> <td></td> <td></td> <td>next state: WS</td> </tr> <tr> <td></td> <td>non-ws</td> <td>the character is added to the currently stored word;</td> </tr> <tr> <td></td> <td></td> <td>next state: NON_WS</td> </tr> <tr> </tr> <tr> <td>WS</td> <td>\n</td> <td>a new line character is written;</td> </tr> <tr> <td></td> <td></td> <td>stored white-space is erased;</td> </tr> <tr> <td></td> <td></td> <td>next state: INDENT</td> </tr> <tr> <td></td> <td>space</td> <td>white space character is added to the currently</td> </tr> <tr> <td></td> <td></td> <td>stored space characters;</td> </tr> <tr> <td></td> <td>non-ws</td> <td>the character is added to the currently stored word;</td> </tr> <tr> <td></td> <td></td> <td>next state: NON_WS</td> </tr> <tr> </tr> <tr> <td>NON_WS</td> <td>\n</td> <td>stored white space and word are written;</td> </tr> <tr> <td></td> <td></td> <td>a new line is written;</td> </tr> <tr> <td></td> <td></td> <td>next state: INDENT</td> </tr> <tr> <td></td> <td>space</td> <td>stored white space and word are written;</td> </tr> <tr> <td></td> <td></td> <td>white space character is added to the currently</td> </tr> <tr> <td></td> <td></td> <td>stored space characters;</td> </tr> <tr> <td></td> <td></td> <td>next state: WS</td> </tr> <tr> <td></td> <td>non-ws</td> <td>the character is added to the currently stored word;</td> </tr> <tr> </tr> <tr> </tr>
</table>
 <h2>NAMESPACE</h2>
<p><b>FBB</b> <br/> All constructors, members, operators and manipulators, mentioned in this man-page, are defined in the namespace <b>FBB</b>.</p> <h2>INHERITS FROM</h2>
<p><i>FBB::OFilterBuf</i></p> <h2>ENUMERATION</h2>
<p>The enumeration <i>TabsOrBlanks</i> is used to select tabs or blanks when writing the indentation. The default is blanks. When tabs are selected the display width of tabs characters can be configured as well (using the default of 8 positions for each tab-character). The enumeration has two values:</p>
<dl> 
<dt>o</dt> 
<dd><b>BLANKS</b>: <br/> The default, indicating that the left margin is specified and written as a number of blanks;</dd> 
<dt>o</dt> 
<dd><b>TABS</b>: <br/> Indicating that the left margin is specified and written as a number of tab-characters.  </dd>
</dl>
<p>The enumeration <i>TrailingBlanks</i> is used to configure the <i>OFoldBuf</i> object with respect to any trailing blanks that may appear on the final line. These trailing blanks can appear on the final line it it is not properly terminated with a newline character but instead ends in white space. By default these white space characters are ignored, but they may be kept as well. The enumeration has two values:</p>
<dl> 
<dt>o</dt> 
<dd><b>IGNORE_TRAILING_BLANKS</b>: <br/> This indicates that trailing blanks appearing at the final line if it is not terminated by a newline should not be written to the destination <i>std::ostream</i>. This is the default used by <i>OFoldBuf</i> objects.</dd> 
<dt>o</dt> 
<dd><b>KEEP_TRAILING_BLANKS</b>: <br/> This indicates that trailing blanks at the final line if it is not terminated by a newline should be written to the destination <i>std::ostream</i>  </dd>
</dl> <h2>CONSTRUCTORS</h2>
<dl> 
<dt>o</dt> 
<dd><b>OFoldBuf(size_t leftIndent = 0, size_t rightMargin = 80,</b> <b>TabsOrBlanks tob = BLANKS,</b> <b>TrailingBlanks tb = IGNORE_TRAILING_BLANKS)</b>: <br/> This constructor initializes an <i>OFoldBuf</i> object but does not associate it with a destination stream. It can also be used as the default constructor.</dd> 
<dt>o</dt> 
<dd><b>OFoldBuf(char const *fname,</b> <b>size_t leftIndent = 0, size_t rightMargin = 80,</b> <b>TabsOrBlanks tob = BLANKS,</b> <b>TrailingBlanks tb = IGNORE_TRAILING_BLANKS)</b>: <br/> This constructor initializes an <i>OFoldBuf</i> object and opens (using <i>std::ios::out</i>) the destination stream using the name specified as its <i>fname</i> argument.</dd> 
<dt>o</dt> 
<dd><b>OFoldBuf(std::ostream &amp;stream,</b> <b>size_t leftIndent = 0, size_t rightMargin = 80,</b> <b>TabsOrBlanks tob = BLANKS,</b> <b>TrailingBlanks tb = IGNORE_TRAILING_BLANKS)</b>: <br/> This constructor initializes an <i>OFoldBuf</i> object and uses as its destination stream the <i>std::ostream stream</i>.  </dd>
</dl>
<p>The destructor writes any buffered information to the destination stream and will then flush the destination stream.</p>
<p>Copy and move constructors (and assignment operators) are not available.</p> <h2>MEMBER FUNCTIONS</h2>
<p>All members of <b>FBB::OFilterBuf</b>, in particular its <i>out()</i> and <i>reset</i> members are available, as <b>FBB::OFoldBuf</b> inherits from this class.</p>
<dl> 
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
<dd><b>size_t leftMargin(std::ostreambuf const *buffer)</b>: <br/> This member returns the current left margin setting of the <i>OFoldBuf</i> object passed to it as its argument. The member defines a <i>std::streambuf</i> parameter which is down cast to an <i>OFoldBuf</i> and an <i>FBB::Exception</i> exception is thrown if that cast fails.</dd> 
<dt>o</dt> 
<dd><b>size_t rightMargin(std::ostreambuf const *buffer)</b>: <br/> This member returns the current right margin setting of the <i>OFoldBuf</i> object passed to it as its argument. The member’s parameter is down cast in the same way as <i>leftMargin()</i>’s argument: an <i>FBB::Exception</i> exception is thrown if that cast fails.  </dd>
</dl> <h2>EXAMPLE</h2>
<pre>    #include &lt;iostream&gt;
    #include &lt;ostream&gt;
    #include &lt;string&gt;
    #include &lt;bobcat/ofoldbuf&gt;
    using namespace std;
    using namespace FBB;
    int main()
    {
        OFoldBuf fb(cout, 4, 40);
        ostream out(&amp;fb);
        out &lt;&lt; lm(4);
        string line;
        while (getline(cin, line))
            out &lt;&lt; line &lt;&lt; ’\n’;
    }
        </pre>
 <h2>FILES</h2>
<p><i>bobcat/ofoldbuf</i> - defines the class interface</p> <h2>SEE ALSO</h2>
<p><b>bobcat</b>(7), <b>lm</b>(3bobcat), <b>mlm</b>(3bobcat), <b>ofilterbuf</b>(3bobcat), <b>ofoldstream</b>(3bobcat)</p> <h2>BUGS</h2>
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
