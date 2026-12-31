---
title: "xmparsemapping(3)"
name: "xmparsemapping"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmparsemapping/"
description: "XmParseMapping – Data type for a compound string parse mapping \"XmParseMapping\" \"data types\" \"XmParseMapping\""
---

<p><b>XmParseMapping</b> – Data type for a compound string parse mapping &quot;XmParseMapping&quot; &quot;data types&quot; &quot;XmParseMapping&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>XmParseMapping</b> is an opaque data type for a parse mapping used by <b>XmStringParseText</b> to create a compound string. A parse mapping contains a pattern to be matched in text being parsed to create a compound string. It also contains a compound string, or a function to be invoked to provide a compound string, to be included in the compound string being created whenever the pattern is matched.</p>
<p>An application uses a resource-style interface to specify components for an <b>XmParseMapping</b>. <b>XmParseMappingCreate</b> creates a parse mapping, using a resource-style argument list. <b>XmParseMappingGetValues</b> and <b>XmParseMappingSetValues</b> retrieve and set the components of a parse mapping. <b>XmParseMappingFree</b> recovers memory used by a parse mapping. <b>XmParseTable</b> is an array of <b>XmParseMapping</b> objects.</p>
<p>The <b>XmNinvokeParseProc</b> resource is a function of type <b>XmParseProc</b>, which is defined as follows:</p>

<pre>XmIncludeStatus (*XmParseProc) (<i>text_in_out, text_end, type, tag, entry, pattern_length,</i>
<i>str_include, call_data</i>)
        XtPointer *<i>text_in_out</i>;
        XtPointer <i>text_end</i>;
        XmTextType <i>type</i>;
        XmStringTag <i>tag</i>;
        XmParseMapping <i>entry</i>;
        int <i>pattern_length</i>;
        XmString *<i>str_include</i>;
        XtPointer <i>call_data</i>;</pre>
<p>A parse procedure provides an escape mechanism for arbitrarily complex parsing. This procedure is invoked when a pattern in the input text is matched with a pattern in a parse mapping whose <b>XmNincludeStatus</b> is <b>XmINVOKE</b>.</p>
<p>The input text is a pointer to the first byte of the pattern that was matched to trigger the call to the parse procedure. The parse procedure consumes as many bytes of the input string as it needs and sets the input text pointer to the following byte. It returns a compound string to be included in the compound string being constructed, and it also returns an <b>XmIncludeStatus</b> indicating how the returned compound string should be handled. If the parse procedure does not set the input text pointer ahead by at least one byte, the parsing routine continues trying to match the input text with the patterns in the remaining parse mappings in the parse table. Otherwise, the parsing routine begins with the new input text pointer and tries to match the input text with patterns in the parse mappings starting at the beginning of the parse table.</p>
<dl> 
<dt><i>text_in_out</i></dt> 
<dd>Specifies the text being parsed. The value is a pointer to the first byte of text matching the pattern that triggered the call to the parse procedure. When the parse procedure returns, this argument is set to the position in the text where parsing should resume—that is, to the byte following the last character parsed by the parse procedure.</dd> 
<dt><i>text_end</i></dt> 
<dd>Specifies a pointer to the end of the <i>text_in_out</i> string. If <i>text_end</i> is NULL, the string is scanned until a NULL character is found. Otherwise, the string is scanned up to but not including the character whose address is <i>text_end</i>.</dd> 
<dt><i>type</i></dt> 
<dd>Specifies the type of text and the tag type. If a locale tag should be created, <i>type</i> has a value of either <b>XmMULTIBYTE_TEXT</b> or <b>XmWIDECHAR_TEXT</b>. If a charset should be created, <i>type</i> has a value of <b>XmCHARSET_TEXT</b>.</dd> 
<dt><i>tag</i></dt> 
<dd>Specifies the tag to be used in creating the result. The type of string tag created (charset or locale) depends on the text type and the passed in <i>tag</i> value. If the <i>tag</i> value is NULL and if <i>type</i> indicates that a charset string tag should be created, the string tag has the value that is the result of mapping <b>XmSTRING_DEFAULT_CHARSET</b>. If <i>type</i> indicates a locale string tag, the string tag has the value <b>_MOTIF_DEFAULT_LOCALE</b>.</dd> 
<dt><i>entry</i></dt> 
<dd>Specifies the parse mapping that triggered the call to the parse procedure.</dd> 
<dt><i>pattern_length</i></dt> 
<dd>Specifies the number of bytes in the input text, following <i>text_in_out</i>, that constitute the matched pattern.</dd> 
<dt><i>str_include</i></dt> 
<dd>Specifies a pointer to a compound string. The parse procedure creates a compound string to be included in the compound string being constructed. The parse procedure then returns the compound string in this argument.</dd> 
<dt><i>call_data</i></dt> 
<dd>Specifies data passed by the application to the parsing routine.</dd>
</dl>
<p>The parse procedure returns an <b>XmIncludeStatus</b> indicating how <i>str_include</i> is to be included in the compound string being constructed. Following are the possible values:</p>
<dl> 
<dt><b>XmINSERT</b></dt> 
<dd>Concatenate the result to the compound string being constructed and continue parsing.</dd> 
<dt><b>XmTERMINATE</b></dt> 
<dd>Concatenate the result to the compound string being constructed and terminate parsing.</dd>
</dl> <h3>New Resources</h3>
<p>The following table defines a set of resources used by the programmer to specify data. The codes in the access column indicate if the given resource can be set at creation time (C), set by using <b>XmParseMappingSetValues</b> (S), retrieved by using <b>XmParseMappingGetValues</b> (G), or is not applicable (N/A).</p>

<table style="border-style: solid;"> <tr> <td colspan="5" style="text-align: center;"><b>XmParseMapping Resource Set</b></td> </tr> <tr> <td style="border-right-style: solid;"><b>Name</b></td> <td style="border-right-style: solid;"><b>Class</b></td> <td style="border-right-style: solid;"><b>Type</b></td> <td style="border-right-style: solid;"><b>Default</b></td> <td><b>Access</b></td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNclientData</td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;">XtPointer</td> <td style="border-right-style: solid;">NULL</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNincludeStatus</td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;">XmIncludeStatus</td> <td style="border-right-style: solid;">XmINSERT</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNinvokeParseProc</td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;">XmParseProc</td> <td style="border-right-style: solid;">NULL</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNpattern</td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;">XtPointer</td> <td style="border-right-style: solid;">NULL</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNpatternType</td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;">XmTextType</td> <td style="border-right-style: solid;">XmCHARSET_TEXT</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNsubstitute</td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;">XmString</td> <td style="border-right-style: solid;">NULL</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr>
</table>
<dl> 
<dt><b>XmNclientData</b></dt> 
<dd>Specifies data to be used by the parse procedure.</dd> 
<dt><b>XmNincludeStatus</b></dt> 
<dd>Specifies how the result of the mapping is to be included in the compound string being constructed. Unless the value is <b>XmINVOKE</b>, the result of the mapping is the value of <b>XmNsubstitute</b>. Following are the possible values for <b>XmNincludeStatus</b>:</dd>
</dl> <dl> 
<dt><b>XmINSERT</b></dt> 
<dd>Concatenate the result to the compound string being constructed and continue parsing.</dd> 
<dt><b>XmINVOKE</b></dt> 
<dd>Invoke the <b>XmNinvokeParseProc</b> on the text being parsed and use the returned compound string instead of <b>XmNsubstitute</b> as the result to be inserted into the compound string being constructed. The include status returned by the parse procedure (<b>XmINSERT</b> or <b>XmTERMINATE</b>) determines how the returned compound string is included.</dd> 
<dt><b>XmTERMINATE</b></dt> 
<dd>Concatenate the result to the compound string being constructed and terminate parsing.</dd>
</dl> <dl> 
<dt><b>XmNinvokeParseProc</b></dt> 
<dd>Specifies the parse procedure to be invoked when <b>XmNincludeStatus</b> is <b>XmINVOKE</b>.</dd> 
<dt><b>XmNpattern</b></dt> 
<dd>Specifies a pattern to be matched in the text being parsed. This is a maximum of one character.</dd> 
<dt><b>XmNpatternType</b></dt> 
<dd>Specifies the type of the pattern that is the value of <b>XmNpattern</b>. Following are the possible values:</dd>
</dl> <dl> 
<dt> •</dt> 
<dd><b>XmCHARSET_TEXT</b></dd> 
<dt> •</dt> 
<dd><b>XmMULTIBYTE_TEXT</b></dd> 
<dt> •</dt> 
<dd><b>XmWIDECHAR_TEXT</b></dd>
</dl> <dl> 
<dt><b>XmNsubstitute</b></dt> 
<dd>Specifies the compound string to be included in the compound string being constructed when <b>XmNincludeStatus</b> is <b>XmINSERT</b> or <b>XmTERMINATE</b>.</dd>
</dl> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmparsemappingcreate/">XmParseMappingCreate</a></b>(3), <b><a href="/docs/linux/man/3-xmparsemappingfree/">XmParseMappingFree</a></b>(3), <b><a href="/docs/linux/man/3-xmparsemappinggetvalues/">XmParseMappingGetValues</a></b>(3), <b><a href="/docs/linux/man/3-xmparsemappingsetvalues/">XmParseMappingSetValues</a></b>(3), <b><a href="/docs/linux/man/3-xmparsetable/">XmParseTable</a></b>(3), and <b><a href="/docs/linux/man/3-xmstring/">XmString</a></b>(3).</p>
