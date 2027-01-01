---
title: "ptriter(3)"
name: "ptriter"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ptriter/"
description: "FBB::PtrIter – Iterator returning pointer when dereferenced"
---

<p>FBB::PtrIter – Iterator returning pointer when dereferenced</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bobcat/ptriter&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <i>PtrIter</i> class template implements an input iterator whose <i>operator*</i> returns the address of the element the iterator refers to. Consider a <i>std::unordered_map&lt;std::string, DataType&gt;</i>. Its <i>begin</i> member returns an iterator whose <i>operator*</i> returns a <i>std::pair&lt;std::string,</i> <i>DataType&gt; (const) &amp;</i>. This is usually what you want, but now assume we want to display the map’s content, sorted by its keys. Sorting can simply be performed by defining a support vector containing pointers to the elements in the map, and then sorting the strings the pointers point at.</p>
<p><i>PtrIter</i> is a tool that can be used to construct such a support vector, as shown in the <b>EXAMPLE</b> section.</p>
<p><i>PtrIter</i> is a class template requiring one template type parameter: <i>Iterator</i>, the iterator’s type (e.g., <i>vector&lt;string&gt;::iterator</i>)</p>
<p><i>PtrIter</i>’s users don’t have to specify <i>PtrIter</i>’s template type. The function template <i>ptrIter</i>, when provided with an iterator returns the matching <i>PtrIter</i> object.</p> <h2>NAMESPACE</h2>
<p><b>FBB</b> <br/> All constructors, members, operators and manipulators, mentioned in this man-page, are defined in the namespace <b>FBB</b>.</p> <h2>INHERITS FROM</h2>
<p><i>std::iterator&lt;std::input_iterator_tag, ...&gt;</i></p> <h2>FREE FUNCTION</h2>
<dl> 
<dt>o</dt> 
<dd><b>PtrIter&lt;Iterator&gt; ptrIter(Iterator const &amp;iter)</b>: <br/> this function template returns a <i>PtrIter</i> object for the function’s <i>Iterator</i> argument. This function template simplyfies the construction of a <i>PtrIter</i> as no template parameters need to be specified (see also the <b>EXAMPLE</b> section)  </dd>
</dl> <h2>CONSTRUCTORS</h2>
<dl> 
<dt>o</dt> 
<dd><b>PtrIter(Iterator const &amp;iter)</b>: <br/> The <i>iter</i> parameter must be initialized with an existing input iterator, offering <i>operator*, operator++, operator==</i> and <i>operator!=</i>. As <i>PtrIter</i> is a class template, its template type parameters must be specified when defining a <i>PtrIter</i> object. E.g., <pre>    PtrIter&lt;set&lt;string&gt;::iterator&gt; PtrIter(mySet.begin());
    </pre>  </dd>
</dl>
<p>Copy and move constructors (and assignment operators) are available.</p> <h2>OVERLOADED OPERATORS</h2>
<dl> 
<dt>o</dt> 
<dd><b>PtrType operator*() const</b>: <br/> the address of the entity the iterator refers to is returned;</dd> 
<dt>o</dt> 
<dd><b>PtrIter &amp;operator++()</b>: <br/> the iterator is (pre)incremented to the next position;</dd> 
<dt>o</dt> 
<dd><b>bool operator==(PtrIter const &amp;other) const</b>: <br/> <i>true</i> is returned if the two iterators are equal;</dd> 
<dt>o</dt> 
<dd><b>bool operator!=(PtrIter const &amp;other) const</b>: <br/> <i>true</i> is returned if the two iterators are unequal;  </dd>
</dl> <h2>USING DECLARATION</h2>
<p>The <i>PtrIter</i> class template defines <i>PtrType</i>:</p>
<dl> 
<dt>o</dt> 
<dd><b>using PtrType = decltype(&amp;*Iterator())</b>:  </dd>
</dl> <h2>MEMBER FUNCTIONS</h2>
<p>All members of <i>std::iterator&lt;std:::input_iterator_tag, ...&gt;</i> are available, as <b>FBB::PtrIter</b> inherits from this class.</p> <h2>EXAMPLE</h2>
<pre>#include &lt;algorithm&gt;
#include &lt;unordered_map&gt;
#include &lt;vector&gt;
#include &lt;cstring&gt;
#include &lt;iostream&gt;
#include &lt;bobcat/ptriter&gt;
using namespace std;
using namespace FBB;
int main()
{
    cout &lt;&lt; &quot;Enter lines, the first word will be the map’s key; &quot;
                                            &quot;^D when done.\n&quot;;
    string key;
    string line;
    unordered_map&lt;string, string&gt; map;
    while (cin &gt;&gt; key &amp;&amp; getline(cin, line))    // fill the map
        map[key] = line;
    cout &lt;&lt; ’\n’;
                                        // initialize a support
    vector&lt;decltype(&amp;*map.begin())&gt;     // vector, using ptrIter
        support(ptrIter(map.begin()), ptrIter(map.end()));
                                        // sort ’support’
    typedef unordered_map&lt;string, string&gt;::value_type VT;
    sort(support.begin(), support.end(),
        [&amp;](VT const *p1, VT const *p2)
        {
            return strcasecmp(p1-&gt;first.c_str(), p2-&gt;first.c_str()) &lt; 0;
        }
    );
    for(auto &amp;element: support)         // display sorted by key
        cout &lt;&lt; element-&gt;first &lt;&lt; ’ ’ &lt;&lt; element-&gt;second &lt;&lt; ’\n’;
}
</pre>
 <h2>FILES</h2>
<p><i>bobcat/ptriter</i> - defines the class interface</p> <h2>SEE ALSO</h2>
<p><b>bobcat</b>(7)</p> <h2>BUGS</h2>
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
