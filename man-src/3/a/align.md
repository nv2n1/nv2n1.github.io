---
title: "align(3)"
name: "align"
section: "3"
letter: "a"
url: "/docs/linux/man/3-align/"
description: "FBB::Align – Class to align elements in Table objects"
---

<p>FBB::Align – Class to align elements in Table objects</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bobcat/align&gt;</code></pre><p>Linking option: -lbobcat</p><h2>DESCRIPTION</h2>
<p>This class defines objects used by the class <b>FBB::Table</b> to define the alignment of its columns and/or elements.</p> <h2>NAMESPACE</h2>
<p><b>FBB</b> <br/> All constructors, members, operators and manipulators, mentioned in this man-page, are defined in the namespace <b>FBB</b>.</p> <h2>INHERITS FROM</h2>
<p>-</p> <h2>ADDITIONAL TYPEDEF</h2>
<p>The type <b>FBB::Manipulator</b> can be used as a shorthand for</p>
<pre>        std::ios_base &amp;(*)(std::ios_base &amp;)
            </pre>
<p>which is the prototype of standard io-manipulators like <i>std::left</i>.</p> <h2>MANIPULATOR</h2>
<p>The following manipulator (not part of the <b>FBB::Align</b>, class but defined in the <i>FBB</i> namespace) can be specified as <i>Align</i>-object constructor arguments and can be stored in <i>Align</i> objects through, e.g., <i>setManip</i>:</p>
<dl> 
<dt>o</dt> 
<dd><b>FBB::center</b>:  </dd>
</dl> <h2>CONSTRUCTORS</h2>
<dl> 
<dt>o</dt> 
<dd><b>Align(Manipulator manip)</b>: <br/> This constructor is used to specify an alignment which, when inserted into a <i>Table</i>, is used for all the table’s elements. This general alignment type may be modified of specific columns and/or elements using the following constructors;</dd> 
<dt>o</dt> 
<dd><b>Align(size_t column = 0, Manipulator manip = std::right)</b>: <br/> This constructor defines how the content of column `<i>column</i>’ of a <i>Table</i> object are aligned. When used, it is the responsibility of the programmer to ensure that the table’s column exists (i.e., the <i>Table</i> must have a column index <i>column</i>);</dd> 
<dt>o</dt> 
<dd><b>Align(int row, size_t column, Manipulator manip)</b>: <br/> This constructor defines the alignment of element <i>[row][column]</i> of a <i>Table</i> object. Before using this constructor table element <i>[row][column]</i> must have been defined. E.g., <pre>    Table tab{  3, Table::ROWWISE };
    tab &lt;&lt; &quot;xx00x &quot; &lt;&lt; &quot; x01x &quot; &lt;&lt; &quot; x02xx&quot; &lt;&lt;
            10 &lt;&lt; 11 &lt;&lt; 12;
    tab &lt;&lt; Align(1, 1, FBB::center);
       </pre>  </dd>
</dl>
<p>Copy and move constructors (and assignment operators) are available.</p> <h2>OVERLOADED OPERATORS</h2>
<dl> 
<dt>o</dt> 
<dd><b>operator size_t() const</b>: <br/> Returns the value representing a requested width of an element in a <i>Table</i> object.  </dd>
</dl> <h2>MEMBER FUNCTIONS</h2>
<dl> 
<dt>o</dt> 
<dd><b>size_t col() const</b>: <br/> Returns the object’s column index;</dd> 
<dt>o</dt> 
<dd><b>bool hasRow() const</b>: <br/> Returns <i>true</i> if the object’s <i></i> member returns a sensible value;</dd> 
<dt>o</dt> 
<dd><b>size_t row() const</b>: <br/> Returns the object’s row index;</dd> 
<dt>o</dt> 
<dd><b>Manipulator manip() const</b>: <br/> Returns the <i>Manipulator</i> stored in the object;</dd> 
<dt>o</dt> 
<dd><b>void setWidth(size_t width)</b>: <br/> Defines the field-width of element(s) of a <i>Table</i> object to which the <i>Align</i> object refers;</dd> 
<dt>o</dt> 
<dd><b>void setManip(Manipulator manip)</b>: <br/> Changes the object’s currently stored <i>Manipulator</i>.  </dd>
</dl> <h2>EXAMPLE</h2>
<p>See the <b>table</b>(3bobcat) man-page.</p> <h2>FILES</h2>
<p><i>bobcat/align</i> - defines the class interface</p> <h2>SEE ALSO</h2>
<p><b>bobcat</b>(7), <b>csvtable</b>(3bobcat), <b>manipulator</b>(3bobcat), <b>table</b>(3bobcat)</p> <h2>BUGS</h2>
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
