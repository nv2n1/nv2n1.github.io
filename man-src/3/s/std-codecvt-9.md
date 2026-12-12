---

title: "std-codecvt-9(3)"
name: "std-codecvt-9"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-codecvt-9/"
description: "std::wstring_convert<Codecvt,Elem,Wide_alloc,Byte_alloc>::converted – std::wstring_convert<Codecvt,Elem,Wide_alloc,Byte_alloc>::converted"
---

<p> std::wstring_convert&lt;Codecvt,Elem,Wide_alloc,Byte_alloc&gt;::converted &#8211; std::wstring_convert&lt;Codecvt,Elem,Wide_alloc,Byte_alloc&gt;::converted</p>
<h2>Synopsis</h2>
<p>Defined in header &lt;locale&gt;<br/>
std::size_t converted() const; <i>(until C++14)</i><br/>
std::size_t converted() const noexcept; <i>(since C++14)</i> </p>
<p>Returns the number of source characters that were processed by the most recent from_bytes() or to_bytes(). </p>
<h2>Return value</h2>
<p>The number of characters consumed by the most recent conversion operation. </p>
<h2>Example</h2>
<p> // Run this code </p>
<p>&nbsp;&nbsp;#include &lt;iostream&gt;<br/>
&nbsp;&nbsp;#include &lt;string&gt;<br/>
&nbsp;&nbsp;#include &lt;locale&gt;<br/>
&nbsp;&nbsp;#include &lt;codecvt&gt;<br/>
&nbsp;&nbsp;int main()<br/>
&nbsp;&nbsp;{<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;std::string utf8 = u8&quot;z\u00df\u6c34\U0001d10b&quot;; // or u8&quot;zß水&quot;<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;// or &quot;\x7a\xc3\x9f\xe6\xb0\xb4\xf0\x9d\x84\x8b&quot;;<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;std::cout &lt;&lt; &quot;original UTF-8 string size: &quot; &lt;&lt; utf8.size() &lt;&lt; &#8216;\n&#8217;; </p>
<p>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;// the UTF-8 &#8211; UTF-32 standard conversion facet<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;std::wstring_convert&lt;std::codecvt_utf8&lt;char32_t&gt;, char32_t&gt; cvt; </p>
<p>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;// UTF-8 to UTF-32<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;std::u32string utf32 = cvt.from_bytes(utf8);<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;std::cout &lt;&lt; &quot;UTF-32 string size: &quot; &lt;&lt; utf32.size() &lt;&lt; &#8216;\n&#8217;;<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;std::cout &lt;&lt; &quot;converted() == &quot; &lt;&lt; cvt.converted() &lt;&lt; &#8216;\n&#8217;;<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;// UTF-32 to UTF-8<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;utf8 = cvt.to_bytes(utf32);<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;std::cout &lt;&lt; &quot;new UTF-8 string size: &quot; &lt;&lt; utf8.size() &lt;&lt; &#8216;\n&#8217;;<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;std::cout &lt;&lt; &quot;converted() == &quot; &lt;&lt; cvt.converted() &lt;&lt; &#8216;\n&#8217;;<br/>
&nbsp;&nbsp;} </p>
<h2>Output:</h2>
<p>&nbsp;&nbsp;original UTF-8 string size: 10<br/>
&nbsp;&nbsp;UTF-32 string size: 4<br/>
&nbsp;&nbsp;converted() == 10<br/>
&nbsp;&nbsp;new UTF-8 string size: 10<br/>
&nbsp;&nbsp;converted() == 4 </p>
<h2>See also</h2>
<p>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;converts a wide string into a byte string<br/>
to_bytes <i>(public member function)</i><br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;converts a byte string into a wide string<br/>
from_bytes <i>(public member function)</i> </p>
