---
title: "linearmap(3)"
name: "linearmap"
section: "3"
letter: "l"
url: "/docs/linux/man/3-linearmap/"
description: "FBB::LinearMap – A mapping container using linear searching"
---

<p>FBB::LinearMap – A mapping container using linear searching</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bobcat/linearmap&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The class template <b>LinearMap</b> implements a mapping container using a linear searching algorithm. A mapping container using linear searching is less complex than either the sorted <i>std::map</i> or the unsorted <i>std::unordered_map</i> container. For relative small number of elements the linear search algorithm is also faster than the binary search or hashing-based searching algorithms.</p>
<p><b>LinearMap</b> implements all of the members which are also found in the standard <i>std::map</i>, except for the <i>key_comp</i> and <i>value_comp</i> members. These latter two members are not available as ordering the keys is not an issue with the unordered, linear searching method which is used by <b>LinearMap</b>.</p> <h2>NAMESPACE</h2>
<p><b>FBB</b> <br/> All constructors, members, operators and manipulators, mentioned in this man-page, are defined in the namespace <b>FBB</b>.</p> <h2>INHERITS (PRIVATELY) FROM</h2>
<p><i>std::vector&lt;Key, Value&gt;</i></p> <h2>TEMPLATE TYPES</h2>
<p>The full template type definition of <b>LinearMap</b> is:</p>
<pre>    template &lt; typename Key, typename Value &gt;
        </pre>
<p>The <i>Key</i> type must offer <i>bool operator==</i>. Furthermore, <i>Key</i> and <i>Value</i> types must support default and copy constructors and overloaded (copy) assignment operators.</p> <h2>USING SPECIFICATIONS</h2>
<dl> 
<dt>o</dt> 
<dd><i>using value_type = std::pair&lt;Key, Value&gt;</i>;</dd> 
<dt>o</dt> 
<dd><i>iterator</i> - an iterator to a <b>LinearMap</b> object’s elements;</dd> 
<dt>o</dt> 
<dd><i>const_iterator</i> - a <i>const_iterator</i> to a <b>LinearMap</b> object’s elements;</dd> 
<dt>o</dt> 
<dd><i>reverse_iterator</i> - a <i>reverse_iterator</i> to a <b>LinearMap</b> object’s elements;</dd> 
<dt>o</dt> 
<dd><i>const_reverse_iterator</i> - a <i>const_reverse_iterator</i> to a <b>LinearMap</b> object’s elements.  </dd>
</dl> <h2>CONSTRUCTORS</h2>
<dl> 
<dt>o</dt> 
<dd><b>LinearMap(Iterator begin, Iterator end)</b>: <br/> The constructor is initialized using the iterator range <i>[begin,</i> <i>end)</i>, where <i>Iterator</i> is any iterator type pointing to <i>value_type</i> objects. If identical keys <i>K</i> are used then only the first occurrence of the <i>value_type</i> object using key <i>K</i> is inserted.</dd> 
<dt>o</dt> 
<dd><b>LinearMap(std:initializer_list&lt;value_type&gt; initial)</b>: <br/> The constructor is initialized with the values stored in the <i>std::initializer_list</i> of <i>value_type</i> objects. If identical keys <i>K</i> are used then only the first occurrence of the <i>value_type</i> object using key <i>K</i> is inserted.  </dd>
</dl>
<p>Default, copy and move constructors (and copy and move assignment operators) are available.</p> <h2>OVERLOADED OPERATORS</h2>
<dl> 
<dt>o</dt> 
<dd><b>Value &amp;operator[](Key const &amp;key)</b>: <br/> A reference to the <i>Value</i> associated with <i>key</i> is returned. If <i>key</i> was not available prior to the call of the index operator a <i>value_map(key, Value()) object is inserted.</i> <i></i></dd>
</dl> <h2>MEMBER FUNCTIONS</h2>
<p>Note that the members of <i>std::vector</i> are not automatically available, as <b>LinearMap</b> is privately inherited from <i>std::vector</i>.</p>
<dl> 
 
<dd><b>LinearMap</b> offers the following member functions:</dd> 
<dt>o</dt> 
<dd><b>Value &amp;at(int idx)</b>: <br/> returns a reference to the <b>LinearMap</b>’s <i>Value</i> that is associated with <i>key</i>. If the <i>key</i> is not stored in the <b>LinearMap</b> then an <b>std::out_of_range</b> exception is thrown.</dd> 
<dt>o</dt> 
<dd><b>iterator begin()</b>: <br/> returns an iterator pointing to the <b>LinearMap</b>’s first element.</dd> 
<dt>o</dt> 
<dd><b>size_t capacity()</b>: <br/> returns the number of elements that can be stored in the <b>LinearMap</b> before its capacity is enlarged.</dd> 
<dt>o</dt> 
<dd><b>const_iterator cbegin() const</b>: <br/> returns a <i>const_iterator</i> pointing to the <b>LinearMap</b>’s first element.</dd> 
<dt>o</dt> 
<dd><b>const_iterator cend() const</b>: <br/> returns a <i>const_iterator</i> pointing beyond the <b>LinearMap</b>’s last element.</dd> 
<dt>o</dt> 
<dd><b>void clear()</b>: <br/> erases all elements from the <b>LinearMap</b>.</dd> 
<dt>o</dt> 
<dd><b>size_t count(key)</b>: <br/> returns 1 if the provided key is available in the <b>LinearMap</b>, otherwise 0 is returned.</dd> 
<dt>o</dt> 
<dd><b>const_reverse_iterator crbegin() const</b>: <br/> returns a <i>const_reverse_iterator</i> pointing to a <b>LinearMap</b> object’s last element.</dd> 
<dt>o</dt> 
<dd><b>const_reverse_iterator crend() const</b>: <br/> returns a <i>const_reverse_iterator</i> pointing before a <b>LinearMap</b> object’s first element.</dd> 
<dt>o</dt> 
<dd><b>std::pair&lt;iterator, bool&gt; emplace(Args &amp;&amp;...args)</b>: <br/> a <i>value_type</i> object is constructed from <i>emplace</i>’s arguments. A <i>std::pair</i> is returned containing an iterator pointing to the object using that key. If the <b>LinearMap</b> already contains an object having the provided <i>Key</i> value then the returned <i>std::pair’s bool</i> value is <i>false</i>. If the provided <i>key</i> was not found, then the newly constructed object is inserted into the <b>LinearMap</b>, and the returned <i>std::pair’s bool</i> value is <i>true</i>.</dd> 
<dt>o</dt> 
<dd><b>bool empty()</b>: <br/> returns <i>true</i> if the <b>LinearMap</b> contains no elements.</dd> 
<dt>o</dt> 
<dd><b>iterator end()</b>: <br/> returns an iterator pointing beyond the <b>LinearMap</b>’s last element.</dd> 
<dt>o</dt> 
<dd><b>std::pair&lt;iterator, iterator&gt; equal_range(key)</b>: <br/> returns a pair of iterators, being respectively the return values of the member functions <i>lower_bound</i> and <i>upper_bound</i>.</dd> 
<dt>o</dt> 
<dd><b>bool erase(Key const &amp;key)</b>: <br/> erases the element having the given <i>key</i> from the <b>LinearMap</b>. <i>True</i> is returned if the value was removed, <i>false</i> if the <b>LinearMap</b> did not contain an element using the given <i>key</i>.</dd> 
<dt>o</dt> 
<dd><b>void erase(iterator pos)</b>: <br/> erases the element at iterator position <i>pos</i>.</dd> 
<dt>o</dt> 
<dd><b>void erase(iterator begin, iterator end)</b>: <br/> erases all elements indicated by the iterator range <i>[first,</i> <i>beyond)</i>.</dd> 
<dt>o</dt> 
<dd><b>iterator find(Key const &amp;key)</b>: <br/> returns an iterator to the element having the given key. If the element isn’t available, <i>end</i> is returned.</dd> 
<dt>o</dt> 
<dd><b>const_iterator find(Key const &amp;key) const</b>: <br/> returns a <i>const_iterator</i> to the element having the given key. If the element isn’t available, <i>end</i> is returned.</dd> 
<dt>o</dt> 
<dd><b>allocator_type get_allocator() const</b>: <br/> returns a copy of the allocator object used by the <i></i><b>LinearMap</b><i></i><b></b> <b>object.</b></dd> 
<dt>o</dt> 
<dd><b>std::pair&lt;iterator, bool&gt; insert(value_type const &amp;keyValue)</b>: <br/> tries to inserts a new <i>value_type</i> object into the <b>LinearMap</b>, returning a <i>std::pair&lt;iterator, bool&gt;</i>. If the returned ti(bool) field is <i>true</i>, <i>keyValue</i> was inserted into the <b>LinearMap</b>. The value <i>false</i> indicates that the specified key was already available, and <i>keyvalue</i> was not inserted into the <b>LinearMap</b>. In both cases the <i>iterator</i> field points to the data element having the specified <i>key</i>.</dd> 
<dt>o</dt> 
<dd><b>iterator insert(iterator pos, value_type const &amp;keyValue)</b>: <br/> tries to insert <i>keyValue</i> into the <b>LinearMap</b>. <i>Pos</i> is ignored, and an iterator to the element having <i>keyValue</i>’s key value is returned. If the specified key was already present, <i>keyValue</i> is not inserted into the <b>LinearMap</b>.</dd> 
<dt>o</dt> 
<dd><b>void insert(Iterator begin, Iterator end)</b>: <br/> tries to insert the <i>value_type</i> elements pointed at by the iterator range <i>[begin, end)</i> objects into the <b>LinearMap</b>. <i>Iterator</i> is any iterator type pointing to <i>value_type</i> objects. Already existing <i>value_type</i> elements having keys equal to the keys of the elements pointed at by the iterator range are not replaced.</dd> 
<dt>o</dt> 
<dd><b>iterator lower_bound(Key const &amp;key)</b>: <br/> returns an iterator pointing to the <i>keyvalue</i> element having the specified <i>key</i>. If no such element exists, <i>end</i> is returned.</dd> 
<dt>o</dt> 
<dd><b>const_iterator lower_bound(Key const &amp;key) const</b>: <br/> returns a <i>const_iterator</i> pointing to the <i>keyvalue</i> element having the specified <i>key</i>. If no such element exists, <i>end</i> is returned.</dd> 
<dt>o</dt> 
<dd><b>size_t max_size() const</b>: <br/> returns the maximum number of elements this <i></i><b>LinearMap</b><i></i><b> may</b> <b>contain.</b></dd> 
<dt>o</dt> 
<dd><b>reverse_iterator rbegin()</b>: <br/> returns a <i>reverse_iterator</i> pointing to the <b>LinearMap</b> object’s last element.</dd> 
<dt>o</dt> 
<dd><b>const_reverse_iterator rbegin() const</b>: <br/> returns a <i>const_reverse_iterator</i> pointing to the <b>LinearMap</b> object’s last element.</dd> 
<dt>o</dt> 
<dd><b>reverse_iterator rend()</b>: <br/> returns a <i>reverse_iterator</i> pointing before the <b>LinearMap</b> object’s first element.</dd> 
<dt>o</dt> 
<dd><b>const_reverse_iterator rbegin() const</b>: <br/> returns a <i>const_reverse_iterator</i> pointing before the <b>LinearMap</b> object’s first element.</dd> 
<dt>o</dt> 
<dd><b>size_t size() const</b>: <br/> returns the number of elements in the <b>LinearMap</b>.</dd> 
<dt>o</dt> 
<dd><b>void swap(LinearMap &amp;other)</b>: <br/> swaps two <b>LinearMap</b>s using identical <i>Key</i> and <i>Value</i> types.</dd> 
<dt>o</dt> 
<dd><b>iterator upper_bound(Key const &amp;key)</b>: <br/> returns an iterator pointing to the <i>keyvalue</i> element having the specified <i>key</i>. If no such element exists, <i>end</i> is returned.</dd> 
<dt>o</dt> 
<dd><b>const_iterator upper_bound(Key const &amp;key) const</b>: <br/> returns a <i>const_iterator</i> pointing to the <i>keyvalue</i> element having the specified <i>key</i>. If no such element exists, <i>end</i> is returned.  </dd>
</dl> <h2>EXAMPLE</h2>
<pre>#include &lt;iostream&gt;
#include &lt;string&gt;
#include &lt;iostream&gt;
#include &lt;bobcat/linearmap&gt;
using namespace std;
using namespace FBB;
int main()
{
    typedef LinearMap&lt;string, string&gt; LM;
    // constructors:
    LM lm;
    LM lm2 =
    {
        {&quot;one&quot;, &quot;value 1&quot;},
        {&quot;two&quot;, &quot;value 2&quot;}
    };
    LM lm3(lm2);
    LM lm4(lm3.begin(), lm3.end());
    // assignment:
    lm = lm2;
    // some members:
    lm[&quot;key&quot;] = &quot;value&quot;;
    cout &lt;&lt; lm[&quot;key&quot;] &lt;&lt; ’\n’;
    cout &lt;&lt; lm.find(&quot;key&quot;)-&gt;second &lt;&lt; ’\n’;
    for (auto value: lm)
        cout &lt;&lt; &quot;For loop: &quot; &lt;&lt; value.first &lt;&lt; &quot;, &quot; &lt;&lt;
                                                value.second &lt;&lt; ’\n’;
    cerr &lt;&lt; &quot;# times ’key’ is stored: &quot; &lt;&lt; lm.count(&quot;key&quot;) &lt;&lt; &quot;\n&quot;
            &quot;# times ’value is stored: &quot; &lt;&lt; lm.count(&quot;value&quot;) &lt;&lt; ’\n’;
    lm4 = lm2;
    cout &lt;&lt; &quot;lm4’s size after assignment: &quot; &lt;&lt; lm4.size() &lt;&lt; ’\n’;
    lm4.clear();
    cout &lt;&lt; &quot;lm4’s size after clear: &quot; &lt;&lt; lm4.size() &lt;&lt; ’\n’;
};
</pre>
 <h2>FILES</h2>
<p><i>bobcat/linearmap</i> - defines the class interface</p> <h2>SEE ALSO</h2>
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
