---
title: "fswap(3)"
name: "fswap"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fswap/"
description: "FBB::fswap – generic template fast swap function"
---

<p>FBB::fswap – generic template fast swap function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bobcat/fswap&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The information stored in objects frequently needs to be swapped. A well-known example is the swapping operation required when implementing an overloaded assignment operator. For example, the generic form of the operator assignment operator is:</p>
<pre>    Class &amp;operator=(Class const &amp;other)
    {
        Class tmp(other);
        swap(tmp);
        return *this;
    }
        </pre>
<p>The swap functionality merely swaps the content of the current object and another object. The standard <i>std::swap</i> function calls the class’s <i>operator=</i> function to swap objects. Newer implementations might use move-operations to increase the speed of the swapping operation, but in both cases some form of the assignment operator must be available. Swapping, however, might be possible when assignment isn’t. Classes having reference data members usually don’t offer assignment operators but swapping might be a well-defined operation.</p>
<p>It is well known that objects can be installed in a block of memory using <i>placement new</i>, using a block of memory the size of the object to construct the object it. This is the foundation of the template function <i>FBB::fswap</i> (fast swap). This swap function merely uses the memory occupied by objects to implement the swapping operation and it may therefore be used with classes having const data members, reference data members, ponters to allocated memory etc, etc. The function simply uses a spare block of memory the size of the object to be swapped. It then uses <b><a href="/docs/linux/man/3-memcpy/">memcpy</a></b>(3) to swap the information contained in the two objects, using the spare block of memory as a placeholder.</p>
<p>Classes may define data members that do not support fast swapping. If such data members can be swapped using either <i>std::swap</i> or their own <i>swap</i> member, then overloaded versions of <i>fswap</i> can be used to fast-swap objects of such classes. Also, classes may inherit from base classes that do not support fast-swapping, but that either offer their own swap members or can be swapped using <i>std::swap</i>. For these cases overloaded versions of <i>fswap</i> are also available. The classes <i>std::string</i> and <i>std::unordered_map</i> are examples of classes whose objects might not be swappable using a fast swap method. Therefore, in practice, classes defining members of such classes should use one of the overloaded <i>fswap</i> functions for swapping their objects.</p> <h2>NAMESPACE</h2>
<p><b>FBB</b> <br/> All constructors, members, operators and manipulators, mentioned in this man-page, are defined in the namespace <b>FBB</b>.</p> <h2>INHERITS FROM</h2>
<p>-</p> <h2>ENUMERATION</h2>
<p>The enumereation <i>SwapMode</i> is used to specify a specific swapping-method:</p>
<dl> 
<dt>o</dt> 
<dd><i>SWAPMEMBER</i> is selected by default, but it can also explicitly be specified. It indicates that selected members are swapped using their own <i>swap</i> member function having prototpype <i>void Type::swap(Type &amp;rhs)</i>.</dd> 
<dt>o</dt> 
<dd><i>STDSWAP</i> can be specified to indicates that selected members should be swapped using <i>std::swap</i>. Specific members not supporting fast swapping can always be swapped using a specific swap-method. E.g., when <i>SWAPMEMBER</i> is selected, but a particular data member does not offer a <i>swap</i>-member, then <i>std::swap</i> can be specified for just that member.</dd>
</dl> <h2>SWAP FUNCTIONS</h2>
<dl> 
<dt>o</dt> 
<dd><b>fswap(Type &amp;lhs, Type &amp;rhs)</b>: <br/> This template function swaps the content of two objects. It can be used with classes having const data members, reference members, pointer members or standard value-typed data members;</dd> 
<dt>o</dt> 
<dd><b>fswap(Type &amp;lhs, Type &amp;rhs, member, ...)</b>: <br/> This function is provided with a list of member names (i.e., members of the class <i>Type</i>) that do not support fast swapping. Those members are swapped using their <i>swap</i> member, while all other members are fast-swapped. When using lists of members, the selected members <i>must</i> be listed in their declaration order or a <i>std::runtime_error</i> exception is generated when the function is used.</dd> 
<dt>o</dt> 
<dd><b>fswap&lt;SwapMode::SWAPMEMBER&gt;(Type &amp;lhs, Type &amp;rhs, member, ...)</b>: <br/> This function acts identically as the previous function, but explicitly specifies its default swapping method.</dd> 
 
<dd>Each of the members specified in the list of members can be specified by their names, in which case the specified swapping method is used. Alternatively <i>stdswap(member)</i> can be used, in which case <i>std::swap</i> is used for swapping <i>member</i>; or <i>swapmember(member)</i> can be used, in which case that <i>member’s swap</i> member function is used for swapping <i>member</i>;</dd> 
<dt>o</dt> 
<dd><b>fswap&lt;SwapMode::STDSWAP&gt;(Type &amp;lhs, Type &amp;rhs, member, ...)</b>: <br/> This function is also provided with a list of member names that do not support fast swapping. Those members are swapped using <i>std::swap</i>. As with the previous function, members can be specified by their names, or <i>stdswap(member)</i> or <i>swapmember(member)</i> can be used;</dd> 
<dt>o</dt> 
<dd><b>fswap[swapMode](&amp;firstMember, Type &amp;lhs, Type &amp;rhs [, member, ...])</b>: <br/> This function’s first argument is the address of <i>Type’s</i> first data member (usually specified as <i>&amp;d_first</i> inside <i>Type’s</i> own <i>swap</i> member). It is used when <i>Type</i> is derived from a base class that itself does not support fast swapping. This function may optionally be provided with a <i>SwapMode</i> template non-type argument (by default SWAPMEMBER is used), and may also be provided with a list of members (optionally using <i>stdswap</i> and <i>swapmember</i>).  </dd>
</dl> <h2>EXAMPLE</h2>
<pre>#include &lt;iostream&gt;
#include &lt;bobcat/fswap&gt;
using namespace FBB;
    // Demo class, members d_v3 and d_v4 cannot be memcpy-fast swapped
    //
class Demo
{
    size_t d_v1;
    size_t d_v2;
    std::string d_v3;
    std::string d_v4;
    size_t d_v5;
    public:
        Demo(size_t value = 0);
        void show(char const *msg);
        void swap(Demo &amp;rhs);
};
Demo::Demo(size_t value)
:
    d_v1(value),
    d_v2(value + 1),
    d_v3(std::to_string(value + 2)),
    d_v4(std::to_string(value + 3)),
    d_v5(value + 4)
{}
    // fast-swap 2 objects, except for d_v3 and d_v4, which are
    // swapped by either std::swap or their own .swap() members
    //
void Demo::swap(Demo &amp;rhs)
{
                        // This is OK, after commenting out the
//  fswap(*this, rhs);  // string members
                        // specifying members that should be swapped
                        // using std::swap. These members MUST be
                        // specified in their class declaration order
    fswap(*this, rhs, d_v3, d_v4);
//  fswap(*this, rhs, d_v4, d_v3);  // this won’t work...
                            // same, explicitly requesting the
                            // swap-mode
//  fswap&lt;SwapMode::SWAPMEMBER&gt;(*this, rhs, d_v3, d_v4);
                            // explicitly requesting another
                            // swap-mode
//  fswap&lt;SwapMode::STDSWAP&gt;(*this, rhs, d_v3, d_v4);
                            // default, starting at a begin-member
                            // NOTE: the example does NOT swap d_v1
//  fswap(&amp;d_v2, *this, rhs, d_v3, d_v4);
                            // use fastswap, but start at the
                            // member d_v1 (use this for derived
                            // classes whose base class do not
                            // support fast swapping.
                            // Before using this example comment
                            // out the class’s std::string members
//  fswap(&amp;d_v1, *this, rhs, d_v3);
                            // same, explicitly requesting the
                            // swap method, swapping all
//  fswap&lt;SwapMode::SWAPMEMBER&gt;(&amp;d_v1, *this, rhs, d_v3, d_v4);
                            // explicitly requesting another
                            // swap-mode
//  fswap&lt;SwapMode::STDSWAP&gt;(&amp;d_v1, *this, rhs, d_v3, d_v4);
                            // use stdswap by default, but not
                            // for d_v4, for which .swap() is
                            // used
//  fswap(&amp;d_v1, *this, rhs, d_v3, swapmember(d_v4));
                             // same
//  fswap&lt;SwapMode::STDSWAP&gt;(&amp;d_v1, *this, rhs, d_v3,
//                                              swapmember(d_v4));
                             // explicitly requesting the already
                             // default swap method is OK
//  fswap(&amp;d_v1, *this, rhs, swapmember(d_v3), stdswap(d_v4));
}
void Demo::show(char const *msg)
{
    std::cout &lt;&lt; msg &lt;&lt; &quot;. &quot; &lt;&lt; d_v1 &lt;&lt;
                    &quot;, &quot; &lt;&lt; d_v2 &lt;&lt;
                    &quot;, &quot; &lt;&lt; d_v3 &lt;&lt;
                    &quot;, &quot; &lt;&lt; d_v4 &lt;&lt;
                    &quot;, &quot; &lt;&lt; d_v5 &lt;&lt;
                    ’\n’;
}
using namespace std;
int main()
{
    Demo d1(10);
    Demo d2(20);
    d1.show(&quot;This is d1:&quot;);
    d2.show(&quot;This is d2:&quot;);
    cout &lt;&lt; &quot;swapping...\n&quot;;
    d1.swap(d2);
    d1.show(&quot;This is d1:&quot;);
    d2.show(&quot;This is d2:&quot;);
}
</pre>
 <h2>FILES</h2>
<p><i>bobcat/fswap</i> - defines the class interface</p> <h2>SEE ALSO</h2>
<p><b>bobcat</b>(7), <b><a href="/docs/linux/man/3-memcpy/">memcpy</a></b>(3)</p> <h2>BUGS</h2>
<p>The <i>fswap</i> functions should not be applied mechanically to swap objects of classes having pointer data members defining, e.g., a linked list. Consider a list of four objects like:</p>
<pre>    A -&gt; B -&gt; C -&gt; D
        </pre>
<p>fast-swapping B and C would result in the following corrupted list:</p>
<pre>               +------+
               |      |
    A -&gt; C -+  +-&gt; B -+   +-&gt; D
            |             |
            +-------------+
        </pre>
<p>However, classes implementing a data structure like a linked-list might still benefit from fast swapping operations: by implementing their own swap member they could first use fast swapping to swap the objects, followed by another fast swap to unswap their `next’ pointers.</p>
<p>The <i>fswap</i> function should also not be used for objects defining (back-)pointers to their own data. Consider the following objects using pointers to data and (back-)pointers to the original objects:</p>
<pre>    Before fswapping:
        A                                  B
       +--------+   +-----------+         +--------+   +-----------+
       |        |   |           |         |        |   |           |
     +--&gt; *Aimp------&gt; *A (back)--+     +--&gt; *Bimp------&gt; *B (back)--+
     | |        |   |           | |     | |        |   |           | |
     +--**Aimp  |   +-----------+ |     +--**Bimp  |   +-----------+ |
       +--------+ &lt;---------------+       +--------+ &lt;---------------+
    After fswapping:
                     +-------------------------------+
                  +--|-------------------------------|-+
    +-------------|--|-----------------+             | |
    |   A         |  v                 |   B         | v
    |  +--------+ | +-----------+      |  +--------+ | +-----------+
    |  |        | | |           |      |  |        | | |           |
  +-----&gt; *Bimp---+ |  *A (back)--+    +---&gt; *Aimp---+ |  *B (back)--+
  | |  |        |   |           | |       |        |   |           | |
  | +---**Bimp  |   +-----------+ |    +---**Aimp  |   +-----------+ |
  |    +--------+ &lt;---------------+    |  +--------+ &lt;---------------+
  +------------------------------------+
        </pre><p>After the swap <i>**Bimp</i> should point to <i>Bimp</i>’s address (now at A), but in fact it points to <i>Aimp</i>’s address (now at B). Likewise, the back pointers still point at their original objects rather than at their swapped objects.</p><p>All <i>stream</i> classes define such pointers and can therefore not be swapped using <i>fswap</i>.</p>
<p>The bottom line being that <i>fswap</i> should only be used for self-defined classes for which it can be proven that fast-swapping does not corrupt the values of its pointer data.</p> <h2>BOBCAT PROJECT FILES</h2>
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
