---
title: "scdoc(5)"
name: "scdoc"
section: "5"
letter: "s"
url: "/docs/linux/man/5-scdoc/"
description: "scdoc – document format for writing manual pages"
---

<p>scdoc – document format for writing manual pages</p> <h2>SYNTAX</h2>
<p>Input files must use the UTF-8 encoding.</p> <h3>Preamble</h3>
<p>Each scdoc file must begin with the following preamble:</p>

<p><i>NAME</i>(<i>section</i>) [&quot;left_footer&quot; [&quot;center_header&quot;]]</p>
<p><i>NAME</i> is the name of the man page you are writing, and <i>section</i> is the section you're writing for (see <i><a href="/docs/linux/man/1-man/">man</a></i>(1) for information on manual sections).</p>
<p><i>left_footer</i> and <i>center_header</i> are optional arguments which set the text positioned at those locations in the generated man page, and <b>must</b> be surrounded with double quotes.</p> <h3>Section headers</h3>
<p>Each section of your man page should begin with something similar to the following:</p>

<p># HEADER NAME</p>
<p>Subsection headers are also understood - use two hashes. Each header must have an empty line on either side.</p> <h3>Paragraphs</h3>
<p>Begin a new paragraph with an empty line.</p> <h3>Line breaks</h3>
<p>Insert a line break by ending a line with ++.</p>
<p>The result looks <br/> like this.</p> <h3>Formatting</h3>
<p>Text can be made <b>bold</b> or <i>underlined</i> with asterisks and underscores: *bold* or _underlined_. Underscores in the_middle_of_words will be disregarded.</p> <h3>Indentation</h3>
<p>You may indent lines with tab characters (<b>\t</b>) to indent them by 4 spaces in the output. Indented lines may not contain headers.</p>

<p>The result looks something like this.</p><p>You may use multiple lines and most <i>formatting</i>.</p> <p>Deindent to return to normal, or indent again to increase your indentation depth.</p> <h3>Lists</h3>
<p>You may start bulleted lists with dashes (-), like so:</p>
 <pre>- Item 1
- Item 2
	- Subitem 1
	- Subitem 2
- Item 3</pre> <p>The result looks like this:</p>

<ul> <li>Item 1</li> <li>Item 2</li>
</ul> <ul> <li>Subitem 1</li> <li>Subitem 2</li>
</ul> <dl> 
<dt>•</dt> 
<dd>Item 3</dd>
</dl>
<p>You may also extend long entries onto another line by giving it the same indent level, plus two spaces. They will be rendered as a single list entry.</p>
 <pre>- Item 1 is pretty long so let's
  break it up onto two lines
- Item 2 is shorter
	- But its children can go on
	  for a while</pre> 
<ul> <li>Item 1 is pretty long so let's break it up onto two lines</li> <li>Item 2 is shorter</li>
</ul> <dl> 
<dt>•</dt> 
<dd>But its children can go on for a while</dd>
</dl> <h3>Numbered lists</h3>
<p>Numbered lists are similar to normal lists, but begin with periods (.) instead of dashes (-), like so:</p>
 <pre>. Item 1
. Item 2
. Item 3,
  with multiple lines</pre> 
<dl> 
<dt>1.</dt> 
<dd>Item 1</dd> 
<dt>2.</dt> 
<dd>Item 2</dd> 
<dt>3.</dt> 
<dd>Item 3, with multiple lines</dd>
</dl> <h3>Tables</h3>
<p>To begin a table, add an empty line followed by any number of rows.</p>
<p>Each line of a table should start with | or : to start a new row or column respectively (or space to continue the previous cell on multiple lines), followed by [ or - or ] to align the contents to the left, center, or right, followed by a space and the contents of that cell. You may use a space instead of an alignment specifier to inherit the alignment of the same column in the previous row. Each row must have the same number of columns; empty columns are permitted.</p>
<p>The first character of the first row is not limited to | and has special meaning. [ will produce a table with borders around each cell. | will produce a table with no borders. ] will produce a table with one border around the whole table.</p>
<p>To conclude your table, add an empty line after the last row.</p>
 <pre>[[ *Foo*
:- _Bar_
:-
|  *Row 1*
:  Hello
:] world!
|  *Row 2*
:  こんにちは
:  世界
   !</pre> 
<table border="1" style="border-style: solid;"> <tr> <td><b>Foo</b></td> <td style="text-align: center;"><i>Bar</i></td> <td style="text-align: center;"></td> </tr> <tr> <td><b>Row 1</b></td> <td style="text-align: center;">Hello</td> <td style="text-align: right;">world!</td> </tr> <tr> <td><b>Row 2</b></td> <td style="text-align: center;">こんにちは</td> <td style="text-align: right;">世界 !</td> </tr>
</table>
<p>You may also cause columns to expand to fill the available space with &lt; (left align), = (center align), and &gt; (right align), like so:</p>
 <pre>[[ *Normal column*
:&lt; Expanded column
|  *Foo*
:  Bar</pre> 
<table border="1" style="border-style: solid;"> <tr> <td><b>Normal column</b></td> <td>Expanded column</td> </tr> <tr> <td><b>Foo</b></td> <td>Bar</td> </tr>
</table>
 <h3>Literal text</h3>
<p>You may turn off scdoc formatting and output literal text with escape codes and literal blocks. Inserting a \ into your source will cause the subsequent symbol to be treated as a literal and copied directly to the output. You may also make blocks of literal syntax like so:</p>
 <pre>```
_This formatting_ will *not* be interpreted by scdoc.
```</pre> <p>These blocks will be indented one level. Note that literal text is shown literally in the man viewer - that is, it's not a means for inserting your own roff macros into the output. Note that \ is still interpreted within literal blocks, which for example can be useful to output ``` inside of a literal block.</p> <h3>Comments</h3>
<p>Lines beginning with ; and a space are ignored.</p>
 <pre>; This is a comment</pre> <h2>CONVENTIONS</h2>
<p>By convention, all scdoc documents should be hard wrapped at 80 columns.</p> <h2>SEE ALSO</h2>
<p><i>scdoc</i>(1)</p> <h2>AUTHORS</h2>
<p>Maintained by Drew DeVault &lt;sir@cmpwn.com&gt;. Up-to-date sources can be found at https://git.sr.ht/~sircmpwn/scdoc and bugs/patches can be submitted by email to ~sircmpwn/public-inbox@lists.sr.ht.</p>
