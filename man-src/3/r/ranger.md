---
title: "ranger(3)"
name: "ranger"
section: "3"
letter: "r"
url: "/docs/linux/man/3-ranger/"
description: "FBB::Ranger – generalizes ranges for range-based for-loops"
---

<p>FBB::Ranger – generalizes ranges for range-based for-loops</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bobcat/ranger&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <i>Ranger</i> class template defines ranges that can be used with range-based for-loops. The standard range-based for-loop requires for its range-specificiation an array or an iterator range as offered by, e.g., containers (through their <i>begin</i> and <i>end</i> members). Ranges defined by a pair of pointers or by a subrange defined by iterator expressions cannot currently be used in combination with range-based for-loops.</p>
<p><i>Ranger</i> extends the applicability of range-based for-loops by turning pairs of pointers, an initial pointer and a pointer count, or a pair of iterators into a range that can be used by range-based for-loops.</p>
<p><i>Ranger</i> is a class template requiring one template type parameter: <i>Iterator</i>, an iterator or pointer type reaching the data when dereferenced.</p>
<p><i>Ranger</i>’s users don’t have to specify <i>Ranger</i>’s template type. The function template <i>ranger</i> returns the appropriate <i>Ranger</i> object.</p> <h2>NAMESPACE</h2>
<p><b>FBB</b> <br/> All constructors, members, operators and manipulators, mentioned in this man-page, are defined in the namespace <b>FBB</b>.</p> <h2>FREE FUNCTION</h2>
<p>When using the following free functions, any (subrange) of iterators or pointers can be used. With iterators subranges of <i>reverse iterators</i> can also be specified. The <b>EXAMPLE</b> section below illustrates the use of the <i>ranger</i> function templates.</p>
<dl> 
<dt>o</dt> 
<dd><b>Ranger&lt;Iterator&gt; ranger(Iterator &amp;&amp;begin, Iterator &amp;&amp;end)</b>: <br/> this function template returns a <i>Ranger</i> object for the (sub)range defined by two (reverse) iterators;</dd> 
<dt>o</dt> 
<dd><b>Ranger&lt;Iterator&gt; ranger(Iterator &amp;&amp;begin, size_t count)</b>: <br/> this function template returns a <i>Ranger</i> object for the (sub)range defined by the (reverse) iterator range <i>begin</i> and <i>begin +</i> <i>count</i>;</dd> 
<dt>o</dt> 
<dd><b>Ranger&lt;Data *&gt; ranger(Data *begin, Data *end)</b>: <br/> this function template returns a <i>Ranger</i> object for the (sub)range defined by the two pointers <i>begin</i> and <i>end</i>;</dd> 
<dt>o</dt> 
<dd><b>Ranger&lt;Data *&gt; ranger(Data *begin, size_t count)</b>: <br/> this function template returns a <i>Ranger</i> object for the (sub)range defined by the two pointers <i>begin</i> and <i>begin + count</i>.  </dd>
</dl> <h2>CONSTRUCTORS</h2>
<p>Below, <i>Iterator</i> refers to the <i>Ranger</i> class template’s type parameter. Although named ’Iterator’ it can also be a pointer to some data type (e.g., <i>std::string *</i>).</p>
<dl> 
<dt>o</dt> 
<dd><b>Ranger(Iterator const &amp;begin, Iterator const &amp;end)</b>: <br/> A <i>Ranger</i> object can be passed as range-specifier in a range-based for-loop. All elements defined by the range will subsequently be visited by the range-based for-loop.  </dd>
</dl>
<p>Copy and move constructors (and assignment operators) are available.</p> <h2>MEMBER FUNCTIONS</h2>
<dl> 
<dt>o</dt> 
<dd><b>Iterator const &amp;begin() const</b>: <br/> returns (a copy of) the <i>begin</i> iterator passed to the <i>Ranger</i>’s constructor. Note that if <i>Iterator</i> was a pointer type (like <i>int *</i>) the data to which the iterator returned by <i>begin()</i> can actually be modified, as the member’s return type (using <i>int *</i> for <i>Iterator</i>) becomes <i>int</i> <i>* const &amp;</i>, so a reference to a constant pointer to an <i>int</i>. This is perfectly OK: if the data themselves should be immutable, then the data type must be defined as <i>int const</i>, which is automatically the case when passing <i>int const *</i> data. See the <b>EXAMPLE</b> section for an illustration.</dd> 
<dt>o</dt> 
<dd><b>Iterator const &amp;end() const</b>: <br/> returns (a copy of) the <i>end</i> iterator passed to the <i>Ranger</i>’s constructor. If reverse iterators are passed to <i>Ranger</i>’s constructor, then the <i>begin</i> and <i>end</i> members return <i>reverse iterators</i>. Since the intended use of <i>Ranger</i> objects is to define a range for range-base for-loops, members like <i>rbegin</i> and <i>rend</i> can be omitted from <i>Ranger</i>.</dd>
</dl> <h2>EXAMPLE</h2>
<pre>#include &lt;vector&gt;
#include &lt;iostream&gt;
#include &lt;bobcat/ranger&gt;
using namespace std;
using namespace FBB;
int main()
{
    vector&lt;int&gt; iv {1, 2, 3, 4, 5};
                                    // display and modify a subrange
    for(auto &amp;el: ranger(iv.rbegin() + 1, iv.rend() - 1))
        cout &lt;&lt; el++ &lt;&lt; ’ ’;
    cout &lt;&lt; ’\n’;
                                    // display a reversed range
    for(auto &amp;el: ranger(iv.rbegin() + 1, iv.rend() - 1))
        cout &lt;&lt; el &lt;&lt; ’ ’;
    cout &lt;&lt; ’\n’;
                                    // same: display using a count
    for(auto &amp;el: ranger(iv.rbegin() + 1, 3))
        cout &lt;&lt; el &lt;&lt; ’ ’;
    cout &lt;&lt; ’\n’;
    int intArray[] = {1, 2, 3, 4, 5};
                                    // display and modify elements
                                    // in a pointer-based range
    for(auto &amp;el: ranger(intArray + 1, intArray + 3))
        cout &lt;&lt; el++ &lt;&lt; ’ ’;
    cout &lt;&lt; ’\n’;
                                    // data now modified
    for(auto &amp;el: ranger(intArray + 1, intArray + 3))
        cout &lt;&lt; el &lt;&lt; ’ ’;
    cout &lt;&lt; ’\n’;
                                    // using a count rather than an
                                    // end-pointer
    for(auto &amp;el: ranger(intArray + 1, 3))
        cout &lt;&lt; el &lt;&lt; ’ ’;
    cout &lt;&lt; ’\n’;
    int const constInts[] = {1, 2, 3, 4, 5};
                                    // data can’t be modified
    for(auto &amp;el: ranger(constInts + 1, constInts + 3))
        cout &lt;&lt; el &lt;&lt; ’ ’;
    cout &lt;&lt; ’\n’;
}
</pre>
 <h2>FILES</h2>
<p><i>bobcat/ranger</i> - defines the class interface</p> <h2>SEE ALSO</h2>
<p><b>bobcat</b>(7), <b>reverse</b>(3bobcat)</p> <h2>BUGS</h2>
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
