---
title: "xmstringcomponenttype(3)"
name: "xmstringcomponenttype"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmstringcomponenttype/"
description: "XmStringComponentType – Data type for compound string components \"XmStringComponentType\" \"data types\" \"XmStringComponentType\""
---

<p><b>XmStringComponentType</b> – Data type for compound string components &quot;XmStringComponentType&quot; &quot;data types&quot; &quot;XmStringComponentType&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>XmStringComponentType</b> is the data type specifying compound string component types. A compound string component identifies some part of a compound string, and can have a value and length. A compound string component can be one of the following types. These component types are grouped according to their length and value types.</p>
<p>The following components have values of NULL and lengths of 0 (zero).</p>
<dl> 
<dt><b>XmSTRING_COMPONENT_SEPARATOR</b></dt> 
<dd>This component usually maps to a newline or carriage return in displayed text.</dd> 
<dt><b>XmSTRING_COMPONENT_TAB</b></dt> 
<dd>This component may be thought of as a text component containing only a single tab.</dd> 
<dt><b>XmSTRING_COMPONENT_LAYOUT_POP</b></dt> 
<dd>The layout direction is kept on a stack, with the current direction kept on top of the stack. When this component is read, the most recently read layout direction is popped off the stack and replaced by the direction immediately before it.</dd> 
<dt><b>XmSTRING_COMPONENT_END</b></dt> 
<dd>This component marks the end of a compound string. No other components should follow. If an application does not place an <b>XmSTRING_COMPONENT_END</b> component at the end of an <b>XmString</b>, Motif automatically does it for the application.</dd>
</dl>
<p>The following component has a value of <b>XmDirection</b> and the length of that direction.</p>
<dl> 
<dt><b>XmSTRING_COMPONENT_LAYOUT_PUSH</b></dt> 
<dd>The layout direction is kept on a stack, with the current direction kept on top of the stack. This component replaces the current layout direction, and causes another to be pushed onto the top of this stack.</dd>
</dl>
<p>The following component has a value of <b>XmStringDirection</b> and the length of that direction.</p>
<dl> 
<dt><b>XmSTRING_COMPONENT_DIRECTION</b></dt> 
<dd>This component sets the string direction by overriding the previous string direction.</dd>
</dl>
<p>The following components have values of type <b>char *</b> or some equivalent type, and the lengths of these types.</p>
<dl> 
<dt><b>XmSTRING_COMPONENT_LOCALE_TEXT</b></dt> 
<dd>This component contains the multibyte text of a compound string.</dd> 
<dt><b>XmSTRING_COMPONENT_WIDECHAR_TEXT</b></dt> 
<dd>This component contains the widechar text of a compound string.</dd> 
<dt><b>XmSTRING_COMPONENT_TEXT</b></dt> 
<dd>This component contains the charset text of a compound string. Note that a compound string cannot contain both charset and locale (multibyte or widechar) text.</dd> 
<dt><b>XmSTRING_COMPONENT_RENDITION_BEGIN</b></dt> 
<dd>This component marks the beginning of a new rendition. All text following this component will be rendered using this rendition as the primary one. If there is already a rendition in effect, it is kept in memory and used to fill in any unspecified values in the primary rendition. Renditions are kept until a corresponding <b>XmSTRING_COMPONENT_RENDITION_END</b> component is encountered.</dd> 
<dt><b>XmSTRING_COMPONENT_RENDITION_END</b></dt> 
<dd>This component signifies that the specified rendition will no longer be used to render text, and will not be available to fill in unspecified values of newer renditions.</dd> 
<dt><b>XmSTRING_COMPONENT_UNKNOWN</b></dt> 
<dd>This component type signifies that the component contents belong to an unknown component type.</dd> 
<dt><b>XmSTRING_COMPONENT_LOCALE</b></dt> 
<dd>Use this component to specify the locale in which an internationalized application is to execute. The only valid character string for this component is <b>_MOTIF_DEFAULT_LOCALE</b>.</dd> 
<dt><b>XmSTRING_COMPONENT_TAG</b></dt> 
<dd>For charset text, this is the tag of the font to be used to display the text. This tag is sometimes referred to as the charset tag or the fontlist tag.</dd> 
<dt><b>XmSTRING_COMPONENT_CHARSET</b></dt> 
<dd>This component is obsolete and remains for compatibility with previous releases. It has been replaced by <b>XmSTRING_COMPONENT_TAG</b>.</dd> 
<dt><b>XmSTRING_COMPONENT_FONTLIST_ELEMENT_TAG</b></dt> 
<dd>This component is obsolete and remains for compatibility with previous releases. It has been replaced by <b>XmSTRING_COMPONENT_TAG</b>.</dd>
</dl>
<p>Some compound string components depend on values defined in other components. The <b>XmSTRING_COMPONENT_TAB</b> component definition, for example, depends on information in the <b>XmSTRING_COMPONENT_RENDITION_BEGIN</b>. To account for these dependencies, a typical compound string will have its member components in the following order:</p>

<pre>[
  [ <b>XmSTRING_COMPONENT_LAYOUT_PUSH</b> ]
  [ <b>XmSTRING_COMPONENT_RENDITION_BEGIN</b> ]*
  [ <b>XmSTRING_COMPONENT_TAG</b> | <b>XmSTRING_COMPONENT_LOCALE</b> ]
  [ <b>XmSTRING_COMPONENT_TAB</b> ]*
  [ <b>XmSTRING_COMPONENT_DIRECTION</b> ]
  [ <b>XmSTRING_COMPONENT_TEXT</b> |
    <b>XmSTRING_COMPONENT_LOCALE_TEXT</b> |
    <b>XmSTRING_COMPONENT_WIDECHAR_TEXT</b> ]
  [ <b>XmSTRING_COMPONENT_RENDITION_END</b> ]*
  [ <b>XmSTRING_COMPONENT_LAYOUT_POP</b> ]
  [ <b>XmSTRING_COMPONENT_SEPARATOR</b> ]
]*
<b>XmSTRING_COMPONENT_END</b></pre>
