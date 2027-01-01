---
title: "std::locale(3)"
name: "std-locale"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-locale/"
description: "std::locale – Container class for localization functionality."
---

<p>std::locale – Container class for localization functionality.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;locale_classes.h&gt;</code></pre><h3>Classes</h3><p>class facet Localization functionality base class. class id Facet ID class.</p><h3>Public Types</h3><pre><code>typedef int category
Definition of locale::category.</code></pre><h3>Public Member Functions</h3><p>locale () throw () Default constructor. locale (const char *__s) Named locale constructor. locale (const locale &amp;__base, const char *__s, category __cat) Construct locale with facets from another locale. locale (const locale &amp;__base, const locale &amp;__add, category __cat) Construct locale with facets from another locale. locale (const locale &amp;__base, const std::string &amp;__s, category __cat) Construct locale with facets from another locale. locale (const locale &amp;__other) throw () Copy constructor. template&lt;typename _Facet&gt; locale (const locale &amp;__other, _Facet *__f) Construct locale with another facet. locale (const std::string &amp;__s) Named locale constructor. ~locale () throw () Locale destructor. template&lt;typename _Facet&gt; locale combine (const locale &amp;__other) const Construct locale with another facet. string name () const Return locale name. bool operator!= (const locale &amp;__other) const throw () Locale inequality. template&lt;typename _Char, typename _Traits, typename _Alloc&gt; bool operator() (const basic_string&lt; _Char, _Traits, _Alloc &gt; &amp;__s1, const basic_string&lt; _Char, _Traits, _Alloc &gt; &amp;__s2) const Compare two strings according to collate. template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; bool operator() (const basic_string&lt; _CharT, _Traits, _Alloc &gt; &amp;__s1, const basic_string&lt; _CharT, _Traits, _Alloc &gt; &amp;__s2) const const locale &amp; operator= (const locale &amp;__other) throw () Assignment operator. bool operator== (const locale &amp;__other) const throw () Locale equality.</p><h3>Static Public Member Functions</h3><p>static const locale &amp; classic () Return reference to the C locale. static locale global (const locale &amp;__loc) Set global locale.</p><h3>Static Public Attributes</h3><p>static const category none Category values. static const category ctype Category values. static const category numeric Category values. static const category collate Category values. static const category time Category values. static const category monetary Category values. static const category messages Category values. static const category all Category values.</p><h3>Friends</h3><p>template&lt;typename _Cache&gt; struct __use_cache class _Impl class facet template&lt;typename _Facet&gt; bool has_facet (const locale &amp;__loc) throw () Test for the presence of a facet. template&lt;typename _Facet&gt; const _Facet &amp; use_facet (const locale &amp;__loc) Return a facet.</p><h2>Detailed Description</h2>
<p>Container class for localization functionality.</p>
<p>The locale class is first a class wrapper for C library locales. It is also an extensible container for user-defined localization. A locale is a collection of facets that implement various localization features such as money, time, and number printing.</p>

<p>Constructing C++ locales does not change the C library locale.</p>

<p>This library supports efficient construction and copying of locales through a reference counting implementation of the locale class.</p> <h2>Member Typedef Documentation</h2> <h3>typedef int <b>std::locale::category</b></h3>
<p>Definition of locale::category.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>std::locale::locale ()</h3>
<p>Default constructor. Constructs a copy of the global locale. If no locale has been explicitly set, this is the C locale.</p>
<p>Referenced by <b>locale()</b>, <b>locale()</b>, <b>locale()</b>, <b>locale()</b>, <b>locale()</b>, <b>locale()</b>, <b>locale()</b>, <b>~locale()</b>, <b>combine()</b>, <b>global()</b>, <b>has_facet</b>, <b>operator!=()</b>, <b>operator()()</b>, <b>operator=()</b>, <b>operator==()</b>, and <b>use_facet</b>.</p> <h3>std::locale::locale (const locale &amp; __other)</h3>
<p>Copy constructor. Constructs a copy of <i>other</i>.</p>

<p><b>Parameters</b></p>
<p><i>__other</i> The locale to copy.</p>
<p>References <b>locale()</b>.</p> <h3>std::locale::locale (const char * __s) [explicit]</h3>
<p>Named locale constructor. Constructs a copy of the named C library locale.</p>

<p><b>Parameters</b></p>
<p><i>__s</i> Name of the locale to construct.</p>
<p><b>Exceptions</b></p>
<p><i>std::runtime_error</i> if __s is null or an undefined locale.</p>
<p>References <b>locale()</b>.</p> <h3>std::locale::locale (const locale &amp; __base, const char * __s, <b>category</b> __cat)</h3>
<p>Construct locale with facets from another locale. Constructs a copy of the locale <i>base</i>. The facets specified by <i>cat</i> are replaced with those from the locale named by <i>s</i>. If base is named, this locale instance will also be named.</p>

<p><b>Parameters</b></p>
<p><i>__base</i> The locale to copy.
<br/>
<i>__s</i> Name of the locale to use facets from.
<br/>
<i>__cat</i> Set of categories defining the facets to use from __s.</p>
<p><b>Exceptions</b></p>
<p><i>std::runtime_error</i> if __s is null or an undefined locale.</p>
<p>References <b>locale()</b>.</p> <h3>std::locale::locale (const <b>std::string</b> &amp; __s) [inline], [explicit]</h3>
<p>Named locale constructor. Constructs a copy of the named C library locale.</p>

<p><b>Parameters</b></p>
<p><i>__s</i> Name of the locale to construct.</p>
<p><b>Exceptions</b></p>
<p><i>std::runtime_error</i> if __s is an undefined locale.</p>
<p>References <b>locale()</b>.</p> <h3>std::locale::locale (const locale &amp; __base, const <b>std::string</b> &amp; __s, <b>category</b> __cat) [inline]</h3>
<p>Construct locale with facets from another locale. Constructs a copy of the locale <i>base</i>. The facets specified by <i>cat</i> are replaced with those from the locale named by <i>s</i>. If base is named, this locale instance will also be named.</p>

<p><b>Parameters</b></p>
<p><i>__base</i> The locale to copy.
<br/>
<i>__s</i> Name of the locale to use facets from.
<br/>
<i>__cat</i> Set of categories defining the facets to use from __s.</p>
<p><b>Exceptions</b></p>
<p><i>std::runtime_error</i> if __s is an undefined locale.</p>
<p>References <b>locale()</b>.</p> <h3>std::locale::locale (const locale &amp; __base, const locale &amp; __add, <b>category</b> __cat)</h3>
<p>Construct locale with facets from another locale. Constructs a copy of the locale <i>base</i>. The facets specified by <i>cat</i> are replaced with those from the locale <i>add</i>. If <i>base</i> and <i>add</i> are named, this locale instance will also be named.</p>

<p><b>Parameters</b></p>
<p><i>__base</i> The locale to copy.
<br/>
<i>__add</i> The locale to use facets from.
<br/>
<i>__cat</i> Set of categories defining the facets to use from add.</p>
<p>References <b>locale()</b>.</p> <h3>template&lt;typename _Facet&gt; std::locale::locale (const locale &amp; __other, _Facet * __f)</h3>
<p>Construct locale with another facet. Constructs a copy of the locale <i>__other</i>. The facet <i>__f</i> is added to <i>__other</i>, replacing an existing facet of type Facet if there is one. If <i>__f</i> is null, this locale is a copy of <i>__other</i>.</p>

<p><b>Parameters</b></p>
<p><i>__other</i> The locale to copy.
<br/>
<i>__f</i> The facet to add in.</p>
<p>References <b>locale()</b>.</p> <h3>std::locale::~locale ()</h3>
<p>Locale destructor.</p>
<p>References <b>locale()</b>.</p> <h2>Member Function Documentation</h2> <h3>const <b>locale</b> &amp; std::locale::classic () [static]</h3>
<p>Return reference to the C locale.</p> <h3>template&lt;typename _Facet&gt; <b>locale</b> std::locale::combine (const <b>locale</b> &amp; __other) const</h3>
<p>Construct locale with another facet. Constructs and returns a new copy of this locale. Adds or replaces an existing facet of type Facet from the locale <i>other</i> into the new locale.</p>

<p><b>Template Parameters</b></p>
<p><i>_Facet</i> The facet type to copy from other</p>
<p><b>Parameters</b></p>
<p><i>__other</i> The locale to copy from.</p>
<p><b>Returns</b></p>
<p>Newly constructed locale.</p>
<p><b>Exceptions</b></p>
<p><i>std::runtime_error</i> if __other has no facet of type _Facet.</p>
<p>References <b>locale()</b>.</p>
<p>Referenced by <b>operator=()</b>.</p> <h3><b>locale</b> std::locale::global (const <b>locale</b> &amp; __loc) [static]</h3>
<p>Set global locale. This function sets the global locale to the argument and returns a copy of the previous global locale. If the argument has a name, it will also call std::setlocale(LC_ALL, loc.name()).</p>

<p><b>Parameters</b></p>
<p><i>__loc</i> The new locale to make global.</p>
<p><b>Returns</b></p>
<p>Copy of the old global locale.</p>
<p>References <b>locale()</b>.</p> <h3><b>string</b> std::locale::name () const</h3>
<p>Return locale name.</p>
<p><b>Returns</b></p>
<p>Locale name or &quot;*&quot; if unnamed.</p>
<p>References <b>name()</b>.</p>
<p>Referenced by <b>name()</b>.</p> <h3>bool std::locale::operator!= (const <b>locale</b> &amp; __other) const [inline]</h3>
<p>Locale inequality.</p>
<p><b>Parameters</b></p>
<p><i>__other</i> The locale to compare against.</p>
<p><b>Returns</b></p>
<p>! (*this == __other)</p>
<p>References <b>locale()</b>, and <b>operator==()</b>.</p> <h3>template&lt;typename _Char, typename _Traits, typename _Alloc&gt; bool std::locale::operator() (const <b>basic_string</b>&lt; _Char, _Traits, _Alloc &gt; &amp; __s1, const <b>basic_string</b>&lt; _Char, _Traits, _Alloc &gt; &amp; __s2) const</h3>
<p>Compare two strings according to collate. Template operator to compare two strings using the compare function of the collate facet in this locale. One use is to provide the locale to the sort function. For example, a vector v of strings could be sorted according to locale loc by doing:</p>

<pre>std::sort(v.begin(), v.end(), loc);
</pre>
<p><b>Parameters</b></p>
<p><i>__s1</i> First string to compare.
<br/>
<i>__s2</i> Second string to compare.</p>
<p><b>Returns</b></p>
<p>True if collate&lt;_Char&gt; facet compares __s1 &lt; __s2, else false.</p>
<p>References <b>locale()</b>.</p> <h3>const <b>locale</b> &amp; std::locale::operator= (const <b>locale</b> &amp; __other)</h3>
<p>Assignment operator. Set this locale to be a copy of <i>other</i>.</p>

<p><b>Parameters</b></p>
<p><i>__other</i> The locale to copy.</p>
<p><b>Returns</b></p>
<p>A reference to this locale.</p>
<p>References <b>locale()</b>, and <b>combine()</b>.</p> <h3>bool std::locale::operator== (const <b>locale</b> &amp; __other) const</h3>
<p>Locale equality.</p>
<p><b>Parameters</b></p>
<p><i>__other</i> The locale to compare against.</p>
<p><b>Returns</b></p>
<p>True if other and this refer to the same locale instance, are copies, or have the same name. False otherwise.</p>
<p>References <b>locale()</b>.</p>
<p>Referenced by <b>operator!=()</b>.</p> <h2>Friends And Related Symbol Documentation</h2> <h3>template&lt;typename _Facet&gt; bool has_facet (const <b>locale</b> &amp; __loc) [friend]</h3>
<p>Test for the presence of a facet. has_facet tests the locale argument for the presence of the facet type provided as the template parameter. Facets derived from the facet parameter will also return true.</p>

<p><b>Template Parameters</b></p>
<p><i>_Facet</i> The facet type to test the presence of.</p>
<p><b>Parameters</b></p>
<p><i>__loc</i> The locale to test.</p>
<p><b>Returns</b></p>
<p>true if __loc contains a facet of type _Facet, else false.</p>
<p>References <b>locale()</b>.</p> <h3>template&lt;typename _Facet&gt; const _Facet &amp; use_facet (const <b>locale</b> &amp; __loc) [friend]</h3>
<p>Return a facet. use_facet looks for and returns a reference to a facet of type Facet where Facet is the template parameter. If has_facet(locale) is true, there is a suitable facet to return. It throws std::bad_cast if the locale doesn't contain a facet of type Facet.</p>

<p><b>Template Parameters</b></p>
<p><i>_Facet</i> The facet type to access.</p>
<p><b>Parameters</b></p>
<p><i>__loc</i> The locale to use.</p>
<p><b>Returns</b></p>
<p>Reference to facet of type Facet.</p>
<p><b>Exceptions</b></p>
<p><i>std::bad_cast</i> if __loc doesn't contain a facet of type _Facet.</p>
<p>References <b>locale()</b>.</p> <h2>Member Data Documentation</h2> <h3>const <b>category</b> std::locale::all [static]</h3>
<p>Category values. The standard category values are none, ctype, numeric, collate, time, monetary, and messages. They form a bitmask that supports union and intersection. The category all is the union of these values.</p>

<p>NB: Order must match _S_facet_categories definition in locale.cc</p> <h3>const <b>category</b> std::locale::collate [static]</h3>
<p>Category values. The standard category values are none, ctype, numeric, collate, time, monetary, and messages. They form a bitmask that supports union and intersection. The category all is the union of these values.</p>

<p>NB: Order must match _S_facet_categories definition in locale.cc</p> <h3>const <b>category</b> std::locale::ctype [static]</h3>
<p>Category values. The standard category values are none, ctype, numeric, collate, time, monetary, and messages. They form a bitmask that supports union and intersection. The category all is the union of these values.</p>

<p>NB: Order must match _S_facet_categories definition in locale.cc</p> <h3>const <b>category</b> std::locale::messages [static]</h3>
<p>Category values. The standard category values are none, ctype, numeric, collate, time, monetary, and messages. They form a bitmask that supports union and intersection. The category all is the union of these values.</p>

<p>NB: Order must match _S_facet_categories definition in locale.cc</p> <h3>const <b>category</b> std::locale::monetary [static]</h3>
<p>Category values. The standard category values are none, ctype, numeric, collate, time, monetary, and messages. They form a bitmask that supports union and intersection. The category all is the union of these values.</p>

<p>NB: Order must match _S_facet_categories definition in locale.cc</p> <h3>const <b>category</b> std::locale::none [static]</h3>
<p>Category values. The standard category values are none, ctype, numeric, collate, time, monetary, and messages. They form a bitmask that supports union and intersection. The category all is the union of these values.</p>

<p>NB: Order must match _S_facet_categories definition in locale.cc</p> <h3>const <b>category</b> std::locale::numeric [static]</h3>
<p>Category values. The standard category values are none, ctype, numeric, collate, time, monetary, and messages. They form a bitmask that supports union and intersection. The category all is the union of these values.</p>

<p>NB: Order must match _S_facet_categories definition in locale.cc</p> <h3>const <b>category</b> std::locale::time [static]</h3>
<p>Category values. The standard category values are none, ctype, numeric, collate, time, monetary, and messages. They form a bitmask that supports union and intersection. The category all is the union of these values.</p>

<p>NB: Order must match _S_facet_categories definition in locale.cc</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
