---
title: "stdexperimentalfilesystempathappend(3)"
name: "stdexperimentalfilesystempathappend"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stdexperimentalfilesystempathappend/"
description: "std::experimental::filesystem::path::append, – std::experimental::filesystem::path::append,"
---

<p>std::experimental::filesystem::path::append, &#8211; std::experimental::filesystem::path::append,</p>
<h2>Synopsis</h2>
<pre><code>path &amp;operator/=(const path &amp;p);
(1)(filesystem TS)
    template &lt;class Source&gt;
    (2)(filesystem TS)
        path &amp;
        operator/=(const Source &amp;source);
template &lt;class Source&gt;
(3)(filesystem TS)
    path &amp;append(const Source &amp;source);
template &lt;class InputIt&gt;
(4)(filesystem TS)
    path &amp;append(InputIt first, InputIt last);</code></pre>
<p>1)&nbsp;First, appends the preferred directory separator to this, except if any of the<br/>
following conditions is true:<br/>
*&nbsp;the separator would be redundant&nbsp;(*this already ends with a separator)<br/>
*&nbsp;*this is empty, or adding it would turn a relative path to an absolute path in<br/>
some other way<br/>
*&nbsp;p is an empty path.<br/>
*&nbsp;p.native()&nbsp;begins with a directory separator.<br/>
Then, appends p.native()&nbsp;to the pathname maintained by&nbsp;*this<br/>
2,3)&nbsp;Same as&nbsp;<code>(1)</code>, but accepts any std::basic_string, null-terminated multicharacter<br/>
string, or an input iterator pointing to a null-terminated multicharacter sequence.<br/>
4)&nbsp;Same as&nbsp;<code>(1)</code>, but accepts any iterator pair that designates a multicharacter<br/>
string. </p>
<h2>Parameters</h2>
<p>p&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&#8211; pathname to append<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;std::basic_string, null-terminated multicharacter string, or an input<br/>
source&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&#8211; iterator pointing to a null-terminated multicharacter sequence, which<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;represents a path name&nbsp;(either in portable or in native format)<br/>
first, last&nbsp;&nbsp;&#8211; pair of LegacyInputIterators that specify a multicharacter sequence<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;that represents a path name</p>
<h2>Type requirements</h2>
<p>&#8211;<br/>
InputIt must meet the requirements of LegacyInputIterator.<br/>
&#8211;<br/>
The value type of InputIt must be one of the encoded character types&nbsp;(char, wchar_t,<br/>
char16_t and char32_t)</p>
<h2>Return value</h2>
<p>*this </p>
<h2>Exceptions</h2>
<p>May throw filesystem_error on underlying OS API errors or std::bad_alloc if memory<br/>
allocation fails.</p>
<h2>Example</h2>
<p>// Run this code #include &lt;iostream&gt;</p>
<p>#include &lt;experimental/filesystem&gt;</p>
<p>namespace fs = std::experimental::filesystem;</p>
<p>int main()<br/>
{<br/>
    fs::path p1 = &quot;C:&quot;;<br/>
    p1 /= &quot;Users&quot;; // does not insert a separator<br/>
                   // &quot;C:Users&quot; is a relative path in Windows<br/>
                   // adding directory separator would turn it to an absolute path<br/>
    std::cout &lt;&lt; &quot;\&quot;C:\&quot; / \&quot;Users\&quot; == &quot; &lt;&lt; p1 &lt;&lt; &#8216;
&#8217;;<br/>
    p1 /= &quot;batman&quot;; // inserts fs::path::preferred_separator, &#8216;\&#8217; on Windows<br/>
    std::cout &lt;&lt; &quot;\&quot;C:\&quot; / \&quot;Users\&quot; / \&quot;batman\&quot; == &quot; &lt;&lt; p1 &lt;&lt; &#8216;
&#8217;;<br/>
}</p>
<h2>Possible output:</h2>
<p>&nbsp;&quot;C:&quot;&nbsp;/&nbsp;&quot;Users&quot;&nbsp;==&nbsp;&quot;C:Users&quot;<br/>
&nbsp;&quot;C:&quot;&nbsp;/&nbsp;&quot;Users&quot;&nbsp;/&nbsp;&quot;batman&quot;&nbsp;==&nbsp;&quot;C:Usersatman&quot;</p>
<h2>See also</h2>
<pre><code>concat     concatenates two paths without introducing a directory separator
operator+= (public member function)
operator/  concatenates two paths with a directory separator
(function)
</code></pre>
