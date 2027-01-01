---
title: "csvtable(3)"
name: "csvtable"
section: "3"
letter: "c"
url: "/docs/linux/man/3-csvtable/"
description: "FBB::CSVTable – Sequentially fills tables row-wise"
---

<p>FBB::CSVTable – Sequentially fills tables row-wise</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bobcat/csvtable&gt;
Linking option: -lbobcat</code></pre><h2>DESCRIPTION</h2>
<p><b>FBB::CSVTable</b> is used to fill tables row-wise. By default the table’s elements are comma-separated. The elements may contain any type of data that can also be inserted into <i>std::ostreams</i>, as may also contain horizontal lines (optionally spanning multiple columns).</p>
<p>Before inserting elements into the table the widths, alignment types and precisions of the table’s columns are defined. By default values are right-aligned. While inserting table elements the alignment types and precisions may be altered for specific elements, optionally spanning multiple columns. When inserting values whose representations require more characters than the current widths of the columns receiving those values then those larger widths take precedence over the defined column widths.</p>
<p>Different from tables defined by <b>FBB::Table</b>(3bobcat) all data inserted into <i>CSVTables</i> do not have to be completely available before the table is inserted into a destination <i>std::ostream</i>. As the table’s column formats are known before entering the data the <i>CSVTable</i> knows which format to use for which column. These column format specifications may be defined in multiple ways, e.g., by using text labels and values. <i>CSVTable</i> objects always use the widest column specifications and alignment types that were specified last.</p>
<p>When inserting elements into <i>CSVTables</i> the standard <b>C++</b> IO manipulators can also be used. Table rows do not automatically end after the table’s last column has been filled. But when inserting elements beyond the last column they are inserted as-is (but then the standard I/O format specifications can still be used).</p>
<p>Table column definitions and table rows end at the end of insertion statements (see below at the descriptions of the various <i>operator&lt;&lt;</i> functions). E.g.,</p>
<pre>    CSVTable tab;
    ...
    tab &lt;&lt; 1 &lt;&lt; 2;              // two elements in this row
    tab &lt;&lt; &quot;one&quot; &lt;&lt; &quot;two&quot; &lt;&lt; 3; // three elements in this row
        </pre>

<p><i>CSVTable</i> uses two support classes handling, respectively, the definitions of the characteristics of the table’s columns and inserting values into the table’s elements. <i>CSVTabDef</i> handles the table’s column definitions, <i>CSVTabIns</i> handles insertions into the table elements. They offer various insertion operators which are described below.</p>
<p>Constructing tables normally consists of two steps: first the characteristics of the columns are defined, then values are inserted into the table’s elements. This sequence is not enforced by <i>CSVTable</i>: after inserting values into the table column definitions may be updated, whereafter additional values may be inserted into the table which then use the updated column definitions.</p> <h2>NAMESPACE</h2>
<p><b>FBB</b> <br/> All constructors, members, operators and manipulators, mentioned in this man-page, are defined in the namespace <b>FBB</b>.</p> <h2>INHERITS FROM</h2>
<p>-</p> <h2>FMT</h2>
<p><b>FBB::FMT</b> objects are returned by several free functions (like <i>left</i>, described below in section <b>FREE FUNCTIONS</b>), and <i>FMT</i> defines the enumeration <i>Align</i> (see the next section) specifying alignment types. <i>FMT</i> objects are internally used by <i>CSVTable</i> objects. A <i>FMT</i> object specifies the width, the precision when floating point numbers are inserted, the column’s alignment type (left, right or centered), and the number of table columns to use.</p>
<p><i>FMT</i> objects can be inserted into <i>std::ostream</i> objects showing its characteristics. <i>FMT</i> provides the following (const) accessors:</p>
<dl> 
<dt>o</dt> 
<dd><b>FMT::Align align()</b>: <br/> the alignment value;</dd> 
<dt>o</dt> 
<dd><b>unsigned nCols()</b>: <br/> the number of occupied columns;</dd> 
<dt>o</dt> 
<dd><b>unsigned precision()</b>: <br/> the precision used when inserting a floating point value (<i>~0U</i> (= -1 as <i>int</i>) is returned if <i>precision</i> is not used). The insertion operator shows <i>precision: -1</i> when precision is <i>~0U</i>;</dd> 
<dt>o</dt> 
<dd><b>unsigned width()</b>: <br/> the field width in number of characters;  </dd>
</dl>
<p>The static member <i>char const *FMT::align(FMT::Align value)</i> returns the textual label corresponding to <i>value</i>.</p> <h2>ALIGN ENUM</h2>
<p>The <i>enum FMT::Align</i> defines values indicating the alignment types of the table’s columns:</p>
<dl> 
<dt>o</dt> 
<dd><b>FMT::Align::CENTER</b>: <br/> The inserted information in the column is centered;</dd> 
<dt>o</dt> 
<dd><b>FMT::Align::LEFT</b>: <br/> The inserted information is left-aligned;</dd> 
<dt>o</dt> 
<dd><b>FMT::Align::RIGHT</b>: <br/> The inserted information is right-aligned (used by default);  </dd>
</dl>
<p>In addition, when inserting horizontal lines, the value <i>FMT::Align::HLINE</i> is used.</p> <h2>CONSTRUCTORS</h2>
<dl> 
<dt>o</dt> 
<dd><b>CSVTable(std::ostream &amp;out = std::cout,</b> <b>std::string const &amp;sep = &quot;, &quot;)</b>: <br/> This constructor by default writes its table to <i>std::cout</i> and uses a comma followed by a space character as column separator. During the table’s construction the stream receiving the table can be altered using <i>stream</i> members, and the separator can be changed using the <i>sep</i> member, but the separator can also be changed while filling the table’s elements (see below). When the <i>CSVTable</i> object goes out of scope the stream’s original configuration is restored;</dd> 
<dt>o</dt> 
<dd><b>CSVTable(std::ofstream &amp;&amp;tmp, std::string const &amp;sep = &quot;, &quot;)</b>: <br/> This constructor by default uses the same separator to separate the column’s elements as the first constructor, but writes the table to <i>ofstream tmp</i>, which is grabbed by <i>CSVTable</i>;</dd> 
<dt>o</dt> 
<dd><b>CSVTable(std::string const &amp;fname,</b> <b>std::string const &amp;sep = &quot;, &quot;),</b> <b>std::ios::openmode mode = ios::out</b>: <br/> This constructor by default uses the same separator to separate the column’s elements as the first constructor, but writes the table to the file having (path)name <i>fname</i>, by default (re)writing the file. If the file already exists and <i>CSVTable</i> should start writing at the file’s end use, e.g., <i>ios::ate | ios::in</i>. An exception is thrown if the specified file cannot be opened.  </dd>
</dl>
<p>The move constructor and move assignment operator are available; the copy constructor and assignment operator are not available.</p> <h2>OVERLOADED OPERATORS</h2>
<p>In the provided examples <i>tab</i> refers to an existing <i>CSVTable</i> object. Each insertion statement (note: not insertion <i>expression</i>) either defines or updates the table columns’ definitions or fills the next row of the table with data.</p>
<p><b>Defining column characteristics</b></p>
<p>The return types and left-hand side operands of the following insertion operators are specified as <i>CSVTabDef</i>. The member <i>fmt()</i> (cf. section <b>MEMBER FUNCTIONS</b>) returns a <i>CSVTabDef</i> object which is then used in combination with the following insertion operators to define the characteristics of the table’s columns.</p>
<dl> 
<dt>o</dt> 
<dd><b>CSVTabDef &amp;operator&lt;&lt;(CSVTabDef &amp;tab, FMT const &amp;fmt)</b>: <br/> This insertion operator defines the characteristics of the next table column. <i>FMT</i> objects inserted into <i>CSVTabDef</i> objects must have been returned by <i>center, left</i> or <i>right</i> (see section <b>FREE</b> <b>FUNCTIONS</b>, below), or an exception will be thrown. When redefining column specifications (e.g., when inserting <i>FMT</i> objects for previously defined columns) then the width of the wider column is used. Example: <pre>                // left align using 10 char. positions:
    tab.fmt() &lt;&lt; FBB::left(10);
                // 1st col now right aligned, but its
                // width remains 10
    tab.fmr() &lt;&lt; FBB::right(4);
    </pre>  </dd> 
<dt>o</dt> 
<dd><b>CSVTabDef &amp;operator&lt;&lt;(CSVTabDef &amp;tab, Type const &amp;value)</b>: <br/> This operator is defined for the template type <i>Type</i> parameter <i>value</i>, where <i>Type</i> values must be insertable in <i>std::ostreams</i>. The (trimmed) width of <i>value</i> when inserted into an <i>ostream</i> defines the width of the next column, which is right-aligned. As width the previous insertion operator: if a previous definition specified a larger width, then that width is kept. Example: <pre>                // 2 columns, having widths 2 and 5:
    tab.fmt() &lt;&lt; 12 &lt;&lt; &quot;hello&quot;;
       </pre>  </dd>
</dl>
<p><b>Inserting table elements</b></p>
<p>In addition to the insertion operator actually inserting a value into the next table’s column(s) several format modifying insertion operators are available. When a series of specifications are inserted before the actual value is inserted then the specification inserted just before inserting the table’s value is used, overruling that column’s default specification. Format specifications other than those provided by the standard I/O manipulators are ignored when used beyond the table’s last column.</p>
<p>The return types and left-hand side operands of the following insertion operators use <i>CSVTabIns</i> objects. <i>CSVTable’s</i> conversion operator <i>operator CSVTabIns()</i> described below returns a <i>CSVTabIns</i> object which is used by the following insertion operators to insert values into the table.</p>
<dl> 
<dt>o</dt> 
<dd><b>CSVTabIns &amp;operator&lt;&lt;(CSVTabIns &amp;tab, FMT::hline)</b>: <br/> This operator inserts a horizontal line in the table’s next column element. It is ignored when used beyond the table’s last column;</dd> 
<dt>o</dt> 
<dd><b>CSVTabIns &amp;operator&lt;&lt;(CSVTabIns &amp;tab, (*FMT::hline)(unsigned</b> <b>nColumns))</b>: <br/> This operator inserts a horizontal line spanning the next <i>nColumns</i> columns of the table. If the argument <i>nColumns</i> is omitted then a horizontal line is inserted spanning all of the table’s remaining columns. When covering multiple columns no separators are used between the columns containing horizontal lines but one continuous horizontal line is used instead. The horizontal line is never written beyond the table’s last column.</dd> 
<dt>o</dt> 
<dd><b>CSVTabIns &amp;operator&lt;&lt;(CSVTabIns &amp;tab, Type const &amp;value)</b>: <br/> This operator is defined for the template type <i>Type</i> parameter <i>value</i>, where <i>Type</i> values must be insertable in <i>std::ostreams</i>. The value is inserted into the next table column, using the format specification that’s active for that column. However, the specifications may be altered just before inserting the value. Values inserted beyond the table’s last column are inserted as-is (although standard <i>I/O</i> manipulators can still be used);</dd> 
<dt>o</dt> 
<dd><b>CSVTabIns &amp;operator&lt;&lt;(CSVTabIns &amp;tab, FMT const &amp;fmt)</b>: <br/> <i>FMT</i> objects are returned by several free functions defined in the <i>FBB</i> namespace (i.e., <i>center, left,</i> or <i>right</i>, described below in section <b>FREE FUNCTIONS</b>). Example: <pre>            // left align using precision 2. E.g.,
            // e.g., ’12.13     ’
    tab &lt;&lt; left(2) &lt;&lt; 12.1278;
    </pre>  </dd> 
<dt>o</dt> 
<dd><b>CSVTabIns &amp;operator&lt;&lt;(CSVTabIns &amp;tab, FMT::Align align)</b>: <br/> The alignment argument can be <i>FMT::CENTER, FMT::LEFT</i> or <i>FMT::RIGHT</i>. Example: <pre>            // centers ’12’ in its column,
            // e.g., ’    12    ’
    tab &lt;&lt; FMT::CENTER &lt;&lt; 12;
    </pre>  </dd> 
<dt>o</dt> 
<dd><b>void operator&lt;&lt;(CSVTabIns &amp;tab,</b> <b>std::ios_base &amp;(*func)(std::ios_base &amp;))</b>: <br/> This insertion operator accepts manipulators like <i>std::left</i> and <i>std::right</i>. When inserting these manipulators the next value to insert into the table is manipulated accordingly, overruling the next column’s default specification. Example: <pre>            // ’hi’ is left-aligned, using the
            // using the default width and precision
    tab &lt;&lt; std::left &lt;&lt; &quot;hi&quot;;
       </pre>  </dd> 
<dt>o</dt> 
<dd><b>CSVTabIns &amp;operator&lt;&lt;(CSVTabIns &amp;tab, Sep const &amp;sep)</b>: <br/> The separator used when starting to insert values into the table’s next row is changed to the separator specified by <i>sep</i>. It remains active for the table’s current row, also when inserting values beyond the table’s last column. Example: <pre>            // writes, e.g., ’one, hi  there’
    tab &lt;&lt; &quot;one&quot; &lt;&lt; FMT::Sep{&quot; &quot;} &lt;&lt; &quot;hi&quot; &lt;&lt; &quot;there&quot;;
       </pre>  </dd> 
<dt>o</dt> 
<dd><b>operator CSVTabIns()</b>: <br/> The conversion operator returns a <i>CSVTabIns</i> object which is used in combination with the above insertion operators to insert values into the next row of the table. Normally insertions start at column 1, but when called after calling <i>tab.more</i> (see below) then insertions continue after the last element that was inserted into <i>tab.more</i>. Each time this conversion operator is used another row is added to the table. Insertions beyond the table’s last column are processed, but <i>CSVTabIns’s</i> insertion operators are ignored, inserting values as-is. However, in that case the standard <i>std::ostream</i> manipulators can also be used;</dd> 
<dt>o</dt> 
<dd><b>void operator()(std::string const &amp;text)</b>: <br/> Calls <i>text, 0</i> to insert the trimmed comma-separated elements of <i>text</i> into the table’s next row;</dd> 
<dt>o</dt> 
<dd><b>FMT const &amp;operator[](unsigned idx) const</b>: <br/> Returns the default <i>FMT</i> specification of column <i>idx</i> (see also the description of the member <i>size()</i> below).  </dd>
</dl> <h2>MEMBER FUNCTIONS</h2>
<p>In the provided examples <i>tab</i> refers to an existing <i>CSVTable</i> object.</p>
<dl> 
<dt>o</dt> 
<dd><b>std::vector&lt;FMT&gt; const &amp;columns() const</b>: <br/> Returns a reference to the vector containing the format specifications of the table managed by <i>CSVTable</i>;</dd> 
<dt>o</dt> 
<dd><b>CSVTabDef &amp;fmt(unsigned idx = 0)</b>: <br/> The elements inserted into the <i>CSVTabDef</i> object returned by <i>fmt()</i> define the specifications of the table’s columns. Specifications start at column offset <i>idx</i>, using 0 if not specified (its argument may not exceed the number of already defined columns or an exception is thrown). When called repeatedly for already specified columns then the widths of existing columns are kept if they exceed the widths of the corresponding inserted <i>FMT</i> elements. Repeated <i>fmt</i> calls may specify more columns than previous calls, in which case new columns are added to the table;</dd> 
<dt>o</dt> 
<dd><b>void fmt(std::string const &amp;colSpecs, unsigned idx = 0)</b>: <br/> The comma-separated space-trimmed words of <i>colSpecs</i> define the widths of right-aligned table columns, starting at column index <i>idx</i>, using 0 if not specified (its argument may not exceed the number of already defined columns or an exception is thrown). When called repeatedly for already specified columns then the widths of existing columns are kept if they exceed the lengths of the corresponding trimmed words. Repeated calls may specify more columns than previous calls, in which case additional columns are added to the table. Example: <pre>            // Define three right-aligned columns,
            // having widths of 3, 3 and 5.
    tab.fmt(&quot;one, two, three&quot;);
            // add columns 4 thru 6
    tab.fmt(&quot;one, two, three&quot;, 3);
       </pre>  </dd> 
<dt>o</dt> 
<dd><b>unsigned idx() const</b>: <br/> The index of the column that will be used at the next insertion is returned. When inserting more values than the number of defined table columns then the return value of the member <i>size</i> is returned;</dd> 
<dt>o</dt> 
<dd><b>CSVTabIns more(unsigned idx = ~0U)</b>: <br/> When the default <i>idx</i> argument is used then values that are inserted into the returned <i>CSVTabIns</i> object are inserted beyond the last-used column of the table’s current row (which may be the row’s first element).</dd> 
 
<dd>When using another argument then insertions start in column <i>idx</i>. If <i>dx</i> exceeds the last-used column index then intermediate columns remain empty.</dd> 
 
<dd>If <i>idx</i> is less than the column index that is used at the next insertion an exception is thrown.</dd> 
 
<dd>Insertions beyond the table’s last column are processed, but then <i>CSVTabIns’s</i> insertion operators are ignored, inserting values as-is. However, in that case the standard <i>std::ostream</i> manipulators can also be used;</dd> 
 
<dd>Following <i>more</i> the current row doesn’t end, but values inserted next are inserted into the same row. Example: <pre>            // a row containing one element:
    tab &lt;&lt; 1;
            // the next row contains 2 elements:
    tab.more() &lt;&lt; 1 &lt;&lt; 2;
            // now containing 4 elements
            // (element at idx 2 remains empty):
    tab.more(3) &lt;&lt; 4;
            // completes the row, now having
            // 5 elements:
    tab &lt;&lt; 5;
       </pre>  </dd> 
 
<dd>Following <i>more</i> calls the current row ends at the next <i>tab.row</i> call. If following <i>more</i> calls the current row should merely end then simply use <i>tab.row()</i>;</dd> 
<dt>o</dt> 
<dd><b>void more(std::string const &amp;text, unsigned idx = ~0U)</b>: <br/> This member’s <i>idx</i> parameter is handled as described at the previous member.</dd> 
 
<dd>The trimmed comma-separated elements of <i>text</i> are inserted into the current row, without ending the current row;</dd> 
<dt>o</dt> 
<dd><b>CSVTabIns row(unsigned idx = ~0U)</b>: <br/> This member’s <i>idx</i> parameter and insertions into the returned <i>CSVTabIns</i> object are handled as described at the first <i>more</i> member, but the current row ends at the end of the statement. Example: <pre>            // a row containing one element:
    tab &lt;&lt; 1;
            // the next row contains 2 elements:
    tab.more() &lt;&lt; 1 &lt;&lt; 2;
            // the now contains 4 elements
            // (element at idx 2 remains empty):
    tab.row(3) &lt;&lt; 4;
       </pre>  </dd> 
<dt>o</dt> 
<dd><b>void row(std::string const &amp;text, unsigned idx = ~0U)</b>: <br/> This member’s <i>idx</i> parameter is handled as described at the first <i>more</i> member.</dd> 
 
<dd>The trimmed comma-separated elements of <i>text</i> are inserted into the current row, whereafter the row ends;</dd> 
<dt>o</dt> 
<dd><b>void stream(std::ostream &amp;out)</b>: <br/> After calling <i>tab.stream(out)</i> the table’s construction continues at the next row using the stream <i>out</i>;</dd> 
<dt>o</dt> 
<dd><b>void stream(std::ofstream &amp;&amp;tmp)</b>: <br/> After calling this member the table’s construction continues at the next row using the <i>ofstream tmp</i>, whih is grabbed by <i>CSVTable</i>;</dd> 
<dt>o</dt> 
<dd><b>void stream(std::string const &amp;fname,</b> <b>std::ios::openmode mode = std::ios::out)</b>: <br/> After calling this member the table’s construction continues at the next row using the (path)name <i>fname</i>, by default (re)writing the file. If the file already exists and <i>CSVTable</i> should start writing at the file’s end use, e.g., <i>ios::ate | ios::in</i>. An exception is thrown if the specified file cannot be opened;</dd> 
<dt>o</dt> 
<dd><b>std::ostream &amp;stream()</b>: <br/> A reference to the currently used stream is returned;</dd> 
<dt>o</dt> 
<dd><b>std::string const &amp;sep() const</b>: <br/> Returns the currently used default column separator;</dd> 
<dt>o</dt> 
<dd><b>void sep(std::string const &amp;separator)</b>: <br/> Changes the currently used default column separator to <i>separator</i>;</dd> 
<dt>o</dt> 
<dd><b>unsigned size() const</b>: <br/> The number of defined columns is returned.  </dd>
</dl> <h2>FREE FUNCTIONS</h2>
<p>In the following examples <i>tab.fmt()</i> refers to a <i>CSVTabDef</i> object.</p>
<p><b>Defining Column Characteristics</b></p>
<p>The following functions are used to specify the alignment, width and optional precision of columns. The first argument of these functions specifies the column’s width, the second argument is optional and specifies the column’s precision (used when inserting floating point values). The precision is only used if its value is less than the column’s width.</p>
<dl> 
<dt>o</dt> 
<dd><b>FMT center(unsigned width, unsigned precision = ~0U)</b>: <br/> When inserting this function’s return value into <i>tab.fmt()</i> the values inserted into its column are centered in fields of <i>width</i> characters wide. Example: <pre>            // values are centered in fields of 10
            // characters wide, floating point values
            // use 3 digit behind the decimal point:
    tab.fmt() &lt;&lt; center(10, 3);
       </pre>  </dd> 
<dt>o</dt> 
<dd><b>FMT center(std::string const &amp;str, unsigned precision = ~0U)</b>: <br/> A convenience function calling <i></i> <i>str.length(), precision</i> <i></i>;</dd> 
<dt>o</dt> 
<dd><b>FMT left(unsigned width, unsigned precision = ~0U)</b>: <br/> When inserting this function’s return value into <i>tab.fmt()</i> the values inserted into its column are left-aligned in fields of <i>width</i> characters wide. Example: <pre>            // values are left-aligned in fields
            // of 5 characters wide.
    tab.fmt() &lt;&lt; left(5);
       </pre> </dd> 
<dt>o</dt> 
<dd><b>FMT left(std::string const &amp;str, unsigned precision = ~0U)</b>: <br/> A convenience function calling <i>left(str.length(), precision)</i>;</dd> 
<dt>o</dt> 
<dd><b>FMT right(unsigned width, unsigned precision = ~0U)</b>: <br/> When inserting this function’s return value into <i>tab.fmt()</i> the values inserted into its column are right-aligned in fields of <i>width</i> characters wide. Example: <pre>            // values are right-aligned in fields
            // of 5 characters wide.
    tab.fmt() &lt;&lt; right(5);
       </pre> Right-alignment is also used when using <i>CSVTab’s fmt(std::string)</i> member or when directly inserting values into <i>CSVTabDef</i> objects;</dd> 
<dt>o</dt> 
<dd><b>FMT right(std::string const &amp;str, unsigned precision = ~0U)</b>: <br/> A convenience function calling <i>right(str.length(), precision)</i>.  </dd>
</dl>
<p><b>Inserting Table Elements</b></p>
<p>In the following examples <i>tab</i> refers to a <i>CSVTable</i> object returning a <i>CSVTabIns</i> object using its conversion operator.</p>
<p>Except for the function <i>hline</i> the following functions are used to alter the column’s default alignment and precision. The precision is only used if its value is less than the column’s width. By specifying <i>~0U</i> the precision is ignored. If only the default alignment should be overruled then inserting the corresponding <i>FMT::Align</i> value suffices.</p>
<p>Altering the default alignment of individual columns:</p>
<dl> 
<dt>o</dt> 
<dd><b>FMT</b> <b>precision</b> <b></b>: <br/> After inserting this function’s return value into <i>tab</i> the value inserted next is centered, using <i>precision</i> when inserting floating point values. <pre>            // centers 9.87 in column 1
    tab &lt;&lt; center(2) &lt;&lt; 9.876&quot;;
       </pre>  </dd> 
<dt>o</dt> 
<dd><b>FMT left(precision)</b>: <br/> After inserting this function’s return value into <i>tab</i> the value inserted next is left-aligned, using <i>precision</i> when inserting floating point values. <pre>            // left-aligns 9.87 in column 1
    tab &lt;&lt; left(2) &lt;&lt; 9.876&quot;;
       </pre>  </dd> 
<dt>o</dt> 
<dd><b>FMT right(precision)</b>: <br/> When inserting this function’s return value into <i>tab</i> the value inserted next is right-aligned, using <i>precision</i> when inserting floating point values. <pre>            // right-aligns 9.87 in column 1
    tab &lt;&lt; right(2) &lt;&lt; 9.876&quot;;
       </pre> By default <i>CSVTable</i> uses right-alignment.  </dd>
</dl>
<p><b>Joining columns:</b></p>
<p>Alignments specifications may span multiple columns. This is realized through the <i>join</i> functions. When inserting a value after inserting the return value of a <i>join</i> member then that value is inserted occupying all the columns and using the alignment type specified when calling <i>join</i>. If necessary the number of columns is reduced to avoid exceeding the table’s last column.</p>
<dl> 
<dt>o</dt> 
<dd><b>FMT join(unsigned nCols, FMT::Align align, unsigned precision = ~0U)</b>: <br/> A value that’s inserted into the table after inserting <i>join’s</i> return value occupies <i>nCols</i> columns, using alignment type <i>align</i>, and optionally using <i>precision</i> when inserting floating point values. The alignment specification must be <i>FMT::CENTER,</i> <i>FMT::LEFT</i> or <i>FMT::RIGHT</i>. Example: <pre>            // writes (assuming columns 2 and 3 occupy
            // 10 characters):
            //      left,    mid    , right
    tab &lt;&lt; &quot;left&quot; &lt;&lt; join(2, FMT::CENTER) &lt;&lt; &quot;mid&quot; &lt;&lt; &quot;right&quot;&quot;;
    </pre>  </dd> 
<dt>o</dt> 
<dd><b>FMT join(FMT::Align align, unsigned precision = ~0U)</b>: <br/> Same effect as the previous <i>join</i> function, but this function occupies all remaining columns of the table’s current row (this can also be accomplished by calling the first <i>join</i> function specifying <i>~0U</i> as its first argument).  </dd>
</dl>
<p><b>Inserting horizontal lines:</b></p>
<p>If a single table element should contain a horizontal line then simply inserting <i>Align::HLINE</i> works fine. The <i>hline</i> functions are used to insert horizontal lines spanning one or more table columns.</p>
<dl> 
<dt>o</dt> 
<dd><b>FMT hline(unsigned nCols = ~0U)</b>: <br/> When inserting this function’s return value into a <i>CSVTabIns</i> object a horizontal line spanning <i>nCols</i> columns is inserted into the table. If necessary <i>nCols</i> is reduced so that the horizontal line does not exceed the table’s last column. When spanning multiple columns no column separated are used between the spanned columns: a single uninterrupted horizontal line is inserted. Example: <pre>            // columns 1 and 2: a horizontal line, column 3:
            // contains ’hi’ (preceded by the column separator)
    tab &lt;&lt; hline(2) &lt;&lt; &quot;hi&quot;;
        </pre>  </dd>
</dl> <h2>EXAMPLE</h2>
<pre>#include &lt;bobcat/csvtable&gt;
using namespace FBB;
int main()
{
    CSVTable tab;
    tab.fmt() &lt;&lt; &quot;case&quot; &lt;&lt; right(&quot;length&quot;, 2) &lt;&lt; right(&quot;weight&quot;, 1) &lt;&lt;
                           right(&quot;length&quot;, 2) &lt;&lt; right(&quot;weight&quot;, 1);
    tab.sep(&quot;  &quot;);
    tab &lt;&lt; hline();
    tab &lt;&lt; &quot;&quot; &lt;&lt; join(4, FMT::CENTER) &lt;&lt; &quot;Gender&quot;;
    tab &lt;&lt; &quot;&quot; &lt;&lt; hline();
    tab &lt;&lt; &quot;&quot; &lt;&lt; join(2, FMT::CENTER) &lt;&lt; &quot;Female&quot; &lt;&lt;
                 join(2, FMT::CENTER) &lt;&lt; &quot;Male&quot;;
    tab &lt;&lt; &quot;&quot; &lt;&lt; hline(2) &lt;&lt; hline(2);
    tab &lt;&lt; &quot;Case&quot; &lt;&lt; &quot;Length&quot; &lt;&lt; &quot;Weight&quot; &lt;&lt; &quot;Length&quot; &lt;&lt; &quot;Weight&quot;;
    tab &lt;&lt; hline();
    tab &lt;&lt; 1 &lt;&lt; 1.744 &lt;&lt; 55.345 &lt;&lt; 1.7244 &lt;&lt; 64.801;
    tab &lt;&lt; 2 &lt;&lt; 1.58  &lt;&lt; 57.545 &lt;&lt; 1.8174 &lt;&lt; 81.451;
    tab &lt;&lt; 3 &lt;&lt; 1.674 &lt;&lt; 62.125 &lt;&lt; 1.8244 &lt;&lt; 80.201;
    tab &lt;&lt; hline();
}
    </pre>

<p>This program writes the following table to <i>std::cout</i>:</p>
<pre>------------------------------------
                  Gender
      ------------------------------
          Female           Male
      --------------  --------------
Case  Length  Weight  Length  Weight
------------------------------------
   1    1.74    55.3    1.72    64.8
   2    1.58    57.5    1.82    81.5
   3    1.67    62.1    1.82    80.2
------------------------------------
    </pre>
 <h2>FILES</h2>
<p><i>bobcat/csvtable</i> - defines the class interface</p> <h2>SEE ALSO</h2>
<p><b>bobcat</b>(7), <b>table</b>(3bobcat)</p> <h2>BUGS</h2>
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
