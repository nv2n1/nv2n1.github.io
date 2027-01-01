---
title: "ldc(3)"
name: "ldc"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldc/"
description: "FBB::LDC – Converts (large) digital values to characters"
---

<p>FBB::LDC – Converts (large) digital values to characters</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bobcat/LDC&gt;
Linking option: -lbobcat</code></pre><h2>DESCRIPTION</h2>
<p>Objects of the class <i>LDC</i> (Large Digital Converter) convert (large) digital values (like values handled by the class <i>BigInt</i> (cf. <b><a href="/docs/linux/man/3-bigint/">bigint</a></b>(3bobcat))) to character representations using radices from 2 through 36. For radices larger than 10 letters are used, using <i>a</i> through <i>z</i> to represent the (decimal) values 10 through 36. When specifying radices outside of this range an exception is thrown.</p>
<p>Alternatively, the digits of the converted number can be provided in a <i>std::string</i> argument, where the string’s first character (at index 0) is used for value 0, the next character for value 1, etc., until the string’s last character. In that case the string’s length defines the number system that is used for converting the (large) digital value. Usually the first 10 characters will be <i>&quot;0123456789&quot;</i>, but LDC doesn’t enforce that. Instead, any series of characters can be specified, in which case the character at index <i>idx</i> is used to represent value <i>idx</i> in the converted value string. E.g., when specifying <i>&quot;abcdefghij&quot;</i> the hexadecimal value <i>&quot;deadbeef&quot;</i> is converted to <i>&quot;dhdfjciffj&quot;</i> instead of <i>&quot;3735928559&quot;</i>, which is the normally used decimal digit representation. Digit strings must at least contain two characters or an exception is thrown.</p> <h2>NAMESPACE</h2>
<p><b>FBB</b> <br/> All constructors, members, operators and manipulators, mentioned in this man-page, are defined in the namespace <b>FBB</b>.</p> <h2>INHERITS FROM</h2>
<p>-</p> <h2>CONSTRUCTORS</h2>
<dl> 
<dt>o</dt> 
<dd><b>LDC()</b>: <br/> The default constructor initializes its value to 0;</dd> 
<dt>o</dt> 
<dd><b>LDC(std::string const &amp;hexNr, size_t radix = 10)</b>: <br/> The bytes of the string <i>hexNr</i> contains the character representation of a hexadecimal value, which is converted to its equivalent representation using the <i>radix</i> number system. The string <i>hexNr</i> should not begin with <i>0x</i>, but its first character should be the value’s most significant digit. E.g., <i>LDC ldc{ &quot;12345&quot; }</i> is converted to decimal 74565 (in this example <i>&quot;12345&quot;</i> is first converted to a <i>std::string</i>, which is then passed on to <i>ldc’s</i> constructor). <i>hexNr</i> may not be empty or an exception is thrown;</dd> 
<dt>o</dt> 
<dd><b>LDC(std::string const &amp;hexNr, std::string const &amp;digits)</b>: <br/> Same as the previous constructor, but the number system is inferred from <i>digits’s</i> length, using its first character to represent value 0, and its last character to represent the final digit of the inferred number system;</dd> 
<dt>o</dt> 
<dd><b>LDC(size_t nBytes, char const *bytes, size_t radix = 10)</b>: <br/> The bytes of the string <i>bytes</i> contains the character representation of a hexadecimal value, which is converted to its equivalent representation using <i>radix</i>. The string <i>bytes</i> should not begin with <i>0x</i>, but its first character should be the value’s most significant digit. E.g., <i>LDC{ 5, &quot;12345&quot; }</i> is converted to decimal 74565. <i>nBytes</i> must be at least 1 or an exception is thrown;</dd> 
<dt>o</dt> 
<dd><b>LDC(size_t nBytes, char const *bytes, std::string const &amp;digits)</b>: <br/> Same as the previous constructor, but the number system and the digit characters are inferred from <i>digits</i>;</dd> 
<dt>o</dt> 
<dd><b>LDC(BigInt const &amp;bigInt, size_t radix = 10)</b>: <br/> <i>BigInt’s</i> value is converted to its equivalent representation using <i>radix</i>;</dd> 
<dt>o</dt> 
<dd><b>LDC(BigInt const &amp;bigInt, std::string const &amp;digits)</b>: <br/> Same as the previous constructor, but the number system and the digit characters are inferred from <i>digits</i>.  </dd>
</dl>
<p>Copy and move constructors (and assignment operators) are available.</p> <h2>OVERLOADED OPERATORS</h2>
<p>In addition to the standard copy- and move-assignment operators the following operators are available:</p>
<dl> 
<dt>o</dt> 
<dd><b>LDC &amp;operator=(std::string const &amp;hexNr)</b>: <br/> The operator’s rhs is the character representation of a hexadecimal number, which is assigned to the <i>LDC</i> object. The object converts <i>hexNr</i> to its decimal representation (see also the members <i>set</i>, below). <br/> Example: <pre>LDC ldc;            // initialized with some value
ldc = &quot;12345&quot;;      // assign a new value
cout &lt;&lt; ldc &lt;&lt; ’\n’ // displays 74655
        </pre> The rhs value may not be empty or an exception is thrown;</dd> 
<dt>o</dt> 
<dd><b>std::string operator()(size_t power, char sep = ’\’’) const</b>: <br/> The converted value is returned using separator <i>sep</i> before each multiple of <i>power</i> digits. E.g., when <i>ldc</i> contains the converted value <i>3735928559</i> then <i>ldc(3)</i> returns the string <i>3.735.928.559</i>.  </dd>
</dl> <h2>FREE FUNCTION IN THE FBB NAMESPACE</h2>
<dl> 
<dt>o</dt> 
<dd><b>std::ostream &amp;operator&lt;&lt;(std::ostream &amp;out, LDC const &amp;ldc)</b>: <br/> The insertion operator inserts the converted value into <i>out</i>, returning <i>out</i>.  </dd>
</dl> <h2>MEMBER FUNCTIONS</h2>
<dl> 
<dt>o</dt> 
<dd><b>void set(std::string const &amp;hexNr, size_t radix = 10)</b>: <br/> The <i>LDC</i> object’s converted value is set to the hexadecimal value <i>hexNr</i>, converted to number system <i>radix</i>. <i>hexNr</i> may not be empty or an exception is thrown ;</dd> 
<dt>o</dt> 
<dd><b>void set(std::string const &amp;hexNr, std::string const &amp;digits)</b>: <br/> Same as the previous member, but converting <i>hexNr</i> to the number system and number characters defined by <i>digits</i>;</dd> 
<dt>o</dt> 
<dd><b>void set(size_t nBytes, char const *bytes, size_t radix = 10)</b>: <br/> The <i>LDC</i> object’s converted value is set to the hexadecimal value stored in the <i>nBytes</i> bytes of <i>bytes</i>, converted to number system <i>radix</i>. <i>nBytes</i> must be at least 1 or an exception is thrown;</dd> 
<dt>o</dt> 
<dd><b>void set(size_t nBytes, char const *bytes, std::string const &amp;digits)</b>: <br/> Same as the previous member, but converting <i>bytes</i> to the number system and number characters defined by <i>digits</i>;</dd> 
<dt>o</dt> 
<dd><b>std::string const &amp;str() const</b>: <br/> The <i>LDC</i> object’s converted value is returned;</dd> 
<dt>o</dt> 
<dd><b>void swap(LDC &amp;other)</b>: <br/> The <i>other</i> LDC object and the current <i>LDC</i> object are swapped.  </dd>
</dl> <h2>EXAMPLE</h2>
<pre>#include &lt;iostream&gt;
#include &lt;bobcat/ldc&gt;
using namespace std;
using namespace FBB;
int main(int argc, char **argv)
{
    string value = &quot;1122334455667788aabbcc&quot;;
    size_t radix = 10;
    LDC digits{ value, &quot;0123456789ABCDEF&quot; };
    LDC ldc{ value, radix };
    cout &lt;&lt; &quot;radix = &quot; &lt;&lt; radix &lt;&lt; &quot;\n&quot;
            &quot;value = &quot; &lt;&lt; value &lt;&lt; &quot;\n&quot;
            &quot;digits: &quot; &lt;&lt; digits &lt;&lt; &quot;\n&quot;
            &quot;   LDC: &quot; &lt;&lt; ldc &lt;&lt; &quot;\n&quot;
            &quot;        &quot; &lt;&lt; ldc(3, ’.’) &lt;&lt; ’\n’;
}
// shows:
//     radix = 10
//     value = 1122334455667788aabbcc
//     digits: 1122334455667788AABBCC
//        LDC: 20713245101768454273940428
//             20.713.245.101.768.454.273.940.428
</pre>
 <h2>FILES</h2>
<p><i>bobcat/ldc</i> - defines the class interface</p> <h2>SEE ALSO</h2>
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
