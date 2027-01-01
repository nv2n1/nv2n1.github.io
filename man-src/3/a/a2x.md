---
title: "a2x(3)"
name: "a2x"
section: "3"
letter: "a"
url: "/docs/linux/man/3-a2x/"
description: "FBB::A2x – Objects performing ascii-to-x (anything) conversions"
---

<p>FBB::A2x – Objects performing ascii-to-x (anything) conversions</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bobcat/a2x&gt;
Linking option: -lbobcat</code></pre><h2>DESCRIPTION</h2>
<p><b>FBB::A2x</b> objects offer the <b>C++</b> equivalent of the standard <b>C++</b> string conversion functions like <i>stol, stoul, stod</i> etc. These standard <b>C++</b> string functions are extremely useful and should probably be preferred over using the members of <i>A2x</i> objects, but <i>A2x</i> offers additional benefits in that it generalizes these functions to <i>any</i> type that can be extracted from a <b>istream</b> objects.</p> <h2>NAMESPACE</h2>
<p><b>FBB</b> <br/> All constructors, members, and operators, mentioned in this man-page, are defined in the namespace <b>FBB</b>.</p> <h2>INHERITS FROM</h2>
<p><b>std::istringstream</b></p> <h2>CONSTRUCTORS</h2>
<dl> 
<dt>o</dt> 
<dd><b>A2x()</b>: <br/> This constructor constructs an empty <i>A2x</i> object. No information can be converted from a thus constructed <i>A2x</i> object.</dd> 
<dt>o</dt> 
<dd><b>A2x(char const *text)</b>: <br/> This constructor stores <i>text</i>. If <i>text</i> represents a textual value of some type, the <i>A2x</i> object may be used to initialize or assign this value to a variable of that particular type. Extraction, however is also still possible.</dd> 
<dt>o</dt> 
<dd><b>A2x(std::string const &amp;str)</b>: <br/> This constructor stores the text contained in <i>str</i>. If this text represents a textual value of some type, the <i>A2x</i> object may be used to initialize or assign this value to a variable of that particular type. Extraction is also still possible.  </dd>
</dl>
<p>The copy and move constructors are available.</p> <h2>STATIC MEMBER FUNCTION</h2>
<dl> 
<dt>o</dt> 
<dd><b>bool lastFail()</b>: <br/> This member returns <i>true</i> if the last conversion failed (i.e., the object’s <i>fail()</i> member returned <i>true</i> and returns <i>false</i> otherwise). This member allows checks on the success of the extraction/conversion using anonymous <i>A2x</i> objects. The member also returns <i>true</i> when no conversions have as yet been performed. <br/> Note that this member returns the value of a <i>thread_local</i> static member: different threads cannot inspect other threads’ <i>lastFail</i> status.  </dd>
</dl> <h2>MEMBER FUNCTION</h2>
<p>All members of the <b>istringstream</b> class are available.</p>
<dl> 
<dt>o</dt> 
<dd><b>Type to()</b>: <br/> This member returns any type <i>Type</i> supporting extractions from <i>i[string]streams</i>. If the extraction fails, the <i>A2x</i> object’s <i>good()</i> member returns <i>false</i>, and the <i>Type</i>’s default value is returned. This operator was implemented as a template member function. There is also a type conversion operator available (see below), but the member function variant may be preferred over the conversion operator in situations where explicit disambiguation is required (e.g., in cases where a conversion has no obvious type solution such as direct insertions) An example is provided in the <b>EXAMPLE</b> section below.  </dd>
</dl> <h2>OVERLOADED OPERATORS</h2>
<dl> 
<dt>o</dt> 
<dd><b>operator Type()</b>: <br/> Conversion to any type <i>Type</i> supporting extractions from <i>istreams</i>. If the extraction fails, the <i>A2x</i> object’s <i>good()</i> member will return <i>false</i>, and the <i>Type</i>’s default value is returned. This operator was implemented as a member template.</dd> 
<dt>o</dt> 
<dd><b>istream &amp;operator&gt;&gt;(istream &amp;, Type &amp;)</b>: <br/> Extraction to any type <i>Type</i> supporting extractions from <i>istreams</i>. If the extraction fails, the <i>A2x</i> object’s <i>good()</i> member returns <i>false</i>, and the <i>Type</i>’s default value is returned (this facility is implied by the fact that this class inherits from <b>istringstream</b>, but it’s probably useful to stress that the extraction operation is still available).</dd> 
<dt>o</dt> 
<dd><b>A2x &amp;operator=(char const *)</b>: <br/> Stores new text in the <i>A2x</i> object, resets the status flags to <i>ios::good</i>. If a 0-pointer is passed, an empty string is stored.</dd> 
<dt>o</dt> 
<dd><b>A2x &amp;operator=(std::string const &amp;)</b>: <br/> Stores the text stored in the <i>std::string</i> argument in the <i>A2x</i> object, resets the status flags to <i>ios::good</i>.  </dd>
</dl>
<p>The overloaded assignment operator is available</p> <h2>EXAMPLE</h2>
<pre>    int x = A2x(&quot;12&quot;);
    A2x a2x(&quot;12.50&quot;);
    double d;
    d = a2x;
    a2x = &quot;err&quot;;
    d = a2x;        // d now 0
    a2x = &quot; a&quot;;
    char c = a2x;   // c now ’a’
                    // explicit conversion to `double’
    cout &lt;&lt; A2x(&quot;12.4&quot;).to&lt;double&gt;() &lt;&lt; endl;
        </pre>
 <h2>FILES</h2>
<p><i>bobcat/a2x</i> - defines the class interface</p> <h2>SEE ALSO</h2>
<p><b>bobcat</b>(7), <b>x2a</b>(3bobcat)</p> <h2>BUGS</h2>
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
