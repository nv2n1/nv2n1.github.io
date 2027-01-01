---
title: "he(1)"
name: "he"
section: "1"
letter: "h"
url: "/docs/linux/man/1-he/"
description: "he – encode/decode HTML entities just like a browser would"
---

<p><code>he</code> – encode/decode HTML entities just like a browser would</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>he</code></td> <td>[<code>--escape</code> <var>string</var>] <br/> [<code>--encode</code> <var>string</var>] <br/> [<code>--encode</code> <code>--use-named-refs</code> <code>--everything</code> <code>--allow-unsafe</code> <var>string</var>] <br/> [<code>--decode</code> <var>string</var>] <br/> [<code>--decode</code> <code>--attribute</code> <var>string</var>] <br/> [<code>--decode</code> <code>--strict</code> <var>string</var>] <br/> [<code>-v</code> | <code>--version</code>] <br/> [<code>-h</code> | <code>--help</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>he</code> encodes/decodes HTML entities in strings just like a browser would.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--escape</b></dt> 
<dd>Take a string of text and escape it for use in text contexts in XML or HTML documents. Only the following characters are escaped: `&amp;`, `&lt;`, `&gt;`, `&quot;`, and `'`.</dd> 
<dt><b>--encode</b></dt> 
<dd>Take a string of text and encode any symbols that aren't printable ASCII symbols and that can be replaced with character references. For example, it would turn `©` into `&amp;#xA9;`, but it wouldn't turn `+` into `&amp;#x2B;` since there is no point in doing so. Additionally, it replaces any remaining non-ASCII symbols with a hexadecimal escape sequence (e.g. `&amp;#x1D306;`). The return value of this function is always valid HTML.</dd> 
<dt><b>--encode --use-named-refs</b></dt> 
<dd>Enable the use of named character references (like `&amp;copy;`) in the output. If compatibility with older browsers is a concern, don't use this option.</dd> 
<dt><b>--encode --everything</b></dt> 
<dd>Encode every symbol in the input string, even safe printable ASCII symbols.</dd> 
<dt><b>--encode --allow-unsafe</b></dt> 
<dd>Encode non-ASCII characters only. This leaves unsafe HTML/XML symbols like `&amp;`, `&lt;`, `&gt;`, `&quot;`, and `'` intact.</dd> 
<dt><b>--encode --decimal</b></dt> 
<dd>Use decimal digits rather than hexadecimal digits for encoded character references, e.g. output `&amp;#169;` instead of `&amp;#xA9;`.</dd> 
<dt><b>--decode</b></dt> 
<dd>Takes a string of HTML and decode any named and numerical character references in it using the algorithm described in the HTML spec.</dd> 
<dt><b>--decode --attribute</b></dt> 
<dd>Parse the input as if it was an HTML attribute value rather than a string in an HTML text content.</dd> 
<dt><b>--decode --strict</b></dt> 
<dd>Throw an error if an invalid character reference is encountered.</dd> 
<dt><b>-v, --version</b></dt> 
<dd>Print he's version.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Show the help screen.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The <code>he</code> utility exits with one of the following values:</p>

<dl> 
<dt><code>0</code></dt> 
<dd><code>he</code> did what it was instructed to do successfully; either it encoded/decoded the input and printed the result, or it printed the version or usage message.</dd> 
<dt><code>1</code></dt> 
<dd><code>he</code> encountered an error.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><b>he --escape '&lt;script&gt;alert(1)&lt;/script&gt;'</b></dt> 
<dd>Print an escaped version of the given string that is safe for use in HTML text contexts, escaping only `&amp;`, `&lt;`, `&gt;`, `&quot;`, and `'`.</dd> 
<dt><b>he --decode '&amp;copy;&amp;#x1D306;'</b></dt> 
<dd>Print the decoded version of the given HTML string.</dd> 
<dt><b>echo '&amp;copy;&amp;#x1D306;' | he --decode</b></dt> 
<dd>Print the decoded version of the HTML string that gets piped in.</dd>
</dl> <h2>BUGS</h2>
<p>he's bug tracker is located at &lt;https://github.com/mathiasbynens/he/issues&gt;.</p> <h2>AUTHOR</h2>
<p>Mathias Bynens &lt;https://mathiasbynens.be/&gt;</p> <h2>WWW</h2>
<p>&lt;https://mths.be/he&gt;</p>
