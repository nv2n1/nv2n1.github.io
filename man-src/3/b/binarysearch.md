---
title: "binarysearch(3)"
name: "binarysearch"
section: "3"
letter: "b"
url: "/docs/linux/man/3-binarysearch/"
description: "FBB::binary_search – Extensions to the STL binary_search function template"
---

<p>FBB::binary_search – Extensions to the STL binary_search function template</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bobcat/binarysearch&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <b>FBB::binary_search</b> function templates extend the STL <i>binary_search</i> function templates by returning an iterator to the found element, instead of a <b>bool</b> value informing the caller whether or not the searched for element is present in a provided iterator range.</p>
<p>The <b>bool</b> value returned by the STL <i>binary_search</i> function template is often not the kind of information the caller of the function is interested in. Rather, the caller will often want to use <i>binary_search</i> in the way <i>find_if</i> is used: returning an iterator to an element or returning the end-iterator if the element was not found.</p>
<p>Whereas <i>find_if</i> does not require the elements in the iterator range to be sorted, and therefore uses a linear search, <i>binary_search</i> benefits from the sorted nature of the elements using a binary search algorithm requiring <i>2 log N</i> iterations to locate the searched for element rather than (on average) <i>N/2</i> iterations. The <i>FBB::binary_search</i> algorithm uses this binary searching process while at the same time allowing it to be used like <i>find_if</i>.</p>
<p>Since the <i>FBB::binary_search</i> function templates use the same number and types of parameters as the <i>stl::binary_search</i> function templates and because they are implemented using the <i>stl::lower_bound</i> algorithms the <i>FBB</i> namespace must explicitly be specified when calling <i>binary_search</i>.</p> <h2>NAMESPACE</h2>
<p><b>FBB</b> <br/> All constructors, members, operators and manipulators, mentioned in this man-page, are defined in the namespace <b>FBB</b>.</p> <h2>INHERITS FROM</h2>
<p>-</p> <h2>OVERLOADED FUNCTIONS</h2>
<p>In the following description several template type parameters are used. They are:</p>
<dl> 
<dt>o</dt> 
<dd><b>Iterator</b> represents an iterator type;</dd> 
<dt>o</dt> 
<dd><b>Type</b> represents a value of the type to which <i>Iterator</i> points.</dd> 
<dt>o</dt> 
<dd><b>Comparator</b> represents a comparator function or class type object which was used to sort the elements to which the <i>Iterator</i> range refer;  </dd> 
<dt>o</dt> 
<dd><b>Iterator binary_search(Iterator begin, Iterator end, Type const</b> <b>&amp;value)</b>: <br/> Using a binary search algorithm <i>value</i> is searched for in the range of elements referred to by the provided iterator range. If the value is found an iterator pointing to this value is returned, otherwise <i>end</i> is returned. The elements in the range must have been sorted by the <i>Type’s operator&lt;</i> function.</dd> 
<dt>o</dt> 
<dd><b>Iterator binary_search(Iterator begin, Iterator end, Type const</b> <b>&amp;value, Comparator comparator)</b>: <br/> Using a binary search algorithm <i>value</i> is searched for in the range of elements referred to by the provided iterator range. If the value is found an iterator pointing to this value is returned, otherwise <i>end</i> is returned. The elements and the provided value are compared using <i>comparator(*iterator, value)</i> calls, where <i>*iterator</i> refers to an object in the provided iterator range. The elements in the range must have been sorted by the <i>Comparator</i> function or function object.</dd> 
 
<dd>The <i>comparator</i> function is called with two arguments. The first argument refers to an element in the <i>begin..end</i> range, the second argument refers to <i>value</i>.</dd> 
 
<dd>Usually the types of these arguments are identical, but they may differ. Assuming that <i>Iterator</i> refers to elements of a type <i>Data</i>, then comparison operators <i>bool operator&lt;(Data const &amp;lhs, Type const &amp;rhs)</i> and <i>bool operator&lt;(Type const &amp;rhs, Data const &amp;lhs)</i> must both be available.  </dd>
</dl> <h2>EXAMPLES</h2>
<pre>#include &lt;iostream&gt;
#include &lt;string&gt;
#include &lt;bobcat/binarysearch&gt;
using namespace std;
string words[] =
{
    &quot;eight&quot;,                // alphabetically sorted number-names
    &quot;five&quot;,
    &quot;four&quot;,
    &quot;nine&quot;,
    &quot;one&quot;,
    &quot;seven&quot;,
    &quot;six&quot;,
    &quot;ten&quot;,
    &quot;three&quot;,
    &quot;two&quot;
};
bool compFun(string const &amp;left, string const &amp;right)
{
    return left &lt; right;
}
int main()
{
    string *ret = FBB::binary_search(words, words + 10, &quot;five&quot;);
    if (ret != words + 10)
        cout &lt;&lt; &quot;five is at offset &quot; &lt;&lt; (ret - words) &lt;&lt; endl;
    ret = FBB::binary_search(words, words + 10, &quot;grandpa&quot;);
    if (ret == words + 10)
        cout &lt;&lt; &quot;grandpa is not the name of a number\n&quot;;
    ret = FBB::binary_search(words, words + 10, &quot;five&quot;,
        [&amp;](string const &amp;element, string const &amp;value)
        {
            return element &lt; value;
        }
    );
    if (ret != words + 10)
        cout &lt;&lt; &quot;five is at offset &quot; &lt;&lt; (ret - words) &lt;&lt; endl;
    ret = FBB::binary_search(words, words + 10, &quot;grandpa&quot;, compFun);
                                                   // or use: Comparator()
    if (ret == words + 10)
        cout &lt;&lt; &quot;grandpa is not the name of a number\n&quot;;
}
</pre>

<p>and an example showing the use of different types:</p>
<pre>#include &lt;iostream&gt;
#include &lt;string&gt;
#include &lt;bobcat/binarysearch&gt;
using namespace std;
struct Words
{
    string str;
    int value;
};
bool operator&lt;(Words const &amp;word, string const &amp;str)
{
    return word.str &lt; str;
}
bool operator&lt;(string const &amp;str, Words const &amp;word)
{
    return str &lt; word.str;
}
Words words[] =
{
    { &quot;eight&quot;, 0 },                // alphabetically sorted number-names
    { &quot;five&quot;, 0 },
    { &quot;four&quot;, 0 },
    { &quot;nine&quot;, 0 },
    { &quot;one&quot;, 0 },
    { &quot;seven&quot;, 0 },
    { &quot;six&quot;, 0 },
    { &quot;ten&quot;, 0 },
    { &quot;three&quot;, 0 },
    { &quot;two&quot;, 0 }
};
int main()
{
    auto ret = FBB::binary_search(words, words + 10, &quot;five&quot;,
        [&amp;](Words const &amp;element, string const &amp;value)
        {
            return element &lt; value;
        }
    );
    cout &lt;&lt; (ret != words + 10 ? &quot;found it&quot; : &quot;not present&quot;) &lt;&lt; ’\n’;
}
</pre>
 <h2>FILES</h2>
<p><i>bobcat/binarysearch</i> - defines the template functions</p> <h2>SEE ALSO</h2>
<p><b>bobcat</b>(7)</p> <h2>BUGS</h2>
<p>None reported.</p> <h2>BOBCAT PROJECT FILES</h2>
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
