---
title: "binops(3)"
name: "binops"
section: "3"
letter: "b"
url: "/docs/linux/man/3-binops/"
description: "binops – Template functions for class-type binary operators"
---

<p>binops – Template functions for class-type binary operators</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;utility&gt;
#include &lt;bobcat/typetrait&gt;
#include &lt;bobcat/binops&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Classes can overload binary operators. A class named <i>Class</i> may overload these binary operators to suit its own needs, allowing, e.g., two <i>Class</i> type objects to be added after overloading <i>operator+</i>. Operators for the binary operators *, /, %, +, -, &lt;&lt;, &gt;&gt;, &amp;, |, and ^ (in this man-page they are generically indicated as the `<i>@</i>’ operator) can be overloaded by defining the <i>operator@</i> function.</p>
<p>If a class supports copy construction and if it offers binary assignment operators (i.e., it offers members of the form <i>operator@=</i>), then the matching binary operators can all be implemented identically. The <i>move-aware</i> <i>Class &amp;operator@(Class &amp;&amp;lhs, Class const &amp;rhs)</i> is easily implemented in terms of <i>operator@=</i> (note that the class itself doesn’t have to be `move-aware’ to define this function). The move-aware binary operator one requires a one line implementation, and as its implementation never changes it could safely be defined <i>inline</i>:</p>
<pre>Class operator@(Class &amp;&amp;lhs, Class const &amp;rhs)
{
    return std::move(std::move(lhs) @= rhs);
}
        </pre><p>The traditional binary operator can be implemented using its standard form:</p><pre>Class operator@(Class const &amp;lhs, Class const &amp;rhs)
{
    Class tmp(lhs);
    tmp @= rhs;
    return tmp;
}
        </pre><p>The implementation in <i>bobcat/binops</i> is slightly more complex as it allows from lhs or rhs promotions.</p><p>As the binary operators can all be implemented alike their definitions are perfectly suited for templates: A class offering a particular <i>operator@=</i> then automatically also offers the matching binary operators after including <i>bobcat/binops</i>. Since the binary function templates are not instantiated until used their definitions can be processed by the compiler even if a class implements only a subset of the available binary assignment operators.</p> <h2>NAMESPACE</h2>
<p>The binary operator functions templates in <i>bobcat/binops</i> are <i>not</i> implemented in a particular namespace. This allows sources to include <i>bobcat/binops</i> in multiple namespaces.</p>
<p>If <i>bobcat/binops</i> is to be used in multiple namespaces then the include safeguard (using the identifier <i>INCLUDED_BOBCAT_BINOPS_</i>) must be suppressed between inclusions of <i>bobcat/binops</i> in different namespaces.</p>
<p>E.g., to make the binary operator function templates available in a source file using the <i>namespace FBB</i> and in a source file using the default namespace the following scheme can be used:</p>
<pre>#include &lt;utility&gt;              // ensure std::move is available
#include &lt;bobcat/typetrait&gt;     // required by binops
namespace MY_NAMESPACE
{
    #include &lt;bobcat/binops&gt;    // binary operators available in MY_NAMESPACE
}
#undef INCLUDED_BOBCAT_BINOPS_  // suppress the include guard
#include &lt;bobcat/binops&gt;        // read binops again so the binary
                                // operators can be used in the
                                // default namespace as well
    </pre>
 <h2>INHERITS FROM</h2>
<p>-</p> <h2>OVERLOADED OPERATORS</h2>
<p>The function templates in <i>bobcat/binops</i> implement all arithmetic binary operators, both move-aware and the traditional binary operators, expecting constant lvalue references. They can be used if the matching binary assignment operators were implemented in the classes for which the templates must be instantiated. The following operators are available:</p>
<p>Move-aware operators, using temporary objects for its left-hand side operands:</p>
<dl> 
<dt>o</dt> 
<dd><b>Class operator*(Class &amp;&amp;lhs, Class const &amp;rhs)</b>:</dd> 
<dt>o</dt> 
<dd><b>Class operator/(Class &amp;&amp;lhs, Class const &amp;rhs)</b>:</dd> 
<dt>o</dt> 
<dd><b>Class operator%(Class &amp;&amp;lhs, Class const &amp;rhs)</b>:</dd> 
<dt>o</dt> 
<dd><b>Class operator+(Class &amp;&amp;lhs, Class const &amp;rhs)</b>:</dd> 
<dt>o</dt> 
<dd><b>Class operator-(Class &amp;&amp;lhs, Class const &amp;rhs)</b>:</dd> 
<dt>o</dt> 
<dd><b>Class operator&lt;&lt;(Class &amp;&amp;lhs, Class const &amp;rhs)</b>:</dd> 
<dt>o</dt> 
<dd><b>Class operator&gt;&gt;(Class &amp;&amp;lhs, Class const &amp;rhs)</b>:</dd> 
<dt>o</dt> 
<dd><b>Class operator&amp;(Class &amp;&amp;lhs, Class const &amp;rhs)</b>:</dd> 
<dt>o</dt> 
<dd><b>Class operator|(Class &amp;&amp;lhs, Class const &amp;rhs)</b>:</dd> 
<dt>o</dt> 
<dd><b>Class operator^(Class &amp;&amp;lhs, Class const &amp;rhs)</b>:  </dd>
</dl>
<p>`Traditional’ operators, using lvalue references to constant objects for its left-hand side operands:</p>
<dl> 
<dt>o</dt> 
<dd><b>Class operator*(Class const &amp;lhs, Class const &amp;rhs)</b>:</dd> 
<dt>o</dt> 
<dd><b>Class operator/(Class const &amp;lhs, Class const &amp;rhs)</b>:</dd> 
<dt>o</dt> 
<dd><b>Class operator%(Class const &amp;lhs, Class const &amp;rhs)</b>:</dd> 
<dt>o</dt> 
<dd><b>Class operator+(Class const &amp;lhs, Class const &amp;rhs)</b>:</dd> 
<dt>o</dt> 
<dd><b>Class operator-(Class const &amp;lhs, Class const &amp;rhs)</b>:</dd> 
<dt>o</dt> 
<dd><b>Class operator&lt;&lt;(Class const &amp;lhs, Class const &amp;rhs)</b>:</dd> 
<dt>o</dt> 
<dd><b>Class operator&gt;&gt;(Class const &amp;lhs, Class const &amp;rhs)</b>:</dd> 
<dt>o</dt> 
<dd><b>Class operator&amp;(Class const &amp;lhs, Class const &amp;rhs)</b>:</dd> 
<dt>o</dt> 
<dd><b>Class operator|(Class const &amp;lhs, Class const &amp;rhs)</b>:</dd> 
<dt>o</dt> 
<dd><b>Class operator^(Class const &amp;lhs, Class const &amp;rhs)</b>: <br/> The latter group of operators also support promotions.</dd>
</dl> <h2>EXAMPLE</h2>
<pre>#include &lt;iostream&gt;
#include &lt;utility&gt;
#include &lt;bobcat//typetrait&gt;
#include &lt;bobcat/binops&gt;
class Demo
{
    friend std::ostream &amp;operator&lt;&lt;(std::ostream &amp;out, Demo const &amp;demo);
    int d_value;
    public:
        Demo(int value = 0)
        :
            d_value(value)
        {}
        Demo(Demo const &amp;other)
        :
            d_value(other.d_value)
        {
            std::cout &lt;&lt; &quot;Demo CC called\n&quot;;
        }
        Demo &amp;operator+=(Demo const &amp;rhs)
        {
            d_value += rhs.d_value;
            return *this;
        }
};
std::ostream &amp;operator&lt;&lt;(std::ostream &amp;out, Demo const &amp;demo)
{
    return out &lt;&lt; demo.d_value;
}
using namespace std;
int main()
{
    Demo four(4);
    Demo five(5);
    cout &lt;&lt; four + five &lt;&lt; ’\n’ &lt;&lt;
            four + 5 &lt;&lt; ’\n’ &lt;&lt;
            4  + five &lt;&lt; ’\n’;
}
</pre>
 <h2>FILES</h2>
<p><i>bobcat/binops</i> - defines the binary operator function templates</p> <h2>SEE ALSO</h2>
<p><b>bobcat/binopsbase</b>(3) <b>bobcat</b>(7)</p> <h2>BUGS</h2>
<dl> 
<dt>o</dt> 
<dd>The header files <i>utility</i>, defining <i>std::move</i>, and <i>bobcat/typetrait</i> are required by, but are not included by <i>bobcat/binops</i>. This was a design decision, see the <b>NAMESPACE</b> section.  </dd>
</dl> <h2>BOBCAT PROJECT FILES</h2>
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
