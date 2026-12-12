---

title: "std-codecvt-5(3)"
name: "std-codecvt-5"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-codecvt-5/"
description: "std::wbuffer_convert<Codecvt,Elem,Tr>::rdbuf – std::wbuffer_convert<Codecvt,Elem,Tr>::rdbuf"
---

<p> std::wbuffer_convert&lt;Codecvt,Elem,Tr&gt;::rdbuf &#8211; std::wbuffer_convert&lt;Codecvt,Elem,Tr&gt;::rdbuf</p>
<h2>Synopsis</h2>
<p>Defined in header &lt;locale&gt;<br/>
std::streambuf* rdbuf() const; <b>(1)</b><br/>
std::streambuf* rdbuf( std::streambuf* bytebuf ); <b>(2)</b> </p>
<p>1) returns the pointer to the underlying byte stream<br/>
2) replaces the associated byte stream with bytebuf . </p>
<h2>Return value</h2>
<p>1) the current underlying byte stream<br/>
2) the previous byte stream </p>
<h2>Example</h2>
<p> // Run this code </p>
<p>&nbsp;&nbsp;#include &lt;iostream&gt;<br/>
&nbsp;&nbsp;#include &lt;sstream&gt;<br/>
&nbsp;&nbsp;#include &lt;locale&gt;<br/>
&nbsp;&nbsp;#include &lt;codecvt&gt;<br/>
&nbsp;&nbsp;int main()<br/>
&nbsp;&nbsp;{<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;// convert UTF-8 to UCS4<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;std::stringbuf utf8buf(u8&quot;z\u00df\u6c34\U0001d10b&quot;); // or u8&quot;zß水&quot;<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;// or &quot;\x7a\xc3\x9f\xe6\xb0\xb4\xf0\x9d\x84\x8b&quot;;<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;std::wbuffer_convert&lt;std::codecvt_utf8&lt;wchar_t&gt;&gt; conv(&amp;utf8buf);<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;std::wistream ucsbuf(&amp;conv);<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;std::cout &lt;&lt; &quot;Reading from a UTF-8 stringbuf via wbuffer_convert:\n&quot;;<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;for(wchar_t c; ucsbuf.get(c); )<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;std::cout &lt;&lt; std::hex &lt;&lt; std::showbase &lt;&lt; c &lt;&lt; &#8216;\n&#8217;; </p>
<p>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;// reuse the same wbuffer_convert to handle UCS4 to UTF-8 output<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;conv.rdbuf(std::cout.rdbuf());<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;std::wostream out(&amp;conv);<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;std::cout &lt;&lt; &quot;Sending UCS4 data to std::cout via wbuffer_convert:\n&quot;;<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;out &lt;&lt; L&quot;z\u00df\u6c34\U0001d10b\n&quot;;<br/>
&nbsp;&nbsp;} </p>
<h2>Output:</h2>
<p>&nbsp;&nbsp;Reading from a UTF-8 stringbuf via wbuffer_convert:<br/>
&nbsp;&nbsp;0x7a<br/>
&nbsp;&nbsp;0xdf<br/>
&nbsp;&nbsp;0x6c34<br/>
&nbsp;&nbsp;0x1d10b<br/>
&nbsp;&nbsp;Sending UCS4 data to std::cout via wbuffer_convert:<br/>
&nbsp;&nbsp;zß水 </p>
<h2>See also</h2>
<p>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;constructs a new wbuffer_convert<br/>
constructor <i>(public member function)</i> </p>
