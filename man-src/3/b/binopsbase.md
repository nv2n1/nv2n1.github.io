---
title: "binopsbase(3)"
name: "binopsbase"
section: "3"
letter: "b"
url: "/docs/linux/man/3-binopsbase/"
description: "BinopsBase – Class template offering class-type binary operators"
---

<p>BinopsBase – Class template offering class-type binary operators</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bobcat/binopsbase&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Classes may overload binary operators. A class named <i>Derived</i> may overload binary operators to suit its own needs. It could, e.g., allow two <i>Derived</i> class objects to be added together, or it could define a shift-operation given a <i>size_t</i> right-hand side (rhs) argument.</p>
<p>The available binary operators are *, /, %, +, -, &lt;&lt;, &gt;&gt;, &amp;, |, and ^ (in this man-page they are generically indicated as the `<i>@</i>’ operator). In addition, overloaded <i>operator&lt;&lt;</i> and <i>operator&gt;&gt;</i> for stream insertion and extraction are frequently defined.</p>
<p>If a class <i>Derived</i> supports copy and/or move construction and if it offers a swap member (<i>void Derived::swap(Derived &amp;rhs)</i>), and is publicly derived from <i>FBB::BinopsBase&lt;Derived&gt;</i> then once <i>Derived</i> defines a member</p>
<pre>    void Class::operator@=(Rhs const &amp;rhs) &amp;&amp;
        </pre><p>defining the compound <i>@</i>-operator for anonymous, temporary <i>Derived</i> objects and a <i>Rhs</i> type for its right-hand side operand the following operators are also available:</p><pre>    Derived &amp;operator@=(Rhs const &amp;rhs) &amp;
    Derived operator@(Derived &amp;&amp;lhs, Rhs const &amp;rhs);
    Derived operator@(Derived const &amp;lhs, Rhs const &amp;rhs);
        </pre>

<p>A similar procedure applies to the insertion and extraction operators. Insertion and extraction operators become available once <i>BinopsBase&lt;Derived&gt;</i> is declared a friend class of <i>Derived</i>. To make the insertion operator available a private member</p>
<pre>    void Derived::insert(std::ostream &amp;out) const
        </pre><p>must then also be defined, inserting the calling object into <i>out</i>. Analogously, to make the extraction operator available a private member</p><pre>    void Derived::extract(std::istream &amp;in)
        </pre><p>must be defined extrating the calling object from <i>in</i>.</p><h2>INHERITS FROM</h2>
<p>--</p> <h2>OVERLOADED OPERATORS</h2>
<p>For each defined <i>Derived &amp;&amp;operator@=(Rhs const &amp;rhs) &amp;&amp;</i>, defined in the class <i>Derived</i> the following operators are automatically also available:</p>
<pre>    Derived operator@(Derived &amp;&amp;lhs, Rhs const &amp;rhs);
    Derived operator@(Derived const &amp;lhs, Rhs const &amp;rhs);
        </pre>
<p>and</p>
<pre>    Derived &amp;operator@=(Rhs const &amp;rhs) &amp;;
        </pre>

<p>The insertion operator becomew available once</p>
<pre>    void Derived::insert(std::ostream &amp;out) const
        </pre><p>(inserting the calling object into <i>out</i>) has been defined. Analogously, the extraction operator becomes available after defining a private member</p><pre>    void Derived::extract(std::istream &amp;in)
        </pre><p>(extracting the calling object from <i>in</i>).</p><h2>FRIEND DECLARATION</h2>
<p>To make the insertion and/or extraction operators available the class <i>Derived</i> must also declare</p>
<pre>    friend FBB::BinopsBase&lt;Derived&gt;;
        </pre>
 <h2>EXAMPLE</h2>
<pre>#include &lt;iostream&gt;
#include &lt;bobcat/binopsbase&gt;
class Demo1: public FBB::BinopsBase&lt;Demo1&gt;
{
    friend FBB::BinopsBase&lt;Demo1&gt;;            // for insert/extract
    public:
        void swap(Demo1 &amp;other)
        {}
        Demo1 &amp;&amp;operator+=(Demo1 const &amp;rhs) &amp;&amp;
        {
            std::cout &lt;&lt; &quot;adding two Demo1 objects\n&quot;;
            return std::move(*this);
        }
//  Explicit definitions take precedence over functions templates
//  instantiated from definitions in bobcat/binopsbase.
//        Demo1 &amp;operator+=(Demo1 const &amp;rhs) &amp;
//        {
//            std::cout &lt;&lt; &quot;adding (self-defined) two Demo1 objects\n&quot;;
//            return *this;
//        }
        Demo1 &amp;&amp;operator-=(Demo1 const &amp;rhs) &amp;&amp;
        {
            std::cout &lt;&lt; &quot;subtracting two Demo1 objects\n&quot;;
            return std::move(*this);
        }
        Demo1 &amp;&amp;operator&lt;&lt;=(Demo1 const &amp;rhs) &amp;&amp;
        {
            std::cout &lt;&lt; &quot;shiftleft on two Demo1 objects\n&quot;;
            return std::move(*this);
        }
        Demo1 &amp;&amp;operator&lt;&lt;=(size_t rhs) &amp;&amp;
        {
            std::cout &lt;&lt; &quot;shiftleft Demo1 object size_t bits\n&quot;;
            return std::move(*this);
        }
        void insert(std::ostream &amp;out) const        // requires friend
        {
            out &lt;&lt; &quot;inerting a Demo1 object\n&quot;;
        }
        void extract(std::istream &amp;in)              // requires friend
        {
            std::cout &lt;&lt; &quot;extracting a Demo1 object\n&quot;;
        }
};
class Demo2: public FBB::BinopsBase&lt;Demo2&gt;
{
    public:
        void swap(Demo2 &amp;other)
        {}
        Demo2 &amp;&amp;operator+=(Demo2 const &amp;rhs) &amp;&amp;
        {
            std::cout &lt;&lt; &quot;adding two Demo2 objects\n&quot;;
            return std::move(*this);
        }
        Demo2 &amp;operator+=(Demo2 const &amp;rhs) &amp;
        {
            std::cout &lt;&lt; &quot;adding (self-defined) two Demo2 objects&quot;;
            return *this;
        }
        Demo2 &amp;&amp;operator^=(Demo2 const &amp;rhs) &amp;&amp;
        {
            std::cout &lt;&lt; &quot;xor-ing two Demo2 objects\n&quot;;
            return std::move(*this);
        }
        Demo2 &amp;&amp;operator|=(Demo2 const &amp;rhs) &amp;&amp;
        {
            std::cout &lt;&lt; &quot;or-ing two Demo2 objects\n&quot;;
            return std::move(*this);
        }
};
int main()
{
    Demo1 d1a, d1b;
    Demo1 d1c = d1a + d1b;
    d1a += d1b;
    d1c = Demo1{} + d1b;
    std::cout &lt;&lt; &quot;Here we are &quot; &lt;&lt; d1c &lt;&lt; ’\n’;
    std::cin &gt;&gt; d1c;
    d1a &lt;&lt;= d1a;
    d1a &lt;&lt;= 5;
    Demo2 d2a, d2b;
    Demo2 d2c = d2a + d2b;
    d2a ^= d2b;
    d2c = Demo2{} ^ d2b;
    d2c = d2c | d2b;
}
</pre>
 <h2>FILES</h2>
<p><i>bobcat/binopsbase</i> - defines the binary operator function templates</p> <h2>SEE ALSO</h2>
<p><b>bobcat/binops</b>(3), <b>bobcat</b>(7)</p> <h2>BUGS</h2>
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
