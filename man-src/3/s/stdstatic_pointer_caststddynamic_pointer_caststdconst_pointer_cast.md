---
title: "stdstatic_pointer_caststddynamic_pointer_caststdconst_pointer_cast(3)"
name: "stdstatic_pointer_caststddynamic_pointer_caststdconst_pointer_cast"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stdstatic_pointer_caststddynamic_pointer_caststdconst_pointer_cast/"
description: "std::static_pointer_cast,std::dynamic_pointer_cast,std::const_pointer_cast, – std::static_pointer_cast,std::dynamic_pointer_cast,std::const_pointer_cast,"
---

<p>std::static_pointer_cast,std::dynamic_pointer_cast,std::const_pointer_cast, &#8211; std::static_pointer_cast,std::dynamic_pointer_cast,std::const_pointer_cast,</p>
<h2>Synopsis</h2>
<pre><code>Defined in header&lt;memory&gt;
    template &lt;class T, class U&gt;
    std::shared_ptr&lt;T&gt; static_pointer_cast(const std::shared_ptr&lt;U&gt; &amp;(1)(since C++ 11)
                                               r) noexcept;
template &lt;class T, class U&gt;
std::shared_ptr&lt;T&gt; static_pointer_cast(std::shared_ptr&lt;U&gt; &amp;&amp;r)(2)(since C++ 20)
    noexcept;
template &lt;class T, class U&gt;
std::shared_ptr&lt;T&gt; dynamic_pointer_cast(const std::shared_ptr&lt;U&gt; &amp;(3)(since C++ 11)
                                            r) noexcept;
template &lt;class T, class U&gt;
std::shared_ptr&lt;T&gt; dynamic_pointer_cast(std::shared_ptr&lt;U&gt; &amp;&amp;r)(4)(since C++ 20)
    noexcept;
template &lt;class T, class U&gt;
std::shared_ptr&lt;T&gt; const_pointer_cast(const std::shared_ptr&lt;U&gt; &amp;r(5)(since C++ 11)
                                          ) noexcept;
template &lt;class T, class U&gt;
std::shared_ptr&lt;T&gt; const_pointer_cast(std::shared_ptr&lt;U&gt; &amp;&amp;r)(6)(since C++ 20)
    noexcept;
template &lt;class T, class U&gt;
std::shared_ptr&lt;T&gt; reinterpret_pointer_cast(const(7)(since C++ 17)
                                                std::shared_ptr&lt;U&gt; &amp;r) noexcept;
template &lt;class T, class U&gt;
std::shared_ptr&lt;T&gt; reinterpret_pointer_cast(std::shared_ptr&lt;U&gt; &amp;&amp; (8)(since C++ 20)
                                                                      r) noexcept;</code></pre>
<p>Creates a new instance of std::shared_ptr whose stored pointer is obtained from r&#8217;s<br/>
stored pointer using a cast expression.<br/>
If r is empty, so is the new shared_ptr&nbsp;(but its stored pointer is not necessarily<br/>
null). Otherwise, the new shared_ptr will share ownership with the initial value of<br/>
r, except that it is empty if the dynamic_cast performed by dynamic_pointer_cast<br/>
returns a null pointer.<br/>
Let Y be typename std::shared_ptr&lt;T&gt;::element_type, then the resulting<br/>
std::shared_ptr&#8217;s stored pointer will be obtained by evaluating, respectively:<br/>
1-2)&nbsp;static_cast&lt;Y*&gt;(r.get()).<br/>
3-4)&nbsp;dynamic_cast&lt;Y*&gt;(r.get())&nbsp;(If the result of the dynamic_cast is a null pointer<br/>
value, the returned shared_ptr will be empty.)<br/>
5-6)&nbsp;const_cast&lt;Y*&gt;(r.get()).<br/>
7-8)&nbsp;reinterpret_cast&lt;Y*&gt;(r.get())<br/>
The behavior of these functions is undefined unless the corresponding cast from U*<br/>
to T*&nbsp;is well formed:<br/>
1-2)&nbsp;The behavior is undefined unless static_cast&lt;T*&gt;((U*)nullptr)&nbsp;is well formed.<br/>
3-4)&nbsp;The behavior is undefined unless dynamic_cast&lt;T*&gt;((U*)nullptr)&nbsp;is well formed.<br/>
5-6)&nbsp;The behavior is undefined unless const_cast&lt;T*&gt;((U*)nullptr)&nbsp;is well formed.<br/>
7-8)&nbsp;The behavior is undefined unless reinterpret_cast&lt;T*&gt;((U*)nullptr)&nbsp;is well<br/>
formed.<br/>
After calling the rvalue overloads&nbsp;(2,4,6,8), r is empty and r.get()<br/>
==&nbsp;nullptr, except that r is not modified for dynamic_pointer_cast&nbsp;<code>(4)</code>&nbsp;<i>(since C++20)</i><br/>
if the dynamic_cast fails. </p>
<h2>Parameters</h2>
<p>r &#8211; The pointer to convert</p>
<h2>Notes</h2>
<p>The expressions std::shared_ptr&lt;T&gt;(static_cast&lt;T*&gt;(r.get())),<br/>
std::shared_ptr&lt;T&gt;(dynamic_cast&lt;T*&gt;(r.get()))&nbsp;and<br/>
std::shared_ptr&lt;T&gt;(const_cast&lt;T*&gt;(r.get()))&nbsp;might seem to have the same effect, but<br/>
they all will likely result in undefined behavior, attempting to delete the same<br/>
object twice! </p>
<h2>Possible implementation</h2>
<h2>First version</h2>
<p>template&lt;&nbsp;class T, class U&nbsp;&gt;<br/>
std::shared_ptr&lt;T&gt;&nbsp;static_pointer_cast(&nbsp;const std::shared_ptr&lt;U&gt;&amp;&nbsp;r&nbsp;)&nbsp;noexcept<br/>
{<br/>
&nbsp;auto p&nbsp;=&nbsp;static_cast&lt;typename std::shared_ptr&lt;T&gt;::element_type*&gt;(r.get());<br/>
&nbsp;return std::shared_ptr&lt;T&gt;(r, p);<br/>
}</p>
<h2>Second version</h2>
<p>template&lt;&nbsp;class T, class U&nbsp;&gt;<br/>
std::shared_ptr&lt;T&gt;&nbsp;dynamic_pointer_cast(&nbsp;const std::shared_ptr&lt;U&gt;&amp;&nbsp;r&nbsp;)&nbsp;noexcept<br/>
{<br/>
&nbsp;if&nbsp;(auto p&nbsp;=&nbsp;dynamic_cast&lt;typename std::shared_ptr&lt;T&gt;::element_type*&gt;(r.get()))&nbsp;{<br/>
&nbsp;&nbsp;return std::shared_ptr&lt;T&gt;(r, p);<br/>
&nbsp;}&nbsp;else&nbsp;{<br/>
&nbsp;&nbsp;return std::shared_ptr&lt;T&gt;();<br/>
&nbsp;}<br/>
}<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Third version<br/>
template&lt;&nbsp;class T, class U&nbsp;&gt;<br/>
std::shared_ptr&lt;T&gt;&nbsp;const_pointer_cast(&nbsp;const std::shared_ptr&lt;U&gt;&amp;&nbsp;r&nbsp;)&nbsp;noexcept<br/>
{<br/>
&nbsp;auto p&nbsp;=&nbsp;const_cast&lt;typename std::shared_ptr&lt;T&gt;::element_type*&gt;(r.get());<br/>
&nbsp;return std::shared_ptr&lt;T&gt;(r, p);<br/>
}<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Fourth version<br/>
template&lt;&nbsp;class T, class U&nbsp;&gt;<br/>
std::shared_ptr&lt;T&gt;&nbsp;reinterpret_pointer_cast(&nbsp;const std::shared_ptr&lt;U&gt;&amp;&nbsp;r&nbsp;)&nbsp;noexcept<br/>
{<br/>
&nbsp;auto p&nbsp;=&nbsp;reinterpret_cast&lt;typename std::shared_ptr&lt;T&gt;::element_type*&gt;(r.get());<br/>
&nbsp;return std::shared_ptr&lt;T&gt;(r, p);<br/>
}</p>
<h2>Example</h2>
<p>// Run this code </p>
<pre><code>#include &lt;iostream&gt;
#include &lt;memory&gt;
struct Base
{
    int a;
    virtual void f() const
    {
        std::cout &lt;&lt; &quot;I am base!
&quot;;
    }
    virtual ~Base()
    {
    }
};
struct Derived : Base
{
    void f() const override
    {
        std::cout &lt;&lt; &quot;I am derived!
&quot;;
    }
    ~Derived()
    {
    }
};
int main()
{
    auto basePtr = std::make_shared&lt;Base&gt;();
    std::cout &lt;&lt; &quot;Base pointer says: &quot;;
    basePtr-&gt;f();
    auto derivedPtr = std::make_shared&lt;Derived&gt;();
    std::cout &lt;&lt; &quot;Derived pointer says: &quot;;
    derivedPtr-&gt;f();
    // static_pointer_cast to go up class hierarchy
    basePtr = std::static_pointer_cast&lt;Base&gt;(derivedPtr);
    std::cout &lt;&lt; &quot;Base pointer to derived says: &quot;;
    basePtr-&gt;f();
    // dynamic_pointer_cast to go down/across class hierarchy
    auto downcastedPtr = std::dynamic_pointer_cast&lt;Derived&gt;(basePtr);
    if (downcastedPtr) {
        std::cout &lt;&lt; &quot;Downcasted pointer says: &quot;;
        downcastedPtr-&gt;f();
    }
    // All pointers to derived share ownership
    std::cout &lt;&lt; &quot;Pointers to underlying derived: &quot;
              &lt;&lt; derivedPtr.use_count()
              &lt;&lt; &quot;
&quot;;
}
</code></pre>
<h2>Output:</h2>
<p>&nbsp;Base pointer says: I am base!<br/>
&nbsp;Derived pointer says: I am derived!<br/>
&nbsp;Base pointer to derived says: I am derived!<br/>
&nbsp;Downcasted pointer says: I am derived!<br/>
&nbsp;Pointers to underlying derived: 3</p>
<h2>See also</h2>
<p>constructor&nbsp;&nbsp;&nbsp;constructs new shared_ptr<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>(public member function)</i> </p>
