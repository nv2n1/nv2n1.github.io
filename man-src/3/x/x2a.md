---
title: "x2a(3)"
name: "x2a"
section: "3"
letter: "x"
url: "/docs/linux/man/3-x2a/"
description: "FBB::X2a – Objects performing x-to-Ascii conversions"
---

<p>FBB::X2a – Objects performing x-to-Ascii conversions</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bobcat/x2a&gt;
Linking option: -lbobcat</code></pre><h2>DESCRIPTION</h2>
<p><b>FBB:X2a</b> objects convert values of any (insertable) type to text. The returned text is automatically made available as a standard <b>C++</b> string.</p>
<p><i>X2a</i> was developed well before the <i>std::to_string</i> function became available. In many cases that latter function can often be used instead of using <i>X2a</i>: it is available for standard types. However, if another type must be used then <i>X2a</i> may still come in handy.</p> <h2>NAMESPACE</h2>
<p><b>FBB</b> <br/> All constructors, members, operators and manipulators, mentioned in this man-page, are defined in the namespace <b>FBB</b>.</p> <h2>INHERITS FROM</h2>
<p><b>std::ostringstream</b></p> <h2>CONSTRUCTORS</h2>
<dl> 
<dt>o</dt> 
<dd><b>X2a(T const &amp;value)</b>: <br/> In this constructor <i>T</i> may be any type that can be inserted into an <i>o[string]stream</i>.</dd> 
<dt>o</dt> 
<dd><b>X2a(double value, size_t behind)</b>: <br/> Double <i>value</i> is truncated to <i>behind</i> digits behind the decimal dot. If a value doesn’t occupy <i>behind</i> digits behind the decimal point, then missing digits are added as <i>0</i>. For example, a value of 7.1, will be displayed as 7.10 if two digits behind the decimal dot are requested. A value of 7 will be displayed as 7.00.</dd> 
<dt>o</dt> 
<dd><b>X2a(double value, size_t width, size_t behind, std::ios::fmtflags</b> <b>flags = std::ios::right)</b>: <br/> The value is displayed over <i>width</i> character positions, extending the amount if the value so requires. The converted value is placed right-aligned into the field of <i>width</i> characters.  </dd>
</dl>
<p>The copy constructor and the copy assignment operator are available.</p> <h2>STATIC MEMBER FUNCTION</h2>
<dl> 
<dt>o</dt> 
<dd><b>bool lastFail()</b>: <br/> This member returns <i>true</i> if the last conversion failed (i.e., the object’s <i>fail()</i> member returned <i>true</i> and returns <i>false</i> otherwise). This member allows checks on the success of the extraction/conversion using anonymous <i>A2x</i> objects. The member also returns <i>true</i> when no conversions have as yet been performed. <br/> Note that this member is a thread-unsafe <i>static</i> member: in a multithreaded program locks may be required to ensure that the proper conversion result is inspected.  </dd>
</dl> <h2>MEMBER FUNCTIONS</h2>
<p>All members of <b>std::ostringstream</b> are available, as <b>FBB::X2a</b> inherits from this class. In particular <i>ostringstream::str()</i> can be used to obtain the content of an <i>X2a</i> object’s text buffer.</p> <h2>OVERLOADED OPERATORS</h2>
<dl> 
<dt>o</dt> 
<dd><b>operator std::ostream &amp;operator&lt;&lt;(std::ostream &amp;ostr, X2a const &amp;x2a)</b>: <br/> This conversion operator inserts the textual representation of the <i>x2a</i> parameter value into the provided <i>ostream</i>.</dd> 
<dt>o</dt> 
<dd><b>operator std::string const() const</b>: <br/> this conversion operator returns the information stored inside the <b>FBB::X2a</b> object.  </dd>
</dl> <h2>EXAMPLE</h2>
<pre>    string is(X2a(5));      // initializes `is’ with &quot;5&quot;
    string ds(X2a(5.25));   // initializes `ds’ with &quot;5.25&quot;
    cout &lt;&lt; X2a(7.0 / 3, 4) &lt;&lt; endl;
                            // display a value using 4 digits behind the
                            // decimal dot.
    cout &lt;&lt; X2a(7.0 / 3, 8, 4) &lt;&lt; endl;
                            // display a value over 8 positions, right
                            // adjusted, 4 digits behind the decimal dot.
    cout &lt;&lt; X2a(7.0 / 3, 8, 4, std::ios::left) &lt;&lt; endl;
                            // display a value over 8 positions, left
                            // adjusted, 4 digits behind the decimal dot.
        </pre>
 <h2>FILES</h2>
<p><i>bobcat/x2a</i> - defines the class interface</p> <h2>SEE ALSO</h2>
<p><b>bobcat</b>(7), <b><a href="/docs/linux/man/3-a2x/">a2x</a></b>(3bobcat)</p> <h2>BUGS</h2>
<p>none reported</p> <h2>BOBCAT PROJECT FILES</h2>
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
