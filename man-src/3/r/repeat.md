---
title: "repeat(3)"
name: "repeat"
section: "3"
letter: "r"
url: "/docs/linux/man/3-repeat/"
description: "FBB::repeat – call a (member) function a fixed number of times"
---

<p>FBB::repeat – call a (member) function a fixed number of times</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bobcat/repeat&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <b>FBB::repeat</b> function template allows a function or member function to be called a certain number of times. The functions or member functions may define arguments. Arguments to these functions are specified when <i>repeat</i> is called, and are perfectly forwarded by the <i>repeat</i> function template to the (member) function called by <i>repeat</i>.</p>
<p>The first argument of the <i>repeat</i> function template defines the number of times the (member) function must be called.</p>
<p>The <i>FBB::repeat</i> function template are defined <i>inline</i>, allowing the compiler to `optimize away’ the <i>repeat</i> function call itself.</p> <h2>NAMESPACE</h2>
<p><b>FBB</b> <br/> All constructors, members, operators and manipulators, mentioned in this man-page, are defined in the namespace <b>FBB</b>.</p> <h2>INHERITS FROM</h2>
<p>-</p> <h2>REPEAT FUNCTION TEMPLATE</h2>
<p>The <i>repeat</i> function template is declared as:</p>
<pre>template &lt;typename Counter, typename First, typename ...Params&gt;
void repeat(Counter counter, First &amp;&amp;first, Params &amp;&amp;...params);
    </pre>
<p>In this declaration,</p>
<dl> 
<dt>o</dt> 
<dd><b>Counter</b> represents the counter’s type. Usually an <i>int</i> or <i>size_t</i>. When calling <i>repeat</i> <i>counter</i> must be initialized to the number of times <i>repeat</i> must call the (member) function (see below);</dd> 
<dt>o</dt> 
<dd><b>First</b> represents the prototype of a function or the name of a class. name of a class. Likewise, <i>first</i> either is the address (name) of the function to be called or the name of an object of class type <i>First</i>. In the latter case the object may or may not be a <i>const</i> object.</dd> 
<dt>o</dt> 
<dd><b>...Params</b> represents the set of parameter types of arguments which must be perfectly forwarded to the called function. If <i>first</i> represents a class type object, the first argument <i>must</i> be the address of a member function of the class <i>First</i>.  </dd>
</dl> <h2>EXAMPLES</h2>
<pre>#include &lt;iostream&gt;
#include &lt;iterator&gt;
#include &lt;algorithm&gt;
#include &lt;bobcat/repeat&gt;
using namespace std;
using namespace FBB;
class Object
{
    public:
        void member(int argc, char **argv) const;
        void member2(size_t &amp;rept, int argc, char **argv);
};
void Object::member(int argc, char **argv) const
{
    cout &lt;&lt; &quot;member called\n&quot;;
    copy(argv, argv + argc, ostream_iterator&lt;char const *&gt;(cout, &quot;\n&quot;));
}
void Object::member2(size_t &amp;rept, int argc, char **argv)
{
    cout &lt;&lt; &quot;member2 called, iteration &quot; &lt;&lt; rept++ &lt;&lt; &quot;\n&quot;;
    copy(argv, argv + argc, ostream_iterator&lt;char const *&gt;(cout, &quot;\n&quot;));
}
void fun()
{
    cout &lt;&lt; &quot;Fun called\n&quot;;
}
int main(int argc, char **argv)
{
    Object object;
    cout &lt;&lt; &quot;\n&quot;
            &quot;*** The number of arguments determines the repeat-count ***\n\n&quot;;
    cout &lt;&lt; &quot;Fun without arguments:\n&quot;;
    repeat(argc, fun);
    cout &lt;&lt; &quot;Object receiving argc and argv:\n&quot;;
    repeat(argc, object, &amp;Object::member, argc, argv);
    cout &lt;&lt; &quot;Object receiving argc and argv, showing the iteration count:\n&quot;;
    size_t count = 0;
    repeat(argc, object, &amp;Object::member2, count, argc, argv);
    Object const obj;
    cout &lt;&lt; &quot;Const Object receiving argc and argv:\n&quot;;
    repeat(argc, obj, &amp;Object::member, argc, argv);
}
</pre>
 <h2>FILES</h2>
<p><i>bobcat/repeat</i> - defines the class interface</p> <h2>SEE ALSO</h2>
<p><b>bobcat</b>(7)</p> <h2>BUGS</h2>
<p>Be careful when using overloaded functions, as the template argument resolution mechanism may be unable to determine which function to call. If overloaded functions must be used, a <i>static_cast</i> is likely required to disambiguate your intentions.</p> <h2>BOBCAT PROJECT FILES</h2>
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
