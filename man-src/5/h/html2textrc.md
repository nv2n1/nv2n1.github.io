---
title: "html2textrc(5)"
name: "html2textrc"
section: "5"
letter: "h"
url: "/docs/linux/man/5-html2textrc/"
description: "html2textrc – formatting properties file for html2text(1)"
---

<p>html2textrc – formatting properties file for <a href="/docs/linux/man/1-html2text/">html2text</a>(1)</p> <h2>SYNOPSIS</h2>
<pre><code>Key [ = | : ] Value</code></pre><h2>DESCRIPTION</h2>
<p>The <b><a href="/docs/linux/man/5-html2textrc/">html2textrc</a></b>(5) file defines a set of formatting properties used by the <b><a href="/docs/linux/man/1-html2text/">html2text</a></b>(1) utility, that overrides the program's built-in formatting defaults. Each line of the <b><a href="/docs/linux/man/5-html2textrc/">html2textrc</a></b>(5) file is either a formatting property or a comment.</p>
<p>Lines with a leading &quot;#&quot; or &quot;!&quot; (i.e. the first non-space character is a &quot;#&quot; or a &quot;!&quot;) and blank lines (i.e. a line consisting only of white-space characters), are considered comments and ignored. Everything else is literary interpreted by the parser as a formatting property, where a string-type property value may also be empty (unsets default value). Both, the property key and the property value, may contain C-style escape sequences to mask meta characters.</p>
<p><b>A property definition line consists of:</b></p>
<dl> 
<dt>(1)</dt> 
<dd>Optional leading space,</dd> 
<dt>(2)</dt> 
<dd>the property key (a sequence of non-space characters except &quot;=&quot; and &quot;:&quot;) as described below,</dd> 
<dt>(3)</dt> 
<dd>an optional space,</dd> 
<dt>(4)</dt> 
<dd>an optional &quot;=&quot; or &quot;:&quot;,</dd> 
<dt>(5)</dt> 
<dd>optional space,</dd> 
<dt>(6)</dt> 
<dd>the property value as described below. <br/> Everything up to the next newline is interpreted <i>literary</i> as the value of the specified element. Literary meant leading white-space must be quoted with backslashes (i.e. &quot;\ &quot;). Be aware not to include unwanted trailing white-space characters.</dd>
</dl> <h2>OPTIONS</h2>
<p>The following is the list of valid formatting properties, together with their default values. If the <b>-style</b> command line option of <b><a href="/docs/linux/man/1-html2text/">html2text</a></b>(1) is used, different default values apply.</p>
<p>Curly braces indicate alternatives, e.g. <b>{A B}C</b> stands for <b>AC</b> or <b>BC</b>.</p>
<dl> 
<dt><b>DOCUMENT.{vspace.{before after} indent.{left right}} = 0</b></dt> 
<dd>Specifies how many blank lines are inserted before and after, and how many blank columns are inserted to the left and to the right of the formatted document. (Numeric.)</dd> 
<dt><b>BODY.{vspace.{before after} indent.{left right}} = 0</b></dt> 
<dd>Same for the document body. (Since the document body is currently the only document part that is rendered, it is virtually the same whether you specify <b>DOCUMENT</b> or <b>BODY</b>). (Numeric.)</dd> 
<dt><b>{OL UL DIR MENU DL}.vspace.{before between after} = 0</b></dt> 
<dd>Specifies how many blank lines are inserted before a list, between the individual list items, and after the list. (Numeric.)</dd> 
<dt><b>{OL UL DIR MENU}.indents = 6</b></dt> 
<dd>Specifies by how deep list items are indented. If an item bullet would not fit into the space created by the indentation, then the indentation is automatically increased such that the bullet fits in (relevant for relatively wide bullets, e.g. roman numbers). If <i>N</i> blank-separated integers are specified instead of one, then the first <i>N-1</i> integers specify indentation for the first <i>N-1</i> list nesting levels, while the last integer specifies the indentation for nesting levels <i>N</i> and higher. (Numeric.)</dd> 
<dt><b>{UL DIR}.default_types = DISC CIRCLE SQUARE</b></dt> 
<dd>Specifies the default list type (i.e. the bullet style), if the HTML list tag does not specify an explicit type. Legal values are <b>NO_BULLET</b>, <b>DISC</b>, <b>SQUARE</b>, <b>CIRCLE</b>, <b>CUSTOM1</b>, <b>CUSTOM2</b> and <b>CUSTOM3</b>. If more than one value is specified, then the values apply for the respective list nesting levels (see <b>indents</b>). (Option.)</dd> 
<dt><b>MENU.default_types = NO_BULLET</b></dt> 
<dd>Same for &lt;MENU&gt;, but here the default is <b>NO_BULLET</b>. (Option.)</dd> 
<dt><b>LI.{disc square circle custom1 custom2 custom3}_bullet = {* # o + - ~}</b></dt> 
<dd>Specifies the strings used as list item bullets. (String.)</dd> 
<dt><b>{DT DD}.{vspace.{before after} indent.{left right}} = 0</b></dt> 
<dd>Specifies how many blank lines are inserted before and after, and how many blank columns are inserted to the left and to the right of each &lt;DT&gt; or &lt;DD&gt; element. (Numeric.)</dd> 
<dt><b>HR.marker = =</b></dt> 
<dd>Specifies the character to use for horizontal rules. (String.)</dd> 
<dt><b>HR.{vspace.{before after} indent.{left right}} = 0</b></dt> 
<dd>Specifies how many blank lines are inserted before and after, and how many blank columns are inserted to the left and to the right of the horizontal rule. (Numeric.)</dd> 
<dt><b>{H1 H2 H3 H4 H5 H6}.prefix = {****** ***** **** *** ** *}</b></dt> 
<dd>Specifies how headings are decorated with a prefix. (The default values have a trailing blank, e.g. &quot;****** &quot;.) (String.)</dd> 
<dt><b>{H1 H2 H3 H4 H5 H6}.suffix = {****** ***** **** *** ** *}</b></dt> 
<dd>Specifies how headings are decorated with a suffix. (The default values have a leading blank, e.g. &quot;\ ******&quot;.) (String.)</dd> 
<dt><b>{H1 H2 H3 H4 H5 H6}.vspace.{before after} = 0</b></dt> 
<dd>Specifies how many blank lines are inserted before and after headings. (Numeric.)</dd> 
<dt><b>{PRE P}.{vspace.{before after} indent.{left right}} = 0</b></dt> 
<dd>Specifies how many blank lines are inserted before and after, and how many blank columns are inserted to the left and to the right of these items. (Numeric.)</dd> 
<dt><b>{BLOCKQUOTE ADDRESS}.{vspace.{before after} indent.{left right}} = {0 0 5 5}</b></dt> 
<dd>Specifies how many blank lines are inserted before and after, and how many blank columns are inserted to the left and to the right of these items. (Numeric.)</dd> 
<dt><b>BLOCKQUOTE.prefix = </b></dt> 
<dd>Specifies a prefix to use for each nested level of BLOCKQUOTEs. This can be used as e.g. &quot;&gt; &quot; to emulate email replies. Works best with indent.left set to 0.</dd> 
<dt><b>TABLE.vspace.{before after} = 0</b></dt> 
<dd>Specifies how many blank lines are inserted before and after tables. (Numeric.)</dd> 
<dt><b>{H1 H2 H3 H4 H5 H6}.attributes = BOLD</b></dt> 
<dd>Specifies the cell attributes for headings. The value is a sequence of <b>NONE</b>, <b>BOLD</b>, <b>UNDERLINE</b> and <b>STRIKETHROUGH</b>. (Option.)</dd> 
<dt><b>{TT I BIG SMALL SUB SUP DFN CODE SAMP KBD CITE}.attributes = NONE</b></dt> 
<dd>Specifies the cell attributes for these text items. Legal values are: <b>NONE</b>, <b>BOLD</b>, <b>UNDERLINE</b> or <b>STRIKETHROUGH</b>. (Option.)</dd> 
<dt><b>U.attributes = UNDERLINE</b></dt> 
<dd>Same for &lt;U&gt; elements, but with a different default value. (Option.)</dd> 
<dt><b>{B EM STRONG}.attributes = BOLD</b></dt> 
<dd>Same for these elements, but with a different default value. (Option.)</dd> 
<dt><b>STRIKE.attributes = STRIKETHROUGH</b></dt> 
<dd>Same for &lt;STRIKE&gt; elements, but with a different default value. (Option.)</dd> 
<dt><b>A.attributes.{internal_link external_link} = UNDERLINE</b></dt> 
<dd>Specifies the cell attributes for links. A link is an &lt;A&gt; element that has an &quot;HREF&quot; attribute. An internal link is a link whose &quot;HREF&quot; attribute starts with a hash character (e.g. &quot;&lt;A href=&quot;#42&quot;&gt;&quot;). Legal values are again <b>NONE</b>, <b>BOLD</b>, <b>UNDERLINE</b> and <b>STRIKETHROUGH</b>. (Option.)</dd> 
<dt><b>IMG.replace.{all noalt} = </b><i>unset</i></dt> 
<dd>Specifies the string used to replace all &lt;IMG&gt; elements, or those without an &quot;ALT&quot; attribute set. (String.)</dd> 
<dt><b>IMG.alt.{prefix suffix} = {[ ]}</b></dt> 
<dd>Specifies how the values (if any) of IMG elements' &quot;ALT&quot; attributes are marked. (String.)</dd>
</dl> <h2>AUTHOR</h2>
<p>Current primary download location for <b>html2text</b> is: <br/> https://gitlab.com/grobian/html2text.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-html2text/">html2text</a></b>(1)</p>
