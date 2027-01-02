---
title: "lowdown(5)"
name: "lowdown"
section: "5"
letter: "l"
url: "/docs/linux/man/5-lowdown/"
description: "lowdown – Markdown reference for lowdown"
---

<p><code>lowdown</code> – Markdown reference for lowdown</p> <h2>DESCRIPTION</h2>
<p>Markdown is a simple, plain-text formatting language. “Plain-text” in this case means the document input looks similar to the output, less the formatting niceties (boxed tables, italics, clickable links, etc.) provided by the output medium. For example:</p> <pre># How to be a Picard fan

## Introduction

In order to develop fandom skills one must first and foremost
know *whom* one idolises. Therefore: **who is Captain Picard**?

1. Picard was named the \*Best Star Trek Captain\*, according
to a [5-week poll](poll.html).

    &gt; Picard continued his winning ways in the final week,
    &gt; with fans naming him the most inspiring captain.

2. Picard is handsome. ![Picard](image.jpg)
3. Picard knows how to code: `make engage`

---------------------------------

## Picard Fandom

Here's why everyone wants to be a fan...</pre> <p>This example consists of a series of block elements: section header, sub-section header, paragraph, set of list elements, horizontal rule, then another sub-section header. Each block element contains inline elements: normal text, emphasised text (bold and italised), an image, a link, and a span of code.</p>
<p>This document describes the Markdown syntax accepted by lowdown(1).</p> <h2>TEXT</h2>
<p>Text within Markdown documents must be UTF-8. The document may have the byte-order mark (BOM), although this practice is discouraged by the Unicode standard. Lines of text may be UNIX terminated (‘\n’) or DOS (‘\r\n’). In the latter case, carriage returns are stripped from input if detected at the first line.</p> <h2>BLOCK ELEMENTS</h2>
<p>A block element starts on a new line and extends to the next blank line or block element. A block element contains inline elements.</p> <h3>Paragraphs and Line Breaks</h3>
<p>A paragraph is made up of one or more lines of text possibly containing inline elements. Paragraphs are separated by blank lines.</p>
<p>To insert a hard line break (i.e., a line-break in the input that is reproduced in the output), insert two spaces at the end of the line. If commonmark input parsing is enabled, this may also be effected by escaping the newline:</p> <pre>Darmok and Jalad...\
at Tanagra.</pre> <h3>Headers</h3>
<p>There are two styles of headers: underlined (“setext”) and hash-marked (“atx”). For underlined headers, underline the given word using equal signs (“=”) for first-level headers and dashes (“-”) for second-level headers.</p> <pre>This is an underlined header 1
==============================</pre> <p>For hash-marked headers, use the corresponding number of hash characters to the corresponding level of header, up to 6 levels, at the start of the line separated by one space followed by the header.</p> <pre>## This is a hash-marked header 2</pre> <p>If commonmark input parsing is enabled, the space is required after the hash-marks in any hash-marked header.</p>
<p>Both types support PHP Extra attributes enclosed in curly braces. These may begin at any point and must end at the end of the line.</p> <pre>## Star Trek: Enterprise { #stent }

Star Trek: Enterprise { .reboots }
---------------------</pre> <p>Non-empty values with a leading period are interpreted as HTML (CSS) or OpenDocument classes, and values with a leading pound symbol are interpreted as in-document link identifiers.</p>
<p>Extra attribute identifiers override the default mechanism for creating header identifiers. They should contain only ASCII alphanumeric characters.</p> <h3>Block Quotes</h3>
<p>Block quoted sections are invoked with a single right-angle bracket (“&gt;”) followed by a space at the start of each line and between paragraphs.</p> <pre>&gt; The Prime Directive is not just a set of rules;
&gt; it is a philosophy... and a very correct one.
&gt;
&gt; (It goes on for a few paragraphs).</pre> <p>Block quotes may also have a non-multiline invocation: you need only invoke the right-angle bracket at the start of a paragraph and omit it entirely between paragraphs.</p> <pre>&gt; You cannot explain away a wantonly immoral act because
you think it is connected to some higher purpose.

&gt; Here is another paragraph about Picard wisdom.</pre> <p>Consecutive blockquotes as above will be merged as paragraphs within a single block quote on output, even if styles (non-multiline and otherwise) are mixed.</p>
<p>Block quotes may be nested within other block quotes, as may any other block elements such as headers, ordered/unordered lists, and code blocks.</p> <pre>&gt; ### hash-marked header 3
&gt;
&gt; &gt; I'd be delighted to offer any advice
&gt; &gt; I have on understanding women.
&gt; &gt; When I have some, I'll let you know.
&gt;
&gt; 1.  advice list item 1
&gt; 2.  advice list item 2
&gt;
&gt; Here's the code to implement JLP's advice:

&gt;     yes | read engage</pre> <h3>Admonitions</h3>
<p>Also called &quot;callouts&quot;, these special block quotes call attention to contents. These are generally rendered as-is, but some output modes will specially render admonitions to highlight the content.</p> <pre>&gt; **Note**
&gt;
&gt; The computer is voiced by Majel Barrett.</pre> <p>Callouts begin with a double-emphasis &quot;Note&quot; or &quot;Warning&quot;, and omitting the initial newline suppresses white-space after the callout type. This is GFM syntax. The MDN syntax includes an initial phrase following the callout type and colon, and also supports the &quot;Callout&quot; type:</p> <pre>&gt; **Warning:** red alert.
&gt;
&gt; Romulan warbird decloaking!</pre> <h3>Lists</h3>
<p>Lists may be specified as ordered (numbered) or unordered. Ordered lists are invoked as numbers followed by periods (e.g., “1.”) and rendered in a similar format. <i>Note</i>: it does not matter which order or which numbers you use in your ordered lists, as all ordered lists start at one.</p> <pre>1. Make.
2. It.
1. So. (Not 1. again!)</pre> <p>If commonmark input parsing is enabled, list items may alternatively terminate with the right parenthesis:</p> <pre>1) Live long
2) Prosper</pre> <p>To prevent lists erroneously started by a paragraph beginning with a number and period, use a backslash before the period.</p> <pre>1987. The year TNG premiered.

1987\. The year TNG premiered.</pre> <p>Unordered lists, on the other hand, can be invoked using either asterisk (“*”), pluses (“+”), or hyphens (“-”), and can be a mix of all three styles. Regardless the style, list items are rendered the same way.</p> <pre>- Earl Grey tea.
* Shakespeare.
+ Exotic fish.</pre> <p>All nested block elements need a new line break, otherwise they will be rendered on the same line as the list item on output. To insert paragraphs into a list item, indent each paragraph with either four spaces or one tab.</p> <pre>- First list item

    Courage can be an emotion too.

    Things are only impossible until they're not.
+ Second list item
+ Third list item</pre> <p>To insert block quotes into a list item, indent the block quote with four spaces or one tab prior to the right-angle bracket (“&gt;”).</p> <pre>* List item 1
* List item 2

     &gt; I am Locutus of Borg.

     &gt; That is the cutest of Borg.</pre> <p>Code blocks need to be indented twice (two tabs or eight leading spaces): once for being recognised within the list item, another for the code block itself.</p> <pre>* Here is a list item for an indented code block:

        alias path='echo -e ${PATH//:/\n}'</pre> <p>To make list elements occur in tight sequence — like a grocery list — don't have an empty line between the items.</p> <pre>- Phaser
- Communicator</pre> <p>On the other hand, if you want to render lists separated by white-space, use the following syntax:</p> <pre>- A phaser is a type of weapon.

- A communicator keeps Riker in contact with Troi.</pre> <p>This applies to ordered and unordered list types.</p> <h3>Task lists</h3>
<p>One form of an unordered list is task lists, a GFM extension. These begin with checkboxes (checked or not), rendered similarly in the output.</p> <pre>Star Trek series with episodes in the Delta quadrant:

- [ ] Original series
- [x] TNG
- [ ] DS9
- [x] Voyager
- [ ] Enterprise
- [ ] Discovery</pre> <p>The check may be upper or lower case. A space must follow the right square bracket.</p> <h3>Definition Lists</h3>
<p>Definition lists are a PHP Extra extension. They're similar to lists except in having key and value pairs, with keys being preceded by a blank line:</p> <pre>Best understated characters:

*Quark*
: Armin Shimerman

*Weyoun*
: Jeffrey Combs</pre> <p>Keys consist of a single line and may contain inline elements. Like other lists, values may consist of arbitrary nested blocks. There may be multiple consecutive values per key. If the key and value are separated by a blank line, the list is emitted as if it contained block elements (usually output as spacing between key-value pairs).</p> <h3>Code Blocks</h3>
<p>Code blocks consist of pre-formatted text, such as source code. Each code block contains opaque/literal text. This means that new lines and white spaces are retained — they're not formatted in any way, and any text inside the code block is not interpreted. To invoke a code block, create a line break then indent each line with four spaces or one tab.</p> <pre>Here is a paragraph about Bridge protocol

    Here is a code block for the command &quot;Engage&quot;</pre> <p>Within a code block, text is escaped given the output format. Therefore, characters that would normally need to be escaped in other text processing languages such as ampersands (“&amp;”) do not need to be escaped.</p> <pre>Here is how you start the program xterm:

    xterm &amp;</pre> <p>Alternatively, code blocks are called “fenced” if they're surrounded in three or more matching backticks or tildes. Code fences may optionally include the language used in the code fence following the header, such as in the following.</p> <pre>```c
int main(void) {
  puts(&quot;Engage!&quot;);
  return 0;
}
```</pre> <p>The language, if provided, is usually passed into the output is auxiliary information such as an HTML class.</p> <h3>Horizontal Rules</h3>
<p>A horizontal rule is a line that goes across an output page. These are invoked with three or more asterisks (“*”), hyphens (“-”), or underscores (“_”) on their own line. Spaces between these characters are disregarded.</p> <pre>***
* * *
---
- - -
___
_ _ _
___________________________</pre> <h3>Metadata</h3>
<p>Documents can include metadata that is not part of the main text. The syntax follows the MMD and Pandoc specifications.</p>
<p>In the MMD syntax, the block begins on the document's first line and continues until the first blank line. Keys and values are separated by a colon, and pairs separated by a newline. A key (and following value) must exist on the line beginning the metadata pair, but the value may span multiple lines.</p> <pre>Title: Captain's log
Author: Captain J-L Picard
Summary: As part of an exchange program, we're taking
 aboard a Klingon officer to return the recent visit
 of Commander Riker to the cruiser Pagh.
Stardate: 43917.4</pre> <p>Alternatively, a block of MMD metadata may begin with a line of &quot;---&quot; and end with &quot;---&quot; or &quot;...&quot;.</p>
<p>If there are multiple lines of text in a metadata value, subsequent lines should (but need not) be offset with whitespace. Otherwise, they must not have a colon in the value, else they will be construed as a subsequent pair's key.</p>
<p>End each line with two spaces to ensure linebreaks are rendered on output for non-conforming Markdown renderers. Moreover, beginning a document with a regular sentence containing a colon might invoke metadata. To escape this, add one blank line to the beginning of the document.</p>
<p>Metadata keys must consist of alphanumeric ASCII characters, the hyphen (&quot;-&quot;), or the underscore (&quot;_&quot;). They must have at least one character and are stripped of white-space, have non-conforming characters replaced with underscores, and converted to lower case.</p>
<p>Metadata values are opaque text: Markdown statements (e.g., italics, entities, etc.) are copied as-is. The values will have leading white-space stripped, i.e., space following the colon.</p>
<p>If multiple metadata keys resolve to the same name, the last invocation is retained. This check happens after canonicalising the name by stripping spaces, converting to lower-case, and substituting unknown characters.</p>
<p>In the Pandoc syntax, the block stops at the first line not starting with a percent sign or space. Metadata is limited to at most three keys: title, author(s), and date. The first line is for title, the second (if provided) for author(s), and the third (also if provided) for date. Lines may continue by having a subsequent line begin with a space. If only one leading-percent line is included, the metadata is only for the title; if two, for a title and author(s); and so on. If a leading-percent line is blank, the corresponding metadata is left empty (unspecified).</p> <pre>% A Skin of Evil
% Tasha Yar
  Armus
% 1988-04-2525

Wow what a day...</pre> <p>Multiple authors may be separated by multiple white-space (including newlines), a semicolon, or both.</p>
<p>The Pandoc title line is automatically scanned for whether it's a manpage-style title:</p> <pre>% TREK(6)</pre> <p><code>lowdown</code> recognises a manpage title from the open parenthesis followed by a number (or &quot;n&quot;), optional following characters, then a closing parenthesis. If found, the title is broken down into title and section. Any text following the title is further recognised as the source and, if a vertical bar is detected, what comes after as the volume.</p> <pre>% TREK(6) OpenBSD | Games Manual</pre> <p>These may be accessed with the <code>title</code> and <code>section</code> metadata keys, and optionally <code>volume</code> and <code>source</code>.</p>
<p>Using either syntax, dates should be in the YYYY-MM-DD format, but can be in any format. Metadata values may be pasted into a document by referencing the <code>[%key]</code>, such as using the above example, again with the caveat that Markdown annotations (italics, etc.) are copied verbatim:</p> <pre>date: 43917.4

It's currently stardate [%date].</pre> <p>Or using Pandoc:</p> <pre>%
%
% 43917.4
It's currently stardate [%date].</pre> <h3>Mathematics</h3>
<p>Mathematics support is an extension of Markdown. The extension only describes how the math blocks begin and end: the contained equations are usually in LaTeX and implemented in the front-end (e.g., HTML). There are two types: inline and block. Both may occur anywhere in a text stream. Inline equations are rendered as part of the text; block equations are rendered on their own.</p> <pre>This is an inline $f(x)$ function.
This is a block $$f(x)$$ function.
This is also an inline \\(f(x)\\) function.
This is also a block \\[f(x)\\] function.</pre> <h3>Tables</h3>
<p>Tables are a GFM (GitHub-flavoured Markdown) extension of the basic syntax. They consist of a table header and body, and columns may be left, right, or centre justified.</p> <pre>| Officer         | Rank                 |
| --------------: | -------------------- |
| Jean-Luc Picard | Captain              |
| Worf            | Lieutenant Commander |
| Data            | Lieutenant Commander |
| William Riker   | Commander            |</pre> <p>The table header must be followed by a line of hyphens with at least three hyphen/colons per column. Columns are separated by vertical bars. The colon indicates alignment: a colon at the beginning means left justified; at the right for right justified, and both for centred.</p>
<p>The leading and trailing column separator is superfluous. Table data is not necessary, but the table header is. The minimum table structure for the above is:</p> <pre>Officer | Rank
--:|---
Jean-Luc Picard | Captain</pre> <p>Table columns may contain arbitrary inline elements.</p> <h3>Footnote Definition</h3>
<p>Footnotes are a MMD extension of the basic syntax. Footnote definitions may occur anywhere in the text (except within blocks) and are “pointed to” by a Footnote Reference. They consist of the footnote name (in square brackets, preceded by the caret), a colon, then everything remaining in the block is the footnote content.</p> <pre>[^pt]:
    Klingon insult, meaning something like &quot;weirdo,&quot; deriving from
    the verb &quot;to be weird&quot; (**taQ**), with and [sic] you (plural)
    imperative prefix (**pe-**).</pre> <p>Footnote contents may be on the same line as the colon. The footnote name is rendered as a number. If a footnote definition is not referred to, it is not printed.</p> <h3>HTML Blocks</h3>
<p>Embedded HTML is discouraged, as it inhibits formatting into non-HTML output, but is still accepted. Blocks of HTML must begin with a recognised HTML block-level element.</p>
<p>In the original Markdown, block-level elements were well-defined by HTML4. HTML5 elements are also accepted, but as there is no concept of block-level in HTML5, these are non-canonical. Accepted elements are <code>&lt;address&gt;</code>, <code>&lt;article&gt;</code>, <code>&lt;aside&gt;</code>, <code>&lt;blockquote&gt;</code>, <code>&lt;del&gt;</code>, <code>&lt;details&gt;</code>, <code>&lt;dialog&gt;</code>, <code>&lt;dd&gt;</code>, <code>&lt;div&gt;</code>, <code>&lt;dl&gt;</code>, <code>&lt;dt&gt;</code>, <code>&lt;fieldset&gt;</code>, <code>&lt;figcaption&gt;</code>, <code>&lt;figure&gt;</code>, <code>&lt;footer&gt;</code>, <code>&lt;form&gt;</code>, <code>&lt;h1&gt;</code>, <code>&lt;h2&gt;</code>, <code>&lt;h3&gt;</code>, <code>&lt;h4&gt;</code>, <code>&lt;h5&gt;</code>, <code>&lt;h6&gt;</code>, <code>&lt;header&gt;</code>, <code>&lt;hgroup&gt;</code>, <code>&lt;iframe&gt;</code>, <code>&lt;ins&gt;</code>, <code>&lt;li&gt;</code>, <code>&lt;main&gt;</code>, <code>&lt;math&gt;</code>, <code>&lt;nav&gt;</code>, <code>&lt;noscript&gt;</code>, <code>&lt;ol&gt;</code>, <code>&lt;p&gt;</code>, <code>&lt;pre&gt;</code>, <code>&lt;section&gt;</code>, <code>&lt;script&gt;</code>, <code>&lt;style&gt;</code>, <code>&lt;table&gt;</code>, <code>&lt;ul&gt;</code>. The void elements <code>&lt;br /&gt;</code>, <code>&lt;hr /&gt;</code>, <code>&lt;link /&gt;</code>, and <code>&lt;meta /&gt;</code> are also recognised, and need not be self-closed.</p> <h2>INLINE ELEMENTS</h2>
<p>Elements within a block element. Sometimes called (inline) elements. For example, normal text, a span of emphasised text, or a hyperlink. An inline element cannot contain a block element, but can contain other inline elements.</p> <h3>Emphasis</h3>
<p>There are two different styles of emphasis: strong, usually rendered as bold; and emphasis, usually rendered as italics. This is confusing, so sometimes the former is referred to as a “double-emphasis” while the latter is a “single-emphasis”.</p>
<p>Text surrounded by a single asterisk (“*”) or underscore (“_”), the single-emphasis variant, is traditionally rendered with italics.</p> <pre>*Captain Picard*
_Captain Picard_</pre> <p>Text surrounded by a double asterisk (“**”) or underscore (“__”), the double-emphasis variant, is traditionally rendered as bold.</p> <pre>**Jean-Luc Picard**
__Jean-Luc Picard__</pre> <p>Emphasis may occur within the middle of a word:</p> <pre>En*ter*prise</pre> <p>In order to produce a literal asterisk (“*”) or underscore (“_”) simply surround the character by white space.</p> <pre>The ship * USS Enterprise * will not be emphasized</pre> <p>Two additional types of double-emphasis are the strike-through and highlight. These are produced by pairs of tilde and equal characters, respectively:</p> <pre>~~Kirk~~Picard is the best ==captain==.</pre> <p>The highlight variant may be enabled in lowdown(1) with highlight parsing enabled. It's disabled by default because if used at the beginning of a line it may be erroneously interpreted as a section.</p> <h3>Links</h3>
<p>There are two types of links: inline and reference. In both cases, the linked text is denoted by square brackets (“[]”). An inline link uses parentheses (“()”) containing the URL immediately following the linked text in square brackets to invoke the link.</p> <pre>[text to link](https://bsd.lv)</pre> <p>Local references may be absolute or relative paths:</p> <pre>[Picard](/Picard)</pre> <p>A reference link, on the other hand, keeps the URL outside of the text — usually in the footnotes. Define a reference link anywhere in a document by a title in square brackets (“[]”) followed a colon (“:”) followed by the corresponding URL or path, then an optional title.</p> <pre>[link1]: https://www.bsd.lv/picard.jpg &quot;Optional Title&quot;</pre> <p>The title may be delimited with single quotes, double quotes, or parenthesis. It is only rendered in HTML output. It encompasses all text until the last delimiter before the end of line, so it may contain delimiters. The title may be on its own line.</p>
<p>Reference the link anywhere in your text using [text to the link] and the same [link title], both in square brackets (“[]”) next to each other:</p> <pre>Text about [Captain Picard][link1].</pre> <p>References need not follow the definition: both may appear anywhere in relation to the other.</p>
<p>Reference and inline links may be followed by PHP Extra attributes.</p> <pre>Lowdown [homepage][home] or
[github](https://github.com/kristapsdz/lowdown){ .gh #link1 }.

[home]: https://kristaps.bsd.lv/lowdown { .home #link2 }</pre> <p>For inline links, the open brace must immediately follow the closing parenthesis. Attributes are separated by spaces.</p>
<p>Values with a leading period (&quot;.class&quot;) are interpreted as HTML (CSS) or OpenDocument classes, and values with a leading pound symbol (&quot;#id&quot;) are interpreted as in-document link identifiers.</p>
<p>Nested links are disallowed by CommonMark and will result in unportable behaviour if used.</p> <h3>Automatic Links</h3>
<p>Automatic links are links to URLs or emails addresses that do not require text to links; rather, the full link or email address is inferred from the text. To invoke an automatic link, surround the link or email address with angle brackets (“&lt;&gt;”), for example:</p> <pre>&lt;https://bsd.lv/&gt;
&lt;kristaps@localhost&gt;</pre> <h3>Images</h3>
<p>The image syntax resembles the links syntax. The key difference is that images require an exclamation mark (“!”) before the text to link surrounded by square brackets (“[]”).</p> <pre>![Image text](imageurl.jpg)</pre> <p>Just like with links, there are both inline and reference image links.</p>
<p>The inline style consists of an exclamation mark (“!”) followed by the alternate text (which may be empty) surrounded by square brackets “([])” followed by the URL or the path in parentheses “(())”.</p>
<p>Unlike link text within square brackets, the alternate text is interpreted as-is. Thus, passing Markdown or HTML entities will be passed directly to output (escaped according to output medium). Alternate text <i>may not</i> begin with the caret (“^”) or percent (“%”), else they will be interpreted as footnote or metadata references, respectively.</p>
<p>The parentheses may contain optional dimensions (<var>width</var>x[<var>height</var>]) starting with an equal sign or a quoted (single or double quotes) title in any order after the URL or path. These dimensions are pixel sizes.</p> <pre>![Picard](https://bsd.lv/picard.jpg =250x250 'Engage!')</pre> <p>The reference style definition consists of an image identifier surrounded by square brackets “([])” followed by a colon “(:)” followed by an image URL or path to image and optional title attribute in double quotation marks.</p> <pre>[image1]: https://bsd.lv/picard.jpg &quot;Picture of Picard&quot;</pre> <p>Invoking the image reference is as follows:</p> <pre>A picture of the captain: ![Captain Picard][image1]</pre> <p>As with regular reference links, the definition and references may occur anywhere in relation to each other.</p>
<p>Images may also be followed by PHP Extra attributes for classes, identifiers, and width and height. Implementation of these depends on the output medium.</p> <pre>![Picard](https://bsd.lv/picard.jpg){width=20% .class}</pre> <p>The open brace must immediately follow the closing parenthesis. Attributes are separated by spaces.</p>
<p>Value pairs &quot;width=xx&quot; and &quot;height=xx&quot; are interpreted as HTML (CSS), OpenOffice, or LaTeX dimensions. These override set pixel dimensions. Percentages are understood by all three media; otherwise, dimension units are interpreted according to the medium.</p>
<p>Values with a leading period (&quot;.class&quot;) are interpreted as HTML (CSS) or OpenDocument classes, and values with a leading pound symbol (&quot;#id&quot;) are interpreted as in-document link identifiers.</p> <h3>Code</h3>
<p>In addition to code blocks, inline code spans may be specified within paragraphs or other block or inline elements. To invoke a span of code, surround the code using backtick quotes (“`”).</p> <pre>I need your IP address to scp you Picard pics.
Use the `ifconfig iwm0` command.</pre> <p>To include literal backticks (“`”) within a code span, surround the code using multiple backticks (“(``”).</p> <pre>``Here is a span of code with `backticks` inside it.``</pre> <p>If you have a literal backtick at the start or end of the span of code, leave a space between the literal backtick and the delimiting backticks.</p> <pre>`` `So many backticks.` ``</pre> <h3>Footnote Reference</h3>
<p>Footnotes are a MMD extension of the basic syntax. Footnote references point into a block-level Footnote Definition. They consist of the footnote name in square brackets, preceded by the caret.</p> <pre>P'tahk[^pt], tell me who you are, or I will kill you right here!</pre> <p>The footnote name is rendered as a number. There may only be one footnote reference per definition. If a footnote reference refers to an unknown definition, or if it has already been used in referring to a definition, it is printed as-is. Footnote definitions without references are not printed. Nested footnotes are not allowed.</p> <h3>Superscripts</h3>
<p>Uses the caret (“^”) to start a superscript, then another to end it. Between these, white-space is not allowed. This is the GFM style.</p> <pre>Though a great book, Q^2^ isn't Star Trek canon.</pre> <p>If &quot;short&quot; (traditional) style super-scripts are enabled, start with a caret, continuing to white-space; or, if starting with an open parenthesis, continuing to the close parenthesis with possible white-space.</p> <pre>Though a great book, Q^2 isn't Star Trek canon.</pre> <h3>HTML Content</h3>
<p>While block-level HTML must begin with a recognised block-level HTML element, span-level HTML need only begin and end with angle brackets, and not contain a hyperlink.</p>
<p>Thus, <code>&lt;p&gt;</code>, <code>&lt;Leonard Nimoy&gt;</code>, and <code>&lt;span class=&quot;foo&quot;&gt;</code> are all accepted. Even malformed content, such as <code>&lt;span class=&quot;foo&gt;</code> is accepted, so long as it begins and ends with angle brackets.</p> <h2>ESCAPES</h2> <h3>Automatic Escapes</h3>
<p>Output is automatically escaped depending upon the medium. For example, HTML output will properly escape angle brackets “(&lt;)” and ampersands “(&amp;)” to produce conformant HTML. The same goes with <a href="/docs/linux/man/7-man/">man</a>(7) output in escaping leading periods and so forth.</p> <h3>Backslash Escapes</h3>
<p>Backslash escapes render literal characters that would otherwise invoke a particular block or inline element. For example, surrounding a phrase with single asterisks renders it as an emphasis:</p> <pre>*Captain Picard*</pre> <p>However, if you want to invoke those italics as literal characters, escape those asterisks using backslashes (“\”).</p> <pre>\*Captain Picard\*</pre> <p>The following characters may be escaped to produce literal text:</p>
 <dl> 
<dt><code>*</code></dt> 
<dd>asterisk</dd> 
<dt><code>\</code></dt> 
<dd>backslash</dd> 
<dt><code>`</code></dt> 
<dd>backtick</dd> 
<dt><code>{</code></dt> 
<dd>curly brace</dd> 
<dt><code>!</code></dt> 
<dd>exclamation mark</dd> 
<dt><code>#</code></dt> 
<dd>hash mark</dd> 
<dt><code>-</code></dt> 
<dd>minus sign</dd> 
<dt><code>(</code></dt> 
<dd>parentheses</dd> 
<dt><code>.</code></dt> 
<dd>period</dd> 
<dt><code>+</code></dt> 
<dd>plus sign</dd> 
<dt><code>[</code></dt> 
<dd>square bracket</dd> 
<dt><code>_</code></dt> 
<dd>underscore</dd>
</dl> <h2>TYPOGRAPHY</h2>
<p>lowdown(1) renders certain character sequences for easier reading. This is called &quot;smart formatting&quot;. The following character sequences are converted to output-specific glyphs. The table shows whether the sequences must be on word boundaries.</p> <table> <tr> <td>(c)</td> <td>copyright</td> </tr> <tr> <td>(r)</td> <td>registered</td> </tr> <tr> <td>(tm)</td> <td>trademark</td> </tr> <tr> <td>(sm)</td> <td>service mark</td> </tr> <tr> <td>...</td> <td>ellipsis</td> </tr> <tr> <td>. . .</td> <td>ellipsis</td> </tr> <tr> <td>---</td> <td>em-dash</td> </tr> <tr> <td>--</td> <td>en-dash</td> </tr> <tr> <td>1/4</td> <td>one-quarter</td> <td>full word boundary</td> </tr> <tr> <td>1/4th</td> <td>one-quarter</td> <td>full word boundary</td> </tr> <tr> <td>3/4</td> <td>three-quarters</td> <td>full word boundary</td> </tr> <tr> <td>3/4th</td> <td>three-quarters</td> <td>full word boundary</td> </tr> <tr> <td>3/4ths</td> <td>three-quarters</td> <td>full word boundary</td> </tr> <tr> <td>1/2</td> <td>one-half</td> <td>full word boundary</td> </tr> <tr> <td>&quot;</td> <td>left-double</td> <td>left word boundary</td> </tr> <tr> <td>&quot;</td> <td>right-double</td> <td>right word boundary</td> </tr> <tr> <td>'</td> <td>left-single</td> <td>left word boundary</td> </tr> <tr> <td>'</td> <td>right-single</td> <td>not left word boundary</td> </tr>
</table> <p>Word boundaries are defined by white-space (including the end of blocks, such as paragraphs, or end of file) or punctuation. Left word boundary refers to white-space or a left parenthesis or square bracket to the left of the sequence. Right refers to white-space or punctuation to the right.</p>
<p>Smart quotes (single and double) are not context aware: using a left or right quote depends upon the characters surrounding the quote, not whether a prior quote mark has already been used.</p> <h2>SEE ALSO</h2>
<p>lowdown(1)</p> <h2>STANDARDS</h2>
<p>The Markdown syntax accepted by lowdown(1) conforms to John Gruber's original Markdown implementation. Extensions to the language are specifically noted. They include:</p>
<dl> 
<dt><a href="http://commonmark.org">CommonMark</a></dt> <dd style="width: auto;"> </dd> 
<dt><a href="https://github.github.com/gfm">GFM</a></dt> <dd style="width: auto;"> </dd> 
<dt><a href="http://fletcherpenney.net/multimarkdown">Multimarkdown (MMD)</a></dt> <dd style="width: auto;"> </dd> 
<dt><a href="https://pandoc.org/MANUAL.html">Pandoc</a></dt> <dd style="width: auto;"> </dd> 
<dt><a href="https://michelf.ca/projects/php-markdown/extra">PHP Extra</a></dt> <dd style="width: auto;"> </dd>
</dl> <h2>AUTHORS</h2>
<p>The <code>lowdown</code> reference was originally written by Christina Sophonpanich and is maintained by Kristaps Dzonsons &lt;<a href="mailto:kristaps@bsd.lv">kristaps@bsd.lv</a>&gt;.</p>
