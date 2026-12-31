---
title: "xmstring(3)"
name: "xmstring"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmstring/"
description: "XmString – Data type for a compound string \"XmString\" \"data types\" \"XmString\""
---

<p><b>XmString</b> – Data type for a compound string &quot;XmString&quot; &quot;data types&quot; &quot;XmString&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>XmString</b> is the data type for a compound string. Compound strings consist of a sequence of components, including, but not limited to, the following:</p>
<dl> 
<dt> •</dt> 
<dd><b>XmSTRING_COMPONENT_SEPARATOR</b></dd> 
<dt> •</dt> 
<dd><b>XmSTRING_COMPONENT_TAB</b></dd> 
<dt> •</dt> 
<dd><b>XmSTRING_COMPONENT_LAYOUT_POP</b></dd> 
<dt> •</dt> 
<dd><b>XmSTRING_COMPONENT_DIRECTION</b></dd> 
<dt> •</dt> 
<dd><b>XmSTRING_COMPONENT_LAYOUT_PUSH</b></dd> 
<dt> •</dt> 
<dd><b>XmSTRING_COMPONENT_CHARSET</b></dd> 
<dt> •</dt> 
<dd><b>XmSTRING_COMPONENT_FONTLIST_ELEMENT_TAG</b></dd> 
<dt> •</dt> 
<dd><b>XmSTRING_COMPONENT_LOCALE</b></dd> 
<dt> •</dt> 
<dd><b>XmSTRING_COMPONENT_LOCALE_TEXT</b></dd> 
<dt> •</dt> 
<dd><b>XmSTRING_COMPONENT_TAG</b></dd> 
<dt> •</dt> 
<dd><b>XmSTRING_COMPONENT_TEXT</b></dd> 
<dt> •</dt> 
<dd><b>XmSTRING_COMPONENT_END</b></dd> 
<dt> •</dt> 
<dd><b>XmSTRING_COMPONENT_RENDITION_BEGIN</b></dd> 
<dt> •</dt> 
<dd><b>XmSTRING_COMPONENT_RENDITION_END</b></dd> 
<dt> •</dt> 
<dd><b>XmSTRING_COMPONENT_UNKNOWN</b></dd> 
<dt> •</dt> 
<dd><b>XmSTRING_COMPONENT_WIDECHAR_TEXT</b></dd>
</dl>
<p>and also a rendition tags table, text, and text component. When a compound string is displayed, the rendition tags and the direction are used to determine how to display the text.</p>
<p>Calling <b>XtGetValues</b> for a resource whose type is <b>XmString</b> yields a copy of the compound string resource value. The application is responsible for using <b>XmStringFree</b> to free the memory allocated for the copy.</p>
<p>Please see the <b>XmStringComponentType</b> reference page for more detail about compound string components, and for a description of the order in which the components should appear in a compound string. Refer to the <b>XmRenderTable</b> reference page for a description of the algorithm that associates the rendition tags used for displaying a compound string text component with a rendition in a render table.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmparsemapping/">XmParseMapping</a></b>(3), <b><a href="/docs/linux/man/3-xmparsemappingcreate/">XmParseMappingCreate</a></b>(3), <b><a href="/docs/linux/man/3-xmparsemappingfree/">XmParseMappingFree</a></b>(3), <b><a href="/docs/linux/man/3-xmparsemappinggetvalues/">XmParseMappingGetValues</a></b>(3), <b><a href="/docs/linux/man/3-xmparsemappingsetvalues/">XmParseMappingSetValues</a></b>(3), <b><a href="/docs/linux/man/3-xmparsetable/">XmParseTable</a></b>(3), <b><a href="/docs/linux/man/3-xmparsetablefree/">XmParseTableFree</a></b>(3), <b><a href="/docs/linux/man/3-xmstringbaseline/">XmStringBaseline</a></b>(3), <b><a href="/docs/linux/man/3-xmstringbytecompare/">XmStringByteCompare</a></b>(3), <b><a href="/docs/linux/man/3-xmstringbytestreamlength/">XmStringByteStreamLength</a></b>(3), <b><a href="/docs/linux/man/3-xmstringcompare/">XmStringCompare</a></b>(3), <b><a href="/docs/linux/man/3-xmstringcomponentcreate/">XmStringComponentCreate</a></b>(3), <b><a href="/docs/linux/man/3-xmstringcomponenttype/">XmStringComponentType</a></b>(3), <b><a href="/docs/linux/man/3-xmstringconcat/">XmStringConcat</a></b>(3), <b><a href="/docs/linux/man/3-xmstringconcatandfree/">XmStringConcatAndFree</a></b>(3), <b><a href="/docs/linux/man/3-xmstringcopy/">XmStringCopy</a></b>(3), <b><a href="/docs/linux/man/3-xmstringcreate/">XmStringCreate</a></b>(3), <b><a href="/docs/linux/man/3-xmstringcreatelocalized/">XmStringCreateLocalized</a></b>(3), <b><a href="/docs/linux/man/3-xmstringcreateltor/">XmStringCreateLtoR</a></b>(3), <b><a href="/docs/linux/man/3-xmstringcreatesimple/">XmStringCreateSimple</a></b>(3), <b><a href="/docs/linux/man/3-xmstringdirection/">XmStringDirection</a></b>(3), <b><a href="/docs/linux/man/3-xmstringdirectioncreate/">XmStringDirectionCreate</a></b>(3), <b><a href="/docs/linux/man/3-xmstringdirectiontodirection/">XmStringDirectionToDirection</a></b>(3), <b><a href="/docs/linux/man/3-xmstringdraw/">XmStringDraw</a></b>(3), <b><a href="/docs/linux/man/3-xmstringdrawimage/">XmStringDrawImage</a></b>(3), <b><a href="/docs/linux/man/3-xmstringdrawunderline/">XmStringDrawUnderline</a></b>(3), <b><a href="/docs/linux/man/3-xmstringempty/">XmStringEmpty</a></b>(3), <b><a href="/docs/linux/man/3-xmstringextent/">XmStringExtent</a></b>(3), <b><a href="/docs/linux/man/3-xmstringfree/">XmStringFree</a></b>(3), <b><a href="/docs/linux/man/3-xmstringfreecontext/">XmStringFreeContext</a></b>(3), <b><a href="/docs/linux/man/3-xmstringgenerate/">XmStringGenerate</a></b>(3), <b><a href="/docs/linux/man/3-xmstringgetltor/">XmStringGetLtoR</a></b>(3), <b><a href="/docs/linux/man/3-xmstringgetnextcomponent/">XmStringGetNextComponent</a></b>(3), <b><a href="/docs/linux/man/3-xmstringgetnextsegment/">XmStringGetNextSegment</a></b>(3), <b><a href="/docs/linux/man/3-xmstringgetnexttriple/">XmStringGetNextTriple</a></b>(3), <b><a href="/docs/linux/man/3-xmstringhassubstring/">XmStringHasSubstring</a></b>(3), <b><a href="/docs/linux/man/3-xmstringheight/">XmStringHeight</a></b>(3), <b><a href="/docs/linux/man/3-xmstringinitcontext/">XmStringInitContext</a></b>(3), <b><a href="/docs/linux/man/3-xmstringisvoid/">XmStringIsVoid</a></b>(3), <b><a href="/docs/linux/man/3-xmstringlength/">XmStringLength</a></b>(3), <b><a href="/docs/linux/man/3-xmstringlinecount/">XmStringLineCount</a></b>(3), <b><a href="/docs/linux/man/3-xmstringnconcat/">XmStringNConcat</a></b>(3), <b><a href="/docs/linux/man/3-xmstringncopy/">XmStringNCopy</a></b>(3), <b><a href="/docs/linux/man/3-xmstringparsetext/">XmStringParseText</a></b>(3), <b><a href="/docs/linux/man/3-xmstringpeeknextcomponent/">XmStringPeekNextComponent</a></b>(3), <b><a href="/docs/linux/man/3-xmstringpeeknexttriple/">XmStringPeekNextTriple</a></b>(3), <b><a href="/docs/linux/man/3-xmstringputrendition/">XmStringPutRendition</a></b>(3), <b><a href="/docs/linux/man/3-xmstringsegmentcreate/">XmStringSegmentCreate</a></b>(3), <b><a href="/docs/linux/man/3-xmstringseparatorcreate/">XmStringSeparatorCreate</a></b>(3), <b><a href="/docs/linux/man/3-xmstringtable/">XmStringTable</a></b>(3), <b><a href="/docs/linux/man/3-xmstringtableparsestringarray/">XmStringTableParseStringArray</a></b>(3), <b><a href="/docs/linux/man/3-xmstringtableproposetablist/">XmStringTableProposeTablist</a></b>(3), <b><a href="/docs/linux/man/3-xmstringtabletoxmstring/">XmStringTableToXmString</a></b>(3), <b><a href="/docs/linux/man/3-xmstringtableunparse/">XmStringTableUnparse</a></b>(3), <b><a href="/docs/linux/man/3-xmstringtoxmstringtable/">XmStringToXmStringTable</a></b>(3), <b><a href="/docs/linux/man/3-xmstringunparse/">XmStringUnparse</a></b>(3), <b><a href="/docs/linux/man/3-xmstringwidth/">XmStringWidth</a></b>(3), <b><a href="/docs/linux/man/3-xmcvtxmstringtobytestream/">XmCvtXmStringToByteStream</a></b>(3), <b><a href="/docs/linux/man/3-xmcvtxmstringtoct/">XmCvtXmStringToCT</a></b>(3), <b><a href="/docs/linux/man/3-xmcvtcttoxmstring/">XmCvtCTToXmString</a></b>(3), and <b><a href="/docs/linux/man/3-xmcvtbytestreamtoxmstring/">XmCvtByteStreamToXmString</a></b>(3).</p>
