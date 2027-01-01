---
title: "ebook-polish(1)"
name: "ebook-polish"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ebook-polish/"
description: "ebook-polish – ebook-polish"
---

<p>ebook-polish – ebook-polish</p> 
<pre>ebook-polish [options] input_file [output_file]
</pre>
<p>Polishing books is all about putting the shine of perfection onto your carefully crafted e-books.</p>
<p>Polishing tries to minimize the changes to the internal code of your e-book. Unlike conversion, it does not flatten CSS, rename files, change font sizes, adjust margins, etc. Every action performs only the minimum set of changes needed for the desired effect.</p>
<p>You should use this tool as the last step in your e-book creation process.</p>
<p>Note that polishing only works on files in the AZW3 or EPUB or KEPUB formats.</p>
<p>Whenever you pass arguments to <b>ebook-polish</b> that have spaces in them, enclose the arguments in quotation marks. For example: &quot;/some path/with spaces&quot;</p> <h2>[OPTIONS]</h2> <dl> 
<dt><b>--add-soft-hyphens, -H</b></dt> 
<dd>Add soft hyphens to all words in the book. This allows the book to be rendered better when the text is justified, in readers that do not support hyphenation.</dd>
</dl><dl> 
<dt><b>--compress-images, -i</b></dt> 
<dd>Losslessly compress images in the book, to reduce the filesize, without affecting image quality.</dd>
</dl><dl> 
<dt><b>--cover, -c</b></dt> 
<dd>Path to a cover image. Changes the cover specified in the e-book. If no cover is present, or the cover is not properly identified, inserts a new cover.</dd>
</dl><dl> 
<dt><b>--download-external-resources, -d</b></dt> 
<dd>Download external resources such as images, stylesheets, etc. that point to URLs instead of files in the book. All such resources will be downloaded and added to the book so that the book no longer references any external resources.</dd>
</dl><dl> 
<dt><b>--embed-fonts, -e</b></dt> 
<dd>Embed all fonts that are referenced in the document and are not already embedded. This will scan your computer for the fonts, and if they are found, they will be embedded into the document. Please ensure that you have the proper license for embedding the fonts used in this document.</dd>
</dl><dl> 
<dt><b>--help, -h</b></dt> 
<dd>show this help message and exit</dd>
</dl><dl> 
<dt><b>--jacket, -j</b></dt> 
<dd>Insert a <b>&quot;</b>book jacket<b>&quot;</b> page at the start of the book that contains all the book metadata such as title, tags, authors, series, comments, etc. Any previous book jacket will be replaced.</dd>
</dl><dl> 
<dt><b>--opf, -o</b></dt> 
<dd>Path to an OPF file. The metadata in the book is updated from the OPF file.</dd>
</dl><dl> 
<dt><b>--remove-jacket</b></dt> 
<dd>Remove a previous inserted book jacket page.</dd>
</dl><dl> 
<dt><b>--remove-soft-hyphens</b></dt> 
<dd>Remove soft hyphens from all text in the book.</dd>
</dl><dl> 
<dt><b>--remove-unused-css, -u</b></dt> 
<dd>Remove all unused CSS rules from stylesheets and &lt;style&gt; tags. Some books created from production templates can have a large number of extra CSS rules that don<b>'</b>t match any actual content. These extra rules can slow down readers that need to parse them all.</dd>
</dl><dl> 
<dt><b>--smarten-punctuation, -p</b></dt> 
<dd>Convert plain text dashes, ellipsis, quotes, multiple hyphens, etc. into their typographically correct equivalents. Note that the algorithm can sometimes generate incorrect results, especially when single quotes at the start of contractions are involved.</dd>
</dl><dl> 
<dt><b>--subset-fonts, -f</b></dt> 
<dd>Subsetting fonts means reducing an embedded font to contain only the characters used from that font in the book. This greatly reduces the size of the font files (halving the font file sizes is common). For example, if the book uses a specific font for headers, then subsetting will reduce that font to contain only the characters present in the actual headers in the book. Or if the book embeds the bold and italic versions of a font, but bold and italic text is relatively rare, or absent altogether, then the bold and italic fonts can either be reduced to only a few characters or completely removed. The only downside to subsetting fonts is that if, at a later date you decide to add more text to your books, the newly added text might not be covered by the subset font.</dd>
</dl><dl> 
<dt><b>--upgrade-book, -U</b></dt> 
<dd>Upgrade the internal structures of the book, if possible. For instance, upgrades EPUB 2 books to EPUB 3 books.</dd>
</dl><dl> 
<dt><b>--verbose</b></dt> 
<dd>Produce more verbose output, useful for debugging.</dd>
</dl><dl> 
<dt><b>--version</b></dt> 
<dd>show program<b>'</b>s version number and exit</dd>
</dl><h2>Author</h2>
<p>Kovid Goyal</p> <h2>Copyright</h2>
<p>Kovid Goyal</p>
