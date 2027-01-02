---
title: "VistaIOdictionary(3)"
name: "vistaiodictionary"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vistaiodictionary/"
description: "VistaIOdictionary – representation of a keyword/value mapping"
---

<p>VistaIOdictionary – representation of a keyword/value mapping</p> <h2>SYNPOSIS</h2>
<pre><b>VistaIODictEntry </b><i>dictionary</i><b>[] = {</b></pre> <pre>{ &quot;<i>keyword</i>&quot;, <i>integer_value</i> },
{ &quot;<i>keyword</i>&quot;, 0, <i>string_value</i> },
...
{ NULL }</pre> <pre>};</pre> <h2>DESCRIPTION</h2>
<p>This manual page documents a data structure, called a <i>dictionary</i>, for describing a mapping between keywords and values. Dictionaries are used by the Vista library to interpret keywords present in command line options and in data files. Library routines are available for locating dictionary entries by keyword and by value.</p> <h3>Data Structure</h3>
<pre>typedef struct {</pre> <pre>VistaIOStringConst keyword;	/* keyword string */
VistaIOLong ivalue;	/* value, if an integer */
VistaIOStringConst svalue;	/* value, if a string */
VistaIOBoolean icached;	/* whether integer value cached */
VistaIOBoolean fcached;	/* whether float value cached */
VistaIODouble fvalue;	/* cached floating-point value */</pre> <pre>} VistaIODictEntry;
</pre>
<p>The dictionary data structure is designed to permit any string or numeric value to be associated with a keyword, and to permit the use of statically-initialized dictionaries.</p>
<p>A dictionary is an array of <b>VistaIODictEntry</b> structures. The last entry in the array has a <i>keyword</i> field of <small><b>NULL</b></small> while each preceding entry contains both a keyword and a value. When the dictionary is initialized each value can be represented either as an integer in the <i>ivalue</i> field (in which case <i>svalue</i> must be <small><b>NULL</b></small>) or as a string pointed to by the <i>svalue</i> field (in which case the <i>ivalue</i> field is irrelevant). A floating point number is incorporated as a string value containing the number in printable form. The ``EXAMPLES'' section, below, shows typical code for establishing dictionaries.</p>
<p>Other fields of the <b>VistaIODictEntry</b> are only used internally by the <b>VistaIOLookupDictValue</b> routine, which provides one form of access to dictionaries. The fields are used to cache the results of having converted a string value to an integer or a floating-point number. When an entry contains a string value (<i>svalue</i> is not <small><b>NULL</b></small>) then <i>icached</i> and <i>fcached</i> indicate whether or not equivalent integer and floating-point values are also cached in <i>ivalue</i> and <i>fvalue</i>. When creating a dictionary, initialize <i>icached</i> and <i>fcached</i> to zero; this need not be done explicitly if the dictionary is initialized statically as shown under ``EXAMPLES''.</p> <h3>Routines</h3>
<p>With the following routines a dictionary entry can be located either by keyword or by value. Both routines search a dictionary sequentially from first entry to last, returning the first matching entry encountered.</p>
<p><b>VistaIODictEntry *VistaIOLookupDictKeyword (VistaIODictEntry *<i>dict</i>,</b> <b>VistaIOStringConst <i>keyword</i>)</b></p>
<dl> 
 
<dd><b>VistaIOLookupDictEntry</b> searches the dictionary <i>dict</i> for an entry whose keyword is <i>keyword</i>. It returns a pointer to the entry, if found, or <small><b>NULL</b></small> otherwise.</dd>
</dl>
<p><b>VistaIODictEntry *VistaIOLookupDictValue (VistaIODictEntry *<i>dict</i>,</b> <b>VistaIORepnKind <i>repn</i>, <i>type value</i>)</b></p>
<dl> 
 
<dd><b>VistaIOLookupDictValue</b> searches the dictionary <i>dict</i> for an entry whose value is <i>value</i>. The value to be searched for can be specified in any of several representations; that chosen is indicated by <i>repn</i>. Then <i>type</i> is one of <b>VistaIOBit</b>, <b>VistaIOUByte</b>, <b>VistaIOSByte</b>, <b>VistaIOShort</b>, <b>VistaIOLong</b>, <b>VistaIOFloat</b>, <b>VistaIODouble</b>, <b>VistaIOBoolean</b>, or <b>VistaIOString</b>, depending on <i>repn</i>. <b>VistaIOLookupDictValue</b><b> returns a</b> <b>pointer to the entry, if found, or</b> <small><b>NULL</b></small> otherwise.</dd>
</dl> <h3>Built-in Dictionaries</h3>
<p>The following dictionaries are already included in the library:</p>
<dl> 
<dt><b>VistaIOBooleanDict</b></dt> 
<dd>maps between the keywords <b>false</b>, <b>true</b>, <b>no</b>, <b>yes</b>, <b>off</b>, and <b>on</b> and the values <small><b>FALSE</b></small> and <small><b>TRUE</b></small></dd> 
<dt><b>VistaIONumericRepnDict</b></dt> 
<dd>maps between the keywords <b>bit</b>, <b>ubyte</b>, <b>sbyte</b>, <b>short</b>, <b>long</b>, <b>float</b><b>, and </b><b>double</b><b> and the values </b><b>VistaIOBitRepn</b><b> through </b><b>VistaIODoubleRepn</b><b>.</b></dd>
</dl> <h2>EXAMPLES</h2>
<p>This dictionary describes a mapping between keywords and integers:</p>

 <pre>VistaIODictEntry VistaIOBooleanDict[] = {</pre> <pre>{ &quot;false&quot;, FALSE }, { &quot;true&quot;, TRUE },
{ &quot;no&quot;, FALSE }, { &quot;yes&quot;, TRUE },
{ &quot;off&quot;, FALSE }, { &quot;on&quot;, TRUE },
{ NULL }</pre> <pre>};</pre> 
<p>This dictionary describes a mapping between keywords and floating point numbers:</p>

 <pre>VistaIODictEntry ConstantDict[] = {</pre> <pre>{ &quot;zero&quot;, 0 }, { &quot;one&quot;, 1 },
{ &quot;pi&quot;, 0, &quot;3.14159&quot; }, { &quot;e&quot;, 0, &quot;2.7182818&quot; },
{ NULL }</pre> <pre>};</pre> 
<p>This dictionary describes a mapping between keywords and strings:</p>

 <pre>VistaIODictEntry TitleDict[] = {</pre> <pre>{ &quot;Clinton&quot;, 0, &quot;President of the U.S.A.&quot; },
{ &quot;Major&quot;, 0, &quot;Prime Minister of Great Britain&quot; },
{ &quot;Mulroney&quot;, 0, &quot;Prime Minister of Canada&quot; }, 
{ NULL }</pre> <pre>};</pre>  <h2>AUTHOR</h2>
<p>Art Pope &lt;pope@cs.ubc.ca&gt;</p>
<p>Adaption to vistaio: Gert Wollny &lt;gw.fossdev@gmail.com&gt;</p>
