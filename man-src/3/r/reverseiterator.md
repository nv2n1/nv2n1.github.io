---
title: "reverseiterator(3)"
name: "reverseiterator"
section: "3"
letter: "r"
url: "/docs/linux/man/3-reverseiterator/"
description: "FBB::Iterator – Iterator returning plain values when dereferenced"
---

<p>FBB::Iterator – Iterator returning plain values when dereferenced</p>
<p>FBB::ReverseIterator - reverse_iterator for <b>FBB::Iterator</b></p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bobcat/iterator&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <b>FBB::Iterator&lt;Type&gt;</b> class template implements a bidirectional iterator for plain data types. Dereferencing <b>FBB::Iterator</b> objects returns values of type <b>Type</b>, e.g., <i>char</i> or <i>int</i>. This iterator comes in handy in case you need to initialize an objects with a range of values, which are of some basic type (see also the <b>EXAMPLE</b> section).</p>
<p><b>FBB::ReverseIterator</b> implements a reverse iterator for <b>FBB::Iterator</b>.</p> <h2>NAMESPACE</h2>
<p><b>FBB</b> <br/> All constructors, members, operators and manipulators, mentioned in this man-page, are defined in the namespace <b>FBB</b>.</p> <h2>INHERITS FROM</h2>
<p><i>std::iterator&lt;std::bidirectional_iterator_tag, ...&gt;</i></p> <h2>CONSTRUCTORS</h2>
<p>Constructors for <b>Iterator&lt;Type&gt;</b>:</p>
<dl> 
<dt>o</dt> 
<dd><b>explicit Iterator(Tye const &amp;value)</b>: <br/> This constructor initializes the <b>Iterator</b> object with an initial <i>Type</i> value. When dereferencing this iterator, <i>value</i> is returned.  </dd>
</dl>
<p>The <b>Iterator&lt;Type&gt;</b>’s default, copy, and move constructors (and its copy and move assignment operators) are available.</p>
<p>Constructors for <b>ReverseIterator&lt;Type&gt;</b>:</p>
<dl> 
<dt>o</dt> 
<dd><b>explicit ReverseIterator(Type const &amp;value)</b>: <br/> This constructor initializes the <b>ReverseIterator</b> object with an initial <i>Type</i> value. When dereferencing this iterator immediately following its construction, the decremented <i>value</i> is returned (without modifying the internally stored <i>Type value</i>);</dd> 
<dt>o</dt> 
<dd><b>explicit ReverseIterator(Iterator&lt;Type&gt; const &amp;iter)</b>: <br/> This constructor initializes the <b>ReverseIterator</b> object with an initial <i>Iterator&lt;Type&gt;</i> object. When dereferencing this iterator immediately following its construction, the decremented <b>Iterator</b>’s <i>value</i> is returned (without modifying the <i>Type</i> <i>value</i> that is stored inside the <b>Iterator</b>).  </dd>
</dl>
<p>The <b>ReverseIterator&lt;Type&gt;</b>’s default, copy, and move constructors (and its copy and move assignment operators) are available.</p> <h2>MEMBER FUNCTIONS</h2>
<p>For template parameter type <i>Type</i> all members of <i>std::iterator&lt;std:::reverse_iterator_tag, Type&gt;</i> are available, as <b>FBB::Iterator</b> and <b>FBB::ReverseIterator</b> inherit from this class.</p>
<dl> 
<dt>o</dt> 
<dd><b>Iterator&lt;Type&gt; &amp;operator++()</b>: <br/> The (prefix) increment operator increments the iterator’s value and returns a reference to itself;</dd> 
<dt>o</dt> 
<dd><b>Iterator&lt;Type&gt; &amp;operator++(int)</b>: <br/> The (postfix) increment operator increments the iterator’s value and returns a copy of itself, initialized with the iterator’s value before it was incremented;</dd> 
<dt>o</dt> 
<dd><b>Iterator&lt;Type&gt; &amp;operator--()</b>: <br/> The (prefix) decrement operator decrements the iterator’s value and returns a reference to itself;</dd> 
<dt>o</dt> 
<dd><b>Iterator&lt;Type&gt; &amp;operator--(int)</b>: <br/> The (postfix) decrement operator decrements the iterator’s value and returns a copy of itself, initialized with the iterator’s value before it was decremented;</dd> 
<dt>o</dt> 
<dd><b>bool operator==(Iterator&lt;Type&gt; const &amp;rhs) const</b>: <br/> This operator returns <i>true</i> if the value of the current <b>Iterator</b> object is equal to the value of the <i>rhs</i> <b>Iterator</b> object;</dd> 
<dt>o</dt> 
<dd><b>bool operator!=(Iterator&lt;Type&gt; const &amp;rhs) const</b>: <br/> This operator returns <i>true</i> if the value of the current <b>Iterator</b> object is not equal to the value of the <i>rhs</i> <b>Iterator</b> object;</dd> 
<dt>o</dt> 
<dd><b>Type &amp;operator*()</b>: <br/> The derefence operator returns a reference to the <b>Iterator</b>’s value.</dd> 
<dt>o</dt> 
<dd><b>Type const &amp;operator*() const</b>: <br/> This derefence operator returns a reference to the <b>Iterator</b>’s immutable value.  </dd>
</dl> <h2>STATIC MEMBER FUNCTIONS</h2>
<p>Static members of <b>Iterator&lt;Type&gt;</b>:</p>
<dl> 
<dt>o</dt> 
<dd><b>Iterator&lt;Type&gt; last(Type value)</b>: <br/> An <b>Iterator&lt;Type&gt;</b> object is returned initialized with <i>++value</i>, so it can be conveniently be used to create an inclusive iterator range (see also section <b>EXAMPLE</b>);</dd> 
<dt>o</dt> 
<dd><b>Iterator&lt;Type&gt; max()</b>: <br/> An <b>Iterator&lt;Type&gt;</b> object is returned initialized with the value returned by <i>std::numeric_limits&lt;Type&gt;::max()</i>;</dd> 
<dt>o</dt> 
<dd><b>Iterator&lt;Type&gt; min()</b>: <br/> An <b>Iterator&lt;Type&gt;</b> object is returned initialized with the value returned by <i>std::numeric_limits&lt;Type&gt;::min()</i>  </dd>
</dl>
<p>Static member of <b>ReverseIterator&lt;Type&gt;</b>:</p>
<dl> 
<dt>o</dt> 
<dd><b>ReverseIterator&lt;Type&gt; last(Type const &amp;value)</b>: <br/> A <b>ReverseIterator&lt;Type&gt;</b> object is returned initialized with <b>Iterator&lt;Type&gt;::last(value)</b>, so it can be conveniently be used to create an inclusive reverse iterator range (see also section <b>EXAMPLE</b>);  </dd>
</dl> <h2>EXAMPLE</h2>
<pre>#include &lt;algorithm&gt;
#include &lt;iterator&gt;
#include &lt;iostream&gt;
#include &lt;string&gt;
#include &lt;bobcat/iterator&gt;
using namespace std;
using namespace FBB;
int main()
{
    copy(Iterator&lt;int&gt;(10), Iterator&lt;int&gt;(20),
            ostream_iterator&lt;int&gt;(cout, &quot;, &quot;));
    cout &lt;&lt; ’\n’;
    copy(Iterator&lt;char&gt;(*Iterator&lt;char&gt;::max() - 9),
            Iterator&lt;char&gt;::last(*Iterator&lt;char&gt;::max()),
            ostream_iterator&lt;int&gt;(cout, &quot;, &quot;));
    cout &lt;&lt; ’\n’;
    cout &lt;&lt; *Iterator&lt;int&gt;::max() &lt;&lt; ’\n’;
    copy(Iterator&lt;int&gt;(*Iterator&lt;int&gt;::max() - 9),
            Iterator&lt;int&gt;::last(*Iterator&lt;int&gt;::max()),
            ostream_iterator&lt;int&gt;(cout, &quot;, &quot;));
    cout &lt;&lt; ’\n’;
    copy(ReverseIterator&lt;int&gt;(20), ReverseIterator&lt;int&gt;(10),
            ostream_iterator&lt;int&gt;(cout, &quot;, &quot;));
    cout &lt;&lt; ’\n’;
    std::string letters(Iterator&lt;char&gt;(’a’), Iterator&lt;char&gt;::last(’z’));
    cout &lt;&lt; letters &lt;&lt; ’\n’;
    std::string caps(ReverseIterator&lt;char&gt;::last(’Z’),
                     ReverseIterator&lt;char&gt;(’A’));
    cout &lt;&lt; caps &lt;&lt; ’\n’;
}
</pre>
 <h2>FILES</h2>
<p><i>bobcat/iterator</i> - defines the class interface</p> <h2>SEE ALSO</h2>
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
