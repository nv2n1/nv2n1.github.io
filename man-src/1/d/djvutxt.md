---

title: "djvutxt(1)"
name: "djvutxt"
section: "1"
letter: "d"
url: "/docs/linux/man/1-djvutxt/"
description: "djvutxt – Extract the hidden text from DjVu documents."
---

<p>djvutxt – Extract the hidden text from DjVu documents.</p>
 <h2>SYNOPSIS</h2>
<pre><code>djvutxt [options] inputdjvufile [outputtxtfile]</code></pre><h2>DESCRIPTION</h2>
<p>Program <b>djvutxt</b> decodes the hidden text layer of a DjVu document <i>inputdjvufile</i> and prints it into file <i>outputtxtfile</i> or on the standard output. The hidden text layer is usually generated with the help of an optical character recognition software.</p>
<p>Without options <b>-detail</b> and <b>-escape</b>, this program simply outputs the UTF-8 text. Option <b>-detail</b> cause the output of S-expressions describing the text and its location. Option <b>-escape</b> uses C-style escape sequences to represent nonprintable non-ASCII characters.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>--page=</b><i>pagespec</i></dt> 
<dd>Specify which pages should be processed. When this option is not specified, the text of all pages of the documents is concatenated into the output file. The page specification <i>pagespec</i> contains one or more comma-separated page ranges. A page range is either a page number, or two page numbers separated by a dash. For instance, specification <b>1-10</b> outputs pages 1 to 10, and specification <b>1,3,99999-4</b> outputs pages 1 and 3, followed by all the document pages in reverse order up to page 4.</dd> 
<dt><b>--detail=</b><i>keyword</i></dt> 
<dd>This options causes <b>djvutxt</b> to output S-expressions specifying the position of the text in the page. See the manual page <b><a href="/docs/linux/man/1-djvused/">djvused</a></b>(1) for a description of the output format. Argument <i>keyword</i> specifies the maximum level of detail for which text location is reported. The recognized values are: <b>page</b>, <b>column</b>, <b>region</b>, <b>para</b>, <b>line</b>, <b>word</b>, and <b>char</b>. All other values are interpreted as <b>char</b>.</dd> 
<dt><b>--escape</b></dt> 
<dd>Output escape sequences of the form <b> &quot;ooo&quot;</b> for all non ASCII or non printable UTF-8 characters and for the backslash character.     </dd>
</dl> <h2>REMARKS</h2>
<p>Use program <b><a href="/docs/linux/man/1-djvused/">djvused</a></b>(1) for more control over the text layer.</p>
 <h2>CREDITS</h2>
<p>This program was initially written by Andrei Erofeev &lt;andrew_erofeev@yahoo.com&gt; and was then improved Bill Riemers &lt;docbill@sourceforge.net&gt; and many others. It was then rewritten to use the ddjvuapi by Leon Bottou &lt;leonb@sourceforge.net&gt;.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-djvu/">djvu</a></b>(1), <b><a href="/docs/linux/man/1-djvused/">djvused</a></b>(1)</p>
