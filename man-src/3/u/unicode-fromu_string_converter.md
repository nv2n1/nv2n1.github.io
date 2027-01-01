---
title: "unicode::fromu_string_converter(3)"
name: "unicode-fromu_string_converter"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unicode-fromu_string_converter/"
description: "unicode::string_converter, unicode::tou_string_converter, unicode::fromu_string_converter – Converting output iterators"
---

<p>unicode::string_converter, unicode::tou_string_converter, unicode::fromu_string_converter – Converting output iterators</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;courier-unicode.h&gt;
std::vector&lt;std::string&gt; strings;
unicode::string_converter converter{
	std::back_inserter(strings),
	unicode::iso_8859_1,
	unicode::utf_8
};
std::vector&lt;std::u32string&gt; ustrings;
auto ustring_iter=std::back_inserter(ustrings);
unicode::tou_string_converter touconverter{
	ustring_iter,
	unicode::utf_8
};
unicode::fromu_string_converter fromuconverter{
	std::back_inserter(strings);
	unicode::utf_8
};
*converter++ = "Hello world!\n";
*touconvert++ = "Hello world!\n";
*fromuconverter++ = U"Hello world!\n";
if (converter.errflag)
{
	//
}
auto final_value=fromuconverter.iter();</code></pre><h2>DESCRIPTION</h2>
<p>These string_converter template classes implement output iterators that iterate over entire string objects. In most cases the template parameters are specified by the defined deduction guides for the templates' constructors.</p>
<p>The first parameter to each template's constructor is another output iterator. Iterating the template instance over each string results in converting the string, and then using the output iterator that was passed to the constructor iterating over the results of the conversion.</p> <h3>Template functionality</h3>
<table> <tr> <td><b>unicode template</b></td> <td><b>Iterates over</b></td> <td><b>Parameter iterates over</b></td> </tr> <tr> <td>string_converter</td> <td>std::string</td> <td>std::string</td> </tr> <tr> <td>fromu_string_converter</td> <td>std::u32string</td> <td>std::string</td> </tr> <tr> <td>tou_string_converter</td> <td>std::string</td> <td>std::u32string</td> </tr>
</table>
 <h3>Additional constructor parameters</h3>
<table> <tr> <td><b>unicode template</b></td> <td><b>Additional template parameters</b></td> <td> </td> </tr> <tr> <td>string_converter</td> <td>&quot;from&quot; and &quot;to&quot; character sets</td> <td> </td> </tr> <tr> <td>fromu_string_converter</td> <td>&quot;to&quot; character set</td> <td> </td> </tr> <tr> <td>tou_string_converter</td> <td>&quot;from&quot; character set</td> <td> </td> </tr>
</table>

<p>unicode::string_converter is an output iterator over std::string strings. It takes the std::string strings it iterates over, converts them from one character set to another one, and the output iterator that gets passed to its constructor iterates over each converted std::string.</p>
<p>unicode::fromu_string_converter is an output iterator over std::u32string strings. It takes the std::u32string strings it iterates, converts them to string in the soecufued character set, and the output iterator that gets passed to its constructor iterates over rach converted std::string.</p>
<p>unicode::tou_string_converter is an output iterator over std::string strings. It takes the std::string strings it iterates, converts them to Unicode, using the specified character set, and the output iterator that gets passed to its constructor iterates over each converted std::u32strings.</p> <h3>Template parameters</h3>
<p>These string_converter templates have one template parameter. In most cases it's sufficient to have it deduced from the constructor. The template parameter is deduced from the first constructor parameter, an output iterator “T” as follows:</p>
<p>T is passed by reference</p>
<p>The template parameter is “&lt;T &amp;&gt;”</p>
<p>T is passed by value</p>
<p>The template parameter is “&lt;T&gt;”</p>
<p>If the output iterator gets passed by reference, continuing to iterate the string_converter after the passed in constructor gets destroyed results in undefined behavior. The output iterator must exist as long as the string_converter iterates.</p>
<p>Passing the output iterator by value moves it, and the moved iterator will exist until the string_converter is destroyed.</p> <h3>Template members</h3>
<p>The iter() method returns the reference to the current value of the iterator that was passed to the constructor. It is typically used to obtain the output iterator that was passed by value to the constructor, after finishing iterating over the converted strings.</p>
<p>The <i>errflag</i> bool indicates whether a conversion error occured during iteration (an iterated-over string could not be converted).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-courier-unicode/">courier-unicode</a></b>(7),</p> <h2>AUTHOR</h2>
<p><b>Sam Varshavchik</b></p>
<p>Author</p>
