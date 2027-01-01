---
title: "reverse(3)"
name: "reverse"
section: "3"
letter: "r"
url: "/docs/linux/man/3-reverse/"
description: "FBB::Reverse – A class template offering reverse iterators"
---

<p>FBB::Reverse – A class template offering reverse iterators</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bobcat/reverse&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Not all data types offering (or implicitly providing) iterators also offer <i>reverse_iterators</i>. Arrays don’t, and neither do <i>initalizer_lists</i>. Pointers to array elements can be used instead of iterators, but arrays cannot be used in range-based for-loops. The <i>Ranger</i> class (cf. <b>ranger</b>(3bobcat)) can be used for defining <i>begin</i> and <i>end</i> members allowing the use of arrays in range-based for-loops. Using <b>Reverse</b> objects and data structures can be used in range-based for-loops and/or to obtain reverse-iterators to visit data elements in reversed order.</p>
<p>The class template <i>Reverse, ReverseArray,</i> and <i>ReverseSize</i> are normally not directly used, but are returned by the various <i>reverse</i> support functions. These three classes offer two members <i>begin</i>, returning a <i>reverse_iterator</i> to the end of the data range of the object passed to <i>reverse</i> and <i>end</i> returning a <i>reverse_iterator</i> to the beginning of the data range of the object passed to <i>reverse</i>.</p> <h2>NAMESPACE</h2>
<p><b>FBB</b> <br/> All constructors, members, operators and manipulators, mentioned in this man-page, are defined in the namespace <b>FBB</b>.</p> <h2>INHERITS FROM</h2>
<p>-</p> <h2>REVERSE FUNCTIONS</h2>
<dl> 
<dt>o</dt> 
<dd><b>reverse(Type &amp;object)</b>: <br/> returns a <i>Reverse</i> object offering reverse iterators to the data range of <i>object</i>, which must support <i>begin</i> and <i>end</i> members. If <i>Type</i> is a constant type, then <i>Reverse’s begin</i> and <i>end</i> members return <i>const_reverse_iterators</i>, otherwise <i>reverse_iterators</i> are returned;</dd> 
<dt>o</dt> 
<dd><b>reverse(Type (&amp;array)[size])</b>: <br/> returns a <i>Reverse</i> object offering reverse iterators to the reversed range of elements of <i>array</i>. If <i>Type</i> is a constant type, then <i>Reverse’s begin</i> and <i>end</i> members return <i>const_reverse_iterators</i>, otherwise <i>reverse_iterators</i> are returned;</dd> 
<dt>o</dt> 
<dd><b>reverse(Type *array, size_t size)</b>: <br/> returns a <i>Reverse</i> object offering reverse iterators to the reversed range of elements of <i>array</i> to <i>array + size</i>. If <i>Type</i> is a constant type, then <i>Reverse’s begin</i> and <i>end</i> members return <i>const_reverse_iterators</i>, otherwise <i>reverse_iterators</i> are returned.</dd>
</dl> <h2>EXAMPLE</h2>
<pre>#include &lt;iostream&gt;
#include &lt;vector&gt;
#include &lt;bobcat/reverse&gt;
using namespace std;
using namespace FBB;
int main()
{
    int intArr[] = { 1, 2, 3, 4, 5};        // arrays of known sizes
    for (int value: reverse(intArr))
        cout &lt;&lt; value &lt;&lt; ’ ’;
    cout &lt;&lt; ’\n’;
    for (int value: reverse(intArr, 5))     // using specified sizes
        cout &lt;&lt; value &lt;&lt; ’ ’;
    cout &lt;&lt; ’\n’;
    int const constArr[] = { 1, 2, 3, 4, 5};// arrays with const elements
    for (int value: reverse(constArr))
        cout &lt;&lt; value &lt;&lt; ’ ’;
    cout &lt;&lt; ’\n’;
    for (int value: reverse(constArr, 5))   // using specified sizes
        cout &lt;&lt; value &lt;&lt; ’ ’;
    cout &lt;&lt; ’\n’;
    for (int value: reverse(intArr, 5))     // arrays of specified sizes
        cout &lt;&lt; value &lt;&lt; ’ ’;
    cout &lt;&lt; ’\n’;
    vector&lt;int&gt; vi{ 1, 2, 3, 4, 5 };        // handle non-const objects
    for (int value: reverse(vi))
        cout &lt;&lt; value &lt;&lt; ’ ’;
    cout &lt;&lt; ’\n’;
    vector&lt;int&gt; const cvi{ 1, 2, 3, 4, 5 }; // handle const objects
    for (int value: reverse(cvi))
        cout &lt;&lt; value &lt;&lt; ’ ’;
    cout &lt;&lt; ’\n’;
                                            // handle lvalues
    for (int value: reverse(initializer_list&lt;int&gt;{ 1, 2, 4, 8 }))
        cout &lt;&lt; value &lt;&lt; ’ ’;
    cout.put(’\n’);
                                            // named constant objects
    auto ilist = initializer_list&lt;int&gt;{ 1, 2, 4, 8 };
    for (int value: reverse(ilist))
        cout &lt;&lt; value &lt;&lt; ’ ’;
    cout.put(’\n’);
}
</pre>
 <h2>FILES</h2>
<p><i>bobcat/reverse</i> - defines the class interfaces and declares the <i>reverse</i> functions.</p> <h2>SEE ALSO</h2>
<p><b>bobcat</b>(7), <b>ranger</b>(3bobcat)</p> <h2>BUGS</h2>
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
