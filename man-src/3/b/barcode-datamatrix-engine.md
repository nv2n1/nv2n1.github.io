---
title: "Barcode::DataMatrix::Engine(3)"
name: "barcode-datamatrix-engine"
section: "3"
letter: "b"
url: "/docs/linux/man/3-barcode-datamatrix-engine/"
description: "Barcode::DataMatrix::Engine – The engine which generates the data matrix bitmap."
---

<p>Barcode::DataMatrix::Engine – The engine which generates the data matrix bitmap.</p> <h3>DEBUG</h3>
<p>Turn on/off general debugging information.</p> <h3>E_ASCII</h3>
<p>Represent the ASCII encoding type.</p> <h3>E_C40</h3>
<p>Represent the C40 encoding type. (upper case alphanumeric)</p> <h3>E_TEXT</h3>
<p>Represent the TEXT encoding type. (lower case alphanumeric)</p> <h3>E_BASE256</h3>
<p>Represent the BASE256 encoding type.</p> <h3>E_NONE</h3>
<p>Represent the when there is no encoding type.</p> <h3>E_AUTO</h3>
<p>Represent the when the encoding type is automatically set.</p> <h3>Types</h3>
<p>Return a list of encoding types.</p> <h3>stringToType (type_name)</h3>
<p>Return the integer representing the type from the type name.</p> <h3>typeToString (type_integer)</h3>
<p>Return the type name from the integer representing the type.</p> <h3>stringToFormat (format_string)</h3>
<p>Convert a &quot;width x height&quot; format string into an internal format specification.</p> <h3>setType (type_name)</h3>
<p>Set the encoding type from the given type name.</p> <h3>new</h3>
<p>Construct a &quot;Barcode::DataMatrix::Engine&quot; object.</p> <h3>init</h3>
<p>Initialize some of the basic &quot;Barcode::DataMatrix::Engine&quot; data.</p> <h3>ProcessTilde</h3>
<p>Handle special or control characters, which are prefixed by a tilde &quot;~&quot; when encoding.</p> <h3>CalcReed (ai, err)</h3>
<p>Return the message as a Reed-Solomon encoded array.</p> <h3>A253 (i, j)</h3>
<p>Return padding codewords via the 253-state algorithm.</p>
<p>For more information see &lt;http://grandzebu.net/informatique/codbar-en/datamatrix.htm&gt;.</p>
<p>The relevant text for this algorithm is reproduced here.</p>
<p>If the symbol is not full, pad &quot;CW&quot;s are required. After the last data &quot;CW&quot;, the 254 &quot;CW&quot; indicates the end of the datas or the return to ASCII method. First padding &quot;CW&quot; is 129 and next padding &quot;CW&quot;s are computed with the 253-state algorithm.</p>
<p><i>The 253-state algorithm</i></p>
<p>Let &quot;P&quot; be the number of data &quot;CW&quot;s from the beginning of the data, &quot;R&quot; a pseudo random number and &quot;CW&quot; the required pad &quot;CW&quot;.</p>

<pre>    R = ((149 * P) MOD 253) + 1
    CW = (129 + R) MOD 254
</pre> <h3>CreateBitmap</h3>
<p>Generate and return the bitmap representing the message.</p> <h3>ecc (format, ai)</h3>
<p>Return the ECC200 (DataMatrix) array, formatted for the appropriate matrix size.</p> <h3>isIDigit (character_code)</h3>
<p>Return true if the character code represents a digit.</p> <h3>isILower (character_code)</h3>
<p>Return true if the character code represents a lower case letter.</p> <h3>isIUpper (character_code)</h3>
<p>Return true if the character code represents an upper case letter.</p> <h3>DetectEncoding</h3>
<p>Detect the encoding type.</p> <h3>EncodeASCII (i, ai, ai1, as)</h3>
<p>Encode the message as ASCII.</p> <h3>SelectEncoding (j, ai, i)</h3>
<p>Select a new encoding type for the message.</p> <h3>EncodeC40TEXT (i, ai, ai1, ai2, flag, flag1, flag2)</h3>
<p>Encode the message as C40/TEXT.</p> <h3>state255 (V, P)</h3>
<p>The 255-state algorithm. Used when encoding strings with the BASE256 type.</p>
<p>This information originally from &lt;http://grandzebu.net/informatique/codbar-en/datamatrix.htm&gt;.</p>
<p>Let &quot;P&quot; the number of data &quot;CW&quot;s from the beginning of datas (&quot;CW&quot; = code word). Let &quot;R&quot; be a pseudo random number, &quot;V&quot; the base 256 &quot;CW&quot; value and &quot;CW&quot; the required &quot;CW&quot;.</p>

<pre>    R = ((149 * P) MOD 255) + 1
    CW = (V + R) MOD 256
</pre> <h3>hexary (src)</h3>
<p>Return a string representation of the input hexadecimal number.</p> <h3>EncodeBASE256 (i, hint, src, stat, res, flag)</h3>
<p>Encode the message as BASE256.</p> <h3>GenData (ai)</h3>
<p>Generate and return the data for the DataMatrix bitmap from the input array.</p> <h3>FillBorder (ai, i, j, k, l)</h3>
<p>Fill the border of the ECC200 data matrix bitmap.</p> <h3>FillCharData (ncol, nrow, array)</h3>
<p>Fill the data matrix with the character data in the given message array.</p>
