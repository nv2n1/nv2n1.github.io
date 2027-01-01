---
title: "tablebuf(3)"
name: "tablebuf"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tablebuf/"
description: "FBB::Table – Generates row- or column-wise filled tables from information inserted into a std::ostream"
---

<p>FBB::Table – Generates row- or column-wise filled tables from information inserted into a std::ostream</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bobcat/tablebuf&gt;
Linking option: -lbobcat</code></pre><h2>DESCRIPTION</h2>
<p><b>FBB::Tablebuf</b> objects are <b>std::streambuf</b> objects that can be used to create tables. The tables are filled either column-wise or row-wise. Many of the table’s characteristics may be fine-tuned by a separate <b>FBB::TableSupport</b> object, described in a separate man-page (<b>TableSupport</b>(3bobcat)). When no <b>FBB::TableSupport</b> object is used, a plain row-wise or column-wise table is constructed which can be inserted into a <b>std::ostream</b>. Displaying a table (e.g., at the standard output stream) involves the following steps:</p>
<dl> 
<dt>o</dt> 
<dd>Optionally, a <i>TableSupport</i> object is created;</dd> 
<dt>o</dt> 
<dd>A <i>Tablebuf</i> object is created (maybe passing it a <i>TableSupport</i> object);</dd> 
<dt>o</dt> 
<dd>The <i>Tablebuf</i> object is used to initialize a <i>std::ostream</i></dd> 
<dt>o</dt> 
<dd>The elements of the table are filled by inserting information into that <i>std::ostream</i></dd> 
<dt>o</dt> 
<dd>The <i>Tablebuf</i> itself contains the formatted table and may itself be inserted into a <i>std::ostream</i> like <i>std::cout</i>.  </dd>
</dl>
<p>Tables defined by <i>TableBuf</i> consist of a (number of element dependent) number of rows and a fixed number of columns, the latter value is specified at construction time. Columns and rows are normally addressed using index values (starting at 0). Before the leftmost column, between the columns and beyond the last column <i>separators</i> are defined. By default the separators are empty, but each separator may be given a (fixed) width or content. The separator before column <i>col</i> is addressed as separator <i>col</i>, the rightmost separator is addressed as separator <i>nColummns</i>.</p>
<p>Likewise, rows can be separated from each other using separators. These separating rows are also empty by default. The row-separator before row <i>row</i> is addressed as row-separator <i>row</i>. The row-separator following the final row is addressed as row-separator <i>nRows</i>, where <i>nRows</i> is the value returned by the <i>nRows</i> member function.</p>
<p>Non-default (i.e., non-empty) separators are defined using <i>FBB::TableSupport</i> objects (cf. <b>tablesupport</b>(3bobcat)).</p>
<p><i>TableBuf</i>’s sister-class <i>Table</i> can be used to insert elements into a table in a more direct way. With <i>TableBuf</i> <i>field separators</i> are used to switch to the next table-element, and (with row-wise filled tables) a <i>row</i> <i>separator</i> can be used to switch to the next row when it’s only partially defined. Instead, with <i>Table</i> objects each new insertion defines another table element, and no wrapping <i>std::ostream</i> object is required.</p> <h2>NAMESPACE</h2>
<p><b>FBB</b> <br/> All constructors, members, operators and manipulators, mentioned in this man-page, are defined in the namespace <b>FBB</b>.</p> <h2>INHERITS FROM</h2>
<p><b>std::streambuf</b> - allowing <i>TableBuf</i> objects to be wrapped in <i>std::ostream</i> objects.</p>
<p><b>FBB::TableBase</b> - This class implements common elements of the table implementation (the <i>FBB::TableBuf</i> class is also derived from <i>TableBase</i>). The <i>TableBase</i> class is not intended to be used otherwise, and no separate man-page is provided. All facilities provided by <i>Table</i> inherited from <i>TableBase</i> are described in this man-page.</p> <h2>ENUMERATIONS</h2>
<p>The following enumerations are defined in the class <b>FBB::Tablebuf</b>.</p>
<p><b>enum FillDirection</b> <br/> This enumeration has two values:</p>
<dl> 
<dt>o</dt> 
<dd><b>ROWWISE</b>: <br/> When this value is specified at construction time, elements are added row-wise to the table. I.e., the second element inserted into the <b>Table</b> will be found in the second column of the first row.</dd> 
<dt>o</dt> 
<dd><b>COLUMNWISE</b>: <br/> When this value is specified at construction time, elements are added column-wise to the table. I.e., the second element will be found in the second row of the first column.  </dd>
</dl>
<p><b>enum WidthType</b> <br/> This enumeration holds two values:</p>
<dl> 
<dt>o</dt> 
<dd><b>COLUMNWIDTH</b>: <br/> This value may be specified when the columns should be allowed variable widths. In this case each column will be as wide as its widest element. This is the default <b>WidthType</b> used by <b>Table</b> objects.</dd> 
<dt>o</dt> 
<dd><b>EQUALWIDTH</b>: <br/> This value may be specified when all the table’s columns should have equal width (i.e., equal to the width of the widest table element),  </dd>
</dl> <h2>CONSTRUCTORS</h2>
<dl> 
<dt>o</dt> 
<dd><b>Tablebuf(size_t nColumns, Table::FillDirection direction,</b> <b>Table::WidthType widthType = Table::COLUMNWIDTH)</b>: <br/> The table’s number of columns, the fill directions and the column width-type must be provided. The number of rows is implied by the combination of this parameter and the number of elements that is actually inserted into the <b>Table</b> object. The <b>direction</b> parameter specifies the way new elements are added to the <b>Table</b> object: row-wise or column-wise. Finally, the <i>widthType</i> parameter is used to specify the way the width of the table’s columns is determined. Each column either defines its own width or all columns have equal widths.</dd> 
<dt>o</dt> 
<dd><b>TableBuf(TableSupport &amp;tableSupport, Table::FillDirection direction,</b> <b>Table::WidthType widthType = Table::COLUMNWIDTH)</b>: <br/> This constructor operates identically to the previous constructor, but expects an additional reference to a <b>TableSupport</b> object. A <b>TableSupport</b> object offers additional formatting features used by the table defining elements like horizontal lines between rows, additional separators, etc, etc. The <b>TableSupport</b> object is passed as a non-const reference as the <b>Table</b> object must be able to manipulate its data. See <b>tablesuppport</b>(3bobcat) for more information about <i>TableSupport</i>.  </dd>
</dl>
<p>Copy and move constructors (and assignment operators) are not available.</p> <h2>OVERLOADED OPERATORS</h2>
<dl> 
<dt>o</dt> 
<dd><b>std::ostream &amp;operator&lt;&lt;(std::ostream &amp;out, TableBuf &amp;tablebuf)</b>: <br/> This operator inserts a <b>TableBuf</b> into a <i>std::ostream</i> object. Note that the <i>TableBuf</i> object inserted into <i>out</i> is a non-const object, as the table may have to be completed by adding empty elements for missing ones. The <i>out</i> stream should not be equal to the <i>std::ostream</i> object that is used to wrap in a <i>TableBuf</i> object.</dd> 
<dt>o</dt> 
<dd><b>TableBuf &amp;operator&lt;&lt;(TableBuf &amp;obj, Align const &amp;align)</b>: <br/> This operator is used to change the default alignment of either a column or an element. It is a wrapper around the member <i>setAlign()</i> (see below for its description). By default, all elements are right-aligned. See <b><a href="/docs/linux/man/3-align/">align</a></b>(3bobcat) for more information about the <i>Align</i> class. Unlike the insertion operators available for <i>Table</i> type objects, the insertion operator for <i>TableBuf</i> objects is only used to define column or cell-alignment.  </dd>
</dl> <h2>MEMBER FUNCTIONS</h2>
<dl> 
<dt>o</dt> 
<dd><b>void clear()</b>: <br/> The content of the table are erased. All existing elements are removed, and the table will be empty.</dd> 
<dt>o</dt> 
<dd><b>size_t nRows()</b>: <br/> The currently available number of rows in the table is returned. Its value is only defined after calling <b>def()</b>.</dd> 
<dt>o</dt> 
<dd><b>TableBuf &amp;setAlign(Align const &amp;align)</b>: <br/> The alignment type of either a column or an element of the <b>TableBuf</b> object is defined using <i>setAlign</i>. The standard alignments <i>std::left,</i> <i>std::right</i> and <i>std::internal</i> may be specified, but in addition the alignment <i>FBB::center</i> may be used if elements should be centered into their column. A construction like <pre>tab &lt;&lt; Align(2, FBB::center)</pre> requests centering of all elements in the table’s column having index value 2 (i.e., the table’s 3rd column), whereas a construction like <pre>tab &lt;&lt; Align(2, 3, FBB::center)</pre> requests centering of element [2][3]. It is the responsibility of the programmer to ensure that such elements exist. By default, all elements are right-aligned.</dd> 
<dt>o</dt> 
<dd><b>TableBuf &amp;def()</b>: <br/> After inserting elements into a <i>TableBuf</i> object its number of elements may or may not be an integral multiple of the number of columns specified at construction time. To `complete’ a <b>TableBuf</b> object to a rectangular object, for which all column widths and alignments have been determined <i>def</i> may be called. It is automatically called by <i>operator&lt;&lt;(ostream, TableBuf)</i>. In other situations it may be called explicitly to force the insertion of another row in a table using <i>ROWWISE</i> insertions. With <i>COLUMNWISE</i> insertions its working is complex, since new elements added to a <i>COLUMNWISE</i> filled table will reshuffle its elements over the table’s columns.</dd> 
<dt>o</dt> 
<dd><b>setFieldSeparator(char fs)</b>: <br/> The default field separator is the `backspace’ (<i>\b</i>) character. After inserting a field separator the next table element will be defined. Inserting two field separators inserts an table empty element and starts the definition of the next element. This field separator character can be redefined by this function. Calling <i>setFieldSeparator</i> without argument disables the use of a field separator character, and only leaves the use of the <i>fs</i> manipulator to switch to the next field.</dd> 
<dt>o</dt> 
<dd><b>setRowSeparator(char rs)</b>: <br/> The default row separator is the newline character (<i>\n</i>). After inserting a row separator the next element to enter into the table will be the leftmost element of the next row. Inserting two row separators adds an empty row to the table. Calling <i>setRowSeparator</i> without argument disables the use of a row separator character, and only leaves the use of the <i>rs</i> manipulator to switch to the next field.  </dd>
</dl> <h2>MANPULATORS</h2>
<dl> 
<dt>o</dt> 
<dd><b>Table &amp;def(Table &amp;table)</b>: <br/> This manipulator can be inserted into a a <i>TableBuf</i>’s wrapping <i>ostream</i> to call the table’s <b>def()</b> member.</dd> 
<dt>o</dt> 
<dd><b>FBB::fs</b>: <br/> This manipulator can be inserted into a <i>TableBuf</i>’s wrapping <i>ostream</i> to switch to the next field of the table. It is an alternative to using the field separator character.</dd> 
<dt>o</dt> 
<dd><b>FBB::rs</b>: <br/> This manipulator can be inserted into a <i>TableBuf</i>’s wrapping <i>ostream</i> to switch to the next row of the table. It is an alternative to using the row separator character.  </dd>
</dl> <h2>EXAMPLE</h2>
<pre>#include &lt;iostream&gt;
#include &lt;ostream&gt;
#include &lt;string&gt;
#include &lt;algorithm&gt;
#include &lt;iterator&gt;
#include &lt;bobcat/tablebuf&gt;
#include &lt;bobcat/tablelines&gt;
using namespace std;
using namespace FBB;
int main()
{
    TableLines tablelines;
    tablelines &lt;&lt; 0;            // set separator widths
    for (size_t sep = 0; sep != 8; ++sep)
        tablelines &lt;&lt; 3;
    TableBuf tab(tablelines, 8, TableBuf::ROWWISE);
    ostream out(&amp;tab);
    copy(istream_iterator&lt;string&gt;(cin), istream_iterator&lt;string&gt;(),
            ostream_iterator&lt;string&gt;(out, &quot;\b&quot;));
    cout &lt;&lt; tab &lt;&lt; ’\n’;            // complete the table and insert
}
</pre>
 <h2>FILES</h2>
<p><i>bobcat/tablebuf</i> - defines the class interface;</p>
 <h2>SEE ALSO</h2>
<p><b>bobcat</b>(7), <b><a href="/docs/linux/man/3-align/">align</a></b>(3bobcat), <b><a href="/docs/linux/man/3-csvtable/">csvtable</a></b>(3bobcat), <b>manipulator</b>(3bobcat), <b>tablelines</b>(3bobcat), <b>tablesupport</b>(3bobcat), <b>table</b>(3bobcat)</p> <h2>BUGS</h2>
<p>Note that <i>def()</i> will reshuffle elements over the table’s columns when new elements are added to the table subsequent to calling <i>def()</i></p> <h2>BOBCAT PROJECT FILES</h2>
<dl> 
<dt>o</dt> 
<dd><i>https://fbb-git.gitlab.io/bobcat/</i>: gitlab project page;  </dd>
</dl>
<p>Debian Bobcat project files:</p>
<dl> 
<dt>o</dt> 
<dd><i>libbobcat6</i>: debian package containing the shared library, changelog and copyright note;</dd> 
<dt>o</dt> 
<dd><i>libbobcat-dev</i>: debian package containing the static library, headers, manual pages, and developer info;  </dd>
</dl> <h2>BOBCAT</h2>
<p>Bobcat is an acronym of `Brokken’s Own Base Classes And Templates’.</p> <h2>COPYRIGHT</h2>
<p>This is free software, distributed under the terms of the GNU General Public License (GPL).</p> <h2>AUTHOR</h2>
<p>Frank B. Brokken (<b>f.b.brokken@rug.nl</b>).</p>
