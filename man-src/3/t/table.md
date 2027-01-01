---
title: "table(3)"
name: "table"
section: "3"
letter: "t"
url: "/docs/linux/man/3-table/"
description: "FBB::Table – Generates row- or column-wise filled tables"
---

<p>FBB::Table – Generates row- or column-wise filled tables</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bobcat/table&gt;
Linking option: -lbobcat</code></pre><h2>DESCRIPTION</h2>
<p><b>FBB::Table</b> objects can be used to create tables. Tables are filled either column- or row-wise. Many of the table’s characteristics may be fine-tuned using a separate <b>FBB::TableSupport</b> object (cf. <b>tablesupport</b>(3bobcat)). When no <b>FBB::TableSupport</b> object is used, a plain table, filled row-wise or column-wise, is constructed which can be inserted into a <b>std::ostream</b>.</p>
<p>Tables defined by <i>Table</i> consist of rows and a fixed number of columns. The number of columns is specified at construction time, the number of rows also depends on the number of inserted elements. Columns and rows are addressed using indices (starting at 0). Before the leftmost column, between the columns and beyond the last column <i>separators</i> are defined. By default these separators are empty, but each separator may be given a (fixed) width or content. The separator before column <i>col</i> is addressed as separator <i>col</i>, the rightmost separator is addressed as separator <i>nColummns</i>.</p>
<p>Rows can also be separated from each other using separators. These separating rows are empty by default. The row-separator before row <i>row</i> is addressed as row-separator <i>row</i>. The row-separator following the final row is addressed as row-separator <i>nRows</i>, where <i>nRows</i> is the value returned by the <i>nRows</i> member function.</p>
<p>Non-default (i.e., non-empty) separators are defined using <i>FBB::TableSupport</i> objects (cf. <b>tablesupport</b>(3bobcat)).</p>
<p><i>Table</i> objects look a lot like <i>ostream</i> objects, using a simple way to define new elements: each new insertion defines another table element, and it is difficult to end a row before it has received its <i>nColumn</i> number of elements. <i>Table</i>’s sister-class, <i>TableBuf</i>, is a <i>std::streambuf</i> type of class, offering additional control through the use of a wrapping <i>ostream</i> class object.</p> <h2>NAMESPACE</h2>
<p><b>FBB</b> <br/> All constructors, members, operators and manipulators, mentioned in this man-page, are defined in the namespace <b>FBB</b>.</p> <h2>INHERITS FROM</h2>
<p><b>std::ostringstream</b> - <i>Table</i> inherits from <b>std::ostringstream</b>, allowing insertions into a <b>Table</b> object. Each separate insertion adds another element to the <b>Table</b> object.</p>
<p><b>FBB::TableBase</b> - This class implements common elements of the table implementation. The <i>TableBase</i> class is not intended to be used by itself, and no separate man-page is provided. Facilities provided by <i>Table</i> which were inherited from <i>TableBase</i> are described in this man-page.</p> <h2>ENUMERATIONS</h2>
<p>The following enumerations are defined by the class <b>FBB::Table</b>: <b>enum FillDirection</b> <br/> This enumeration defines two values:</p>
<dl> 
<dt>o</dt> 
<dd><b>ROWWISE</b>: <br/> When this value is specified at construction time, elements are added row-wise to the table. I.e., the second element inserted into the <i>Table</i> will be found in the second column of the first row;</dd> 
<dt>o</dt> 
<dd><b>COLUMNWISE</b>: <br/> When this value is specified at construction time, elements are added column-wise to the table. I.e., the second element is found in the second row of the first column.  </dd>
</dl>
<p><b>enum WidthType</b> <br/> This enumeration defines two values:</p>
<dl> 
<dt>o</dt> 
<dd><b>COLUMNWIDTH</b>: <br/> Specify this value when the columns may have variable widths. In this case each column will be as wide as its widest element. This is the default <i>WidthType</i> used by <i>Table</i> objects.</dd> 
<dt>o</dt> 
<dd><b>EQUALWIDTH</b>: <br/> Specify this value when all of the table’s columns must have equal widths (i.e., equal to the width of the widest table element),  </dd>
</dl> <h2>CONSTRUCTORS</h2>
<dl> 
<dt>o</dt> 
<dd><b>Table(size_t nColumns, Table::FillDirection direction,</b> <b>Table::WidthType widthType = Table::COLUMNWIDTH)</b>: <br/> The table’s number of columns, the fill directions and the column width-type must be provided. The number of rows is implied by the combination of this parameter and the number of elements that is actually inserted into the <i>Table</i> object. The <i>direction</i> parameter specifies the way new elements are added to the <i>Table</i> object: row-wise or column-wise. Finally, the <i>widthType</i> parameter is used to specify the way the width of the table’s columns is determined. Each column either defines its own width or all columns have equal widths.</dd> 
<dt>o</dt> 
<dd><b>Table(TableSupport &amp;tableSupport, size_t nColumns,</b> <b>Table::FillDirection direction,</b> <b>Table::WidthType widthType = Table::COLUMNWIDTH)</b>: <br/> This constructor operates identically to the previous constructor, but expects an additional reference to a <i>TableSupport</i> object. A <i>TableSupport</i> object offers additional formatting features used by the table defining elements like horizontal lines between rows, additional separators, etc, etc. The <i>TableSupport</i> object is passed as a non-const reference as the <i>Table</i> object must be able to manipulate its data. See <b>tablesuppport</b>(3bobcat) for more information about <i>TableSupport</i>.  </dd>
</dl>
<p>Copy and move constructors (and assignment operators) are not available.</p> <h2>OVERLOADED OPERATORS</h2>
<dl> 
<dt>o</dt> 
<dd><b>std::ostream &amp;operator&lt;&lt;(std::ostream &amp;str, Table &amp;table)</b>: <br/> This operator inserts a <i>Table</i> into a <i>std::ostream</i> object. This operator requires a non-const table as it may have to complete the table by adding empty elements (i.e., empty strings) to obtain a completely filled rectangular table;</dd> 
<dt>o</dt> 
<dd><b>Table &amp;operator&lt;&lt;(Table &amp;obj, Align const &amp;align)</b>: <br/> This operator changes the default alignment of either a column or an element. It is a wrapper around the member <i>setAlign</i> (see below for its description). By default, all elements are right-aligned (see also <b><a href="/docs/linux/man/3-align/">align</a></b>(3bobcat));</dd> 
<dt>o</dt> 
<dd><b>Table &amp;operator&lt;&lt;(Table &amp;obj, Type const &amp;item)</b>: <br/> This operator is defined as a function template: <i>Type</i> is a template type parameter instantiated to a type for which <i>std::ostringstream</i> insertions are possible. It inserts the value/object <i>item</i> into the <i>Table</i>’s <i>std::ostringstream</i> base class object as the table’s next element.  </dd>
</dl> <h2>MEMBER FUNCTIONS</h2>
<dl> 
<dt>o</dt> 
<dd><b>Table &amp;append(std::string const &amp;text</b> <b>char const *sep = &quot; \t&quot;, bool addEmpty = false)</b>: <br/> Fields in <i>text</i> separated by one of the characters in <i>sep</i> are added as elements to the <i>Table</i> object. Empty fields are ignored unless the parameter <i>addEmpty</i> is <i>true</i>;</dd> 
<dt>o</dt> 
<dd><b>void clear()</b>: <br/> The content of the table is erased;</dd> 
<dt>o</dt> 
<dd><b>void clearStr()</b>: <br/> The content of its <i>std::ostringstream</i> base class buffer is erased;</dd> 
<dt>o</dt> 
<dd><b>Table &amp;def()</b>: <br/> After inserting elements into a <i>Table</i> object its number of elements may or may not be an integral multiple of the number of columns specified at construction time. To `complete’ a <i>Table</i> object to a rectangular object, for which all column widths and alignments have been determined <i>def</i> can be called. It is automatically called by <i>operator&lt;&lt;(ostream, Table)</i>. In other situations it may be called explicitly to force the insertion of another row in a table using <i>ROWWISE</i> insertions. With <i>COLUMNWISE</i> insertions its working is complex, since new elements added to a <i>COLUMNWISE</i> filled table will reshuffle its elements over the table’s columns;</dd> 
<dt>o</dt> 
<dd><b>void fill(InputIterator begin, InputIterator end)</b>: <br/> This member is defined as a member template; <i>InputIterator</i> is a template type parameter representing any input iterator. It can also be, e.g., a pointer to an insertable type. The iterators must point to data elements which can be inserted into an <i>std::ostream</i>. The range of values implied by the member’s iterator pair are inserted into the table as new elements;</dd> 
<dt>o</dt> 
<dd><b>void push_back(std::string const &amp;element)</b>: <br/> New elements can be added to the table using <i>push_back</i>. It could e.g., be called from a <i>back_inserter</i> adaptor;</dd> 
<dt>o</dt> 
<dd><b>size_t nRows()</b>: <br/> The table’s current number of rows is returned. It is initialized to 0, and after that updated when <i>def</i> has been called;</dd> 
<dt>o</dt> 
<dd><b>Table &amp;setAlign(Align const &amp;align)</b>: <br/> The alignment type of either a column or an element of the <i>Table</i> object is defined using <i>setAlign</i>. The standard alignments <i>std::left, std::right</i> and <i>std::internal</i> may be specified, but in addition the alignment <i>FBB::center</i> may be used if elements should be centered into their column. A construction like <pre>tab &lt;&lt; Align(2, FBB::center)</pre> requests centering of all elements in the table’s column having index value 2 (i.e., the table’s 3rd column), whereas a construction like <pre>tab &lt;&lt; Align(2, 3, FBB::center)</pre> requests centering of element [2][3]. It is the responsibility of the programmer to ensure that such elements exist. By default, all elements are right-aligned. )</dd>
</dl> <h2>MANPULATORS</h2>
<dl> 
<dt>o</dt> 
<dd><b>Table &amp;def(Table &amp;table)</b>: <br/> This manipulator can be inserted into a table to call the table’s <i>def</i> member.  </dd>
</dl> <h2>EXAMPLE</h2>
<pre>#include &lt;iostream&gt;
#include &lt;bobcat/table&gt;
#include &lt;bobcat/tablelines&gt;
using namespace std;
using namespace FBB;
int main(int argc, char **argv)
{
    TableLines tablelines;
                                // width/separators of cols 0, 1 and 2
    tablelines &lt;&lt; 0 &lt;&lt; &quot; | &quot; &lt;&lt; &quot; | &quot;;
                                // hline over cols 1 and 2 of row 1
    tablelines &lt;&lt; TableLines::HLine(1, 1, 3);
    Table tab(tablelines, 3, Table::ROWWISE, Table::EQUALWIDTH);
    // or: Table tab(tablelines, 3, Table::ROWWISE);
    tab &lt;&lt; Align(0, std::left);     // set column non-default alignment
    tab.fill(argv + 1, argv + argc);// fill range of values
    cout &lt;&lt; tab &lt;&lt; ’\n’;            // complete the table and insert
    tab &lt;&lt; &quot;hello&quot; &lt;&lt; &quot;&quot; &lt;&lt; &quot;wo&quot;;   // add additional elements.
    if (tab.nRows() &gt; 2)
        tab &lt;&lt; Align(2, 2, center); // set the layout of a specific element
    cout &lt;&lt; tab &lt;&lt; ’\n’;
}
</pre>
 <h2>FILES</h2>
<p><i>bobcat/table</i> - defines the class interface;</p>
 <h2>SEE ALSO</h2>
<p><b>bobcat</b>(7), <b><a href="/docs/linux/man/3-align/">align</a></b>(3bobcat), <b><a href="/docs/linux/man/3-csvtable/">csvtable</a></b>(3bobcat), <b>manipulator</b>(3bobcat), <b>tablebuf</b>(3bobcat), <b>tablelines</b>(3bobcat), <b>tablesupport</b>(3bobcat)</p> <h2>BUGS</h2>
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
