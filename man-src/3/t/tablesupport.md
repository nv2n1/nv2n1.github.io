---
title: "tablesupport(3)"
name: "tablesupport"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tablesupport/"
description: "FBB::TableSupport – Defines protocols for Table-support classes"
---

<p>FBB::TableSupport – Defines protocols for Table-support classes</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bobcat/tableSupport&gt;
Linking option: -lbobcat</code></pre><h2>DESCRIPTION</h2>
<p><b>FBB::TableSupport</b> is used by <i>FBB::Table</i> and <i>FBB::TableBuf</i> objects, handling some of their functionality. Users may derive classes from <i>TableSupport</i>, overriding its virtual members to determine the actual layout of tables. By default the virtual members of <i>TableSupport</i> do not separate the columns of the table from each other.</p>
<p>The Bobcat library offers the specialized class <i>TableLines</i> extending the basic facilities of <i>TableSupport</i>, offering facilities to separate rows by (partial) horizontal lines (cf. <b>tablelines</b>(3bobcat) for details).</p>
<p>More specialized handling can be realized by deriving new classes from <b>FBB::TableSupport</b>, overriding members so that they implement the programmer’s intentions. An object of this derived class may be presented to a <i>FBB::Table</i> or <i>FBB::TableBuf</i> constructor, to activate the special handling.</p> <h2>NAMESPACE</h2>
<p><b>FBB</b> <br/> All constructors, members, operators and manipulators, mentioned in this man-page, are defined in the namespace <b>FBB</b>.</p> <h2>INHERITS FROM</h2>
<p>-</p> <h2>ENUMERATION</h2>
<p>The enum <i>ColumnType</i> defines the following values (see also the description of the <i>struct HLine</i>, below):</p>
<dl> 
<dt>o</dt> 
<dd><b>SKIP</b>: <br/> a section of a row-separating line should remain empty. This value is normally not used by applications;</dd> 
<dt>o</dt> 
<dd><b>USE</b>: <br/> a section of a row-separating line should be used (e.g., by writing a (horizontal) line);</dd> 
<dt>o</dt> 
<dd><b>LEFT_FULL</b>: <br/> a (horizontal) line should be written over the total width of the separator to the left of a series of columns</dd> 
<dt>o</dt> 
<dd><b>RIGHT_FULL</b>: <br/> a (horizontal) line should be written over the total width of the separator to the right of a series of columns;</dd> 
<dt>o</dt> 
<dd><b>LEFT_MID</b>: <br/> a (horizontal) line should be written over the right-half part of the width of the separator to the left of a series of columns; the left-hand part remains blank;</dd> 
<dt>o</dt> 
<dd><b>RIGHT_MID</b>: <br/> a (horizontal) line should be written over the left-half part of the width of the separator to the right of a series of columns; the right-hand part remains blank;  </dd>
</dl>
<p>The value <i>SKIP</i> should always be used by itself; remaining values of the enum may be combined using the binary or (<i>|</i>) operator.</p> <h2>PUBLIC TYPE `HLine’</h2>
<dl> 
<dt>o</dt> 
<dd><b>struct HLine</b>: <br/> This struct has the following fields: <pre>    size_t d_row;
    size_t d_begin;
    size_t d_end;
    size_t d_type;
        </pre> It offers two constructors:</dd> 
<dt>o</dt> 
<dd><b>HLine(size_t row, size_t begin, size_t end)</b>:</dd> 
<dt>o</dt> 
<dd><b>HLine(ColumnType type, size_t row, size_t begin, size_t end)</b>: <br/> Objects of type <b>TableSupport::HLine</b> may be inserted into a <i>TableSupport</i> object to specify section(s) of a horizontal separator between table rows that should be displayed or skipped.</dd> 
 
<dd>E.g., to specify that a separator should be written</dd> 
<dt>o</dt> 
<dd>in row 1,</dd> 
<dt>o</dt> 
<dd>from column 2 up to (not including) column 5,</dd> 
<dt>o</dt> 
<dd>extending the separator to the left by half of the width of the separator between columns 1 and 2, and to the right by the full width of the separator between columns 4 and 5  </dd> 
 
<dd>the following <i>HLine</i> object should be inserted into the <i>TableSupport ts</i> object: <pre>ts &lt;&lt; HLine(LEFT_MID | RIGHT_FULL, 1, 2, 5);</pre> Multiple <i>HLine</i> objects may be inserted, in any order, into <i>TableSupport</i> objecta. When column ranges overlap then their <i>ColumType</i>s are merged.  </dd>
</dl> <h2>PROTECTED TYPES</h2>
<dl> 
<dt>o</dt> 
<dd><b>const_iterator</b>: <br/> The <i>const_iterator</i> is defined in the class’s protected section. It is an input-iterator returning iterators to <i>struct</i> <i>Field</i> (see below) objects</dd> 
 
<dd>for table columns and column separators (see below at the <i>begin</i> and <i>end</i> members)</dd> 
<dt>o</dt> 
<dd><b>struct Field</b>: <br/> A <i>Field</i> has two data members: <i>width</i> and <i>type</i>, representing, respectively, the width and <i>ColumnType</i> of a column or separating column. The <i>type</i> values of <i>Field</i> objects returned by <i>TableSupport</i> members only contain single values (like <i>SKIP</i> or <i>LEFT_MID</i>) (note that column types can be combined when inserted into <i>Table</i> objects using <i>HLine</i> objects).  </dd>
</dl> <h2>CONSTRUCTORS</h2>
<p>The default, copy and move constructors as well as the copy and move assignment operators are available.</p> <h2>OVERLOADED OPERATORS</h2>
<p>The following overloaded operators define separators between columns. The first value inserted into a <i>TableSupport</i> object defines the separator before column 0, the next one defines the separator before column 1, etc, until inserting separator <i>nColumns + 1</i>, defining the separator to the right of the table’s last column. Inserting additional separators are ignored.</p>
<dl> 
<dt>o</dt> 
<dd><b>TableSupport &amp;operator&lt;&lt;(TableSupport &amp;support, size_t width)</b>: <br/> This operator defines a column-separator of <i>width</i> space characters. <i>Width</i> may be zero, in which case no visible separator is used;</dd> 
<dt>o</dt> 
<dd><b>TableSupport &amp;operator&lt;&lt;(TableSupport &amp;support,</b> <b>std::string const &amp;text)</b>: <br/> This operator defines a separator through text. The length of the <i>text</i> defines the width of the separator. No separator is used when <i>text</i> is empty;</dd> 
<dt>o</dt> 
<dd><b>TableSupport &amp;operator&lt;&lt;(TableSupport &amp;support, HLine const &amp;hsep)</b>: <br/> This operator defines how a horizontal separator of a specified row should be displayed (see the above description of <i>HLine</i>).  </dd>
</dl> <h2>PUBLIC MEMBER FUNCTIONS</h2>
<dl> 
<dt>o</dt> 
<dd><b>void hline(size_t row) const</b>: <br/> When inserting a table into a <i>std::ostream</i> <i>Table</i> and <i>TableBuf</i> objects call this member just before the indicated row (offset) is inserted into a <i>std::ostream</i>. It calls the virtual member <i>v_hline</i>, passing it <i>row</i>. By default <i>v_hline</i> performs no actions;</dd> 
<dt>o</dt> 
<dd><b>void hline() const</b>: <br/> When inserting a table into a <i>std::ostream</i> <i>Table</i> and <i>TableBuf</i> objects call this member just after inserting the table’s final row. It calls the virtual member <i>v_hline</i> without arguments, which by default calls <i>hline(nRows)</i>;</dd> 
<dt>o</dt> 
<dd><b>void setParam(std::ostream &amp;ostr, size_t nRows, size_t nColumns,</b> <b>std::vector&lt;Align&gt; const &amp;align)</b>: <br/> This member provides the <i>TableSupport</i> object with values that are essential for its proper functioning. It is called by the <i>Table</i> and <i>TableBuf</i>’s <i>def</i> member (and manipulator) to configure the <i>TableSupport</i> with alignment specifications, where <br/> <i>ostr</i> is a reference to the <i>std::ostream</i> to receive the table, <br/> <i>nRows</i> specifies the table’s number of rows, <br/> <i>nColumns</i> specifies the table’s number of columns, <br/> <i>align</i> is a reference to a constant vector of (column) alignment specifications;</dd> 
<dt>o</dt> 
<dd><b>void vline(size_t col) const</b>: <br/> When inserting the data elements of the rows of a table into a <i>std::ostream</i> <i>Table</i> and <i>TableBuf</i> objects call this member just before inserting the data elements of column <i>col</i>. Its task is to write a column separator just before the data elements themselves. It calls the virtual member <i>v_vline</i> passing it its <i>col</i> parameter. By default <i>v_vline</i> inserts the column separator of column <i>col</i>;</dd> 
<dt>o</dt> 
<dd><b>virtual void vline() const</b>: <br/> When inserting a table into a <i>std::ostream</i> <i>Table</i> and <i>TableBuf</i> objects call this member after inserting the data elements of the rows of the table. It is called at the end of each row. It calls the virtual member <i>v_vline</i> without arguments, by default calling <i>vline(nColumns)</i> and inserting a newline into the <i>ostream</i>;</dd> 
<dt>o</dt> 
<dd><b>size_t width() const</b>: <br/> Returns the width of the table in number of characters. It may be called before actually inserting the table into a stream.  </dd>
</dl> <h2>PROTECTED MEMBER FUNCTIONS</h2>
<p>The following members are available to classes derived from <i>TableSupport</i>. Except for <i>sep</i> and <i>sepWidth</i> their values are only defined after calling <i>setParam</i> which is called from the <i>def</i> member or manipulator of <i>Table</i> or <i>TableBuf</i> objects.</p>
<dl> 
<dt>o</dt> 
<dd><b>std::vector&lt;Align&gt; const &amp;align() const</b>: <br/> A reference to a vector of <i>Align</i> objects, defining the alignments and widths of the table’s columns is returned.</dd> 
<dt>o</dt> 
<dd><b>const_iterator begin(size_t row) const</b>: <br/> An iterator is returned containing information about the first column element when displaying the horizontal separator before line <i>row</i>. Use argument <i>nRows()</i> to obtain the information about the separator beyond the last row. The `column elements’ of the table consist of its separators and data columns. <br/> Dereferencing the returned <i>const_iterator</i> returns a <i>Field</i> struct containing information about the width and type of a column element. Dereferencing the iterator returned by <i>begin</i> provides information about the leftmost column separator. By incrementing the iterator all subsequent column elements are visited. Dereferencing the iterator is defined until the iterator has reached the value returned by <i>end</i> (see below);</dd> 
<dt>o</dt> 
<dd><b>size_t colWidth(size_t col) const</b>: <br/> The width of the indicated column is returned;</dd> 
<dt>o</dt> 
<dd><b>const_iterator end(size_t row) const</b>: <br/> An iterator indicating the end of the iterator range starting at <i>begin(row)</i> is returned;</dd> 
<dt>o</dt> 
<dd><b>size_t nColumns() const</b>: <br/> The table’s number of columns is returned;</dd> 
<dt>o</dt> 
<dd><b>size_t nRows() const</b>: <br/> The table’s number of rows is returned;</dd> 
<dt>o</dt> 
<dd><b>std::ostream &amp;out() const</b>: <br/> A reference to the stream into which the table is inserted is returned;</dd> 
<dt>o</dt> 
<dd><b>std::vector&lt;std::string&gt; const &amp;sep()</b>: <br/> A reference to the separators defined for the table’s columns is returned. Element <i>col</i> refers to the separator to the left of the table’s column <i>col</i>, element <i>nColumns()</i> refers to the separator to the right of the rightmost column;</dd> 
<dt>o</dt> 
<dd><b>size_t sepWidth(size_t col) const</b>: <br/> The width of the indicated separator is returned. Element <i>col</i> refers to the separator to the left of the table column <i>col</i>, element <i>nColumns()</i> refers to the separator to the right of the rightmost table column.  </dd>
</dl> <h2>VIRTUAL MEMBER FUNCTIONS</h2>
<p>The following member functions can be overridden by derived classes to redefine the way horizontal and vertical separators are displayed.</p>
<dl> 
<dt>o</dt> 
<dd><b>virtual void v_hline(size_t row) const</b>: <br/> This member is called from <i>hline(size_t row)</i>, receiving its <i>row</i> parameter. Its task is to write a horizonal separator before row <i>row</i>. By default nothing is inserted. It may insert the horizontal separator by iterating over the range defined by the <i>begin</i> and <i>end</i> members, deciding what to do on the basis of the <i>Field</i> objects made available by dereferencing the iterators. Alternatively, to let <i>v_hline</i> insert a horizontal line spanning the full width of the table row the following implementation can be used: <pre>    void Derived::v_hline(size_t row) const
    {
        out() &lt;&lt; setfill(’-’) &lt;&lt; setw(width()) &lt;&lt; &quot;-&quot; &lt;&lt; 
                                                setfill(’ ’);
    }
       </pre> </dd> 
<dt>o</dt> 
<dd><b>virtual void v_hline() const</b>: <br/> This member is called from <i>hline()</i>. Its task is to write a (partial) horizontal line beyond the table’s last line. By default it calls <i>hline(nRows)</i>;</dd> 
<dt>o</dt> 
<dd><b>virtual void v_vline(size_t col) const</b>: <br/> This member is called from <i>vline(size_t col)</i>, receiving its <i>col</i> parameter. Its task is to write a separator before data column <i>col</i>. By default it inserts <i>separator[col]</i> if available (if that separator is not available then no separator is inserted before column <i>col</i>);</dd> 
<dt>o</dt> 
<dd><b>virtual void v_vline() const</b>: <br/> This member is called from <i>vline()</i> at the end of each of the table’s rows. Its task is to write a column separator, and to terminate the table’s line for which it is called. By default it inserts the final column separator (if defined) and a newline (<i>\n</i>) character.  </dd>
</dl> <h2>EXAMPLE</h2>
<p>See the example in the <b>table</b>(3bobcat) man-page.</p> <h2>FILES</h2>
<p><i>bobcat/tableSupport</i> - defines the class interface</p> <h2>SEE ALSO</h2>
<p><b>bobcat</b>(7), <b><a href="/docs/linux/man/3-align/">align</a></b>(3bobcat), <b><a href="/docs/linux/man/3-csvtable/">csvtable</a></b>(3bobcat), <b>table</b>(3bobcat), <b>tablebuf</b>(3bobcat), <b>tablelines</b>(3bobcat)</p> <h2>BUGS</h2>
<p>None Reported.</p> <h2>BOBCAT PROJECT FILES</h2>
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
