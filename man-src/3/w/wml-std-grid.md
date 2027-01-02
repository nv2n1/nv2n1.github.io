---
title: "wml::std::grid(3)"
name: "wml-std-grid"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wml-std-grid/"
description: "wml::std::grid – Layout Grid"
---

<p>wml::std::grid – Layout Grid</p> <h2>SYNOPSIS</h2>
<pre><code> #use wml::std::grid
 &lt;grid [attributes]&gt;
   &lt;cell [attributes]&gt;...&lt;/cell&gt;
     :
   &lt;cell [attributes]&gt;...&lt;/cell&gt;
 &lt;/grid&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;&lt;grid&gt;&quot; container tag provides a mixture between a HTML table and a TeX-like way of specifying its dimensions and the alignment of its cells.</p> <h2>ATTRIBUTES</h2>
<p>First the possible attributes for &quot;&lt;grid&gt;&quot;:</p>
<dl> 
<dt>&quot;summary&quot;</dt> 
<dd>This attribute will be inserted into the &quot;table&quot; tag, see documentation of HTML 4.0 for details on why this attribute is recommended.</dd> 
<dt>&quot;layout&quot;</dt> 
<dd>This specifies the layout of the grid in X and Y dimension, i.e. &quot;3x2&quot; means 3 columns (x-dimension) and 2 rows (y-dimension). Default is &quot;1x&quot;<i>NCELL</i> where <i>NCELL</i> is the number of <b>cell</b> tags or in other words: Default is a top-down list.</dd> 
<dt>&quot;align&quot;</dt> 
<dd>This specifies the horizontal alignment of the cells in a row. The argument has to contain as many characters as there are cells in a row. The supported alignment characters are `&quot;l&quot;' (left), `&quot;r&quot;' (right) and `&quot;c&quot;' (center). Default is `&quot;l...l&quot;' (as much &quot;l&quot;'s as there are cells in a row).</dd> 
<dt>&quot;valign&quot;</dt> 
<dd>This specifies the vertical alignment of the cells in a column. The argument has to contain as many characters as there are cells in a column. The supported alignment characters are `&quot;t&quot;' (top), `&quot;b&quot;' (bottom) and `&quot;m&quot;' (middle). Default is `&quot;t...t&quot;' (as much &quot;t&quot;'s as there are cells in a column).</dd> 
<dt>&quot;width&quot;</dt> 
<dd>This is the corresponding attribute of the HTML &quot;&lt;table&gt;&quot; tag. Use it to set the width of the grid. Default is no specified width.</dd> 
<dt>&quot;spacing&quot;</dt> 
<dd>This is the corresponding attribute to &quot;cellspacing&quot; of the HTML &quot;&lt;table&gt;&quot; tag. Use it to set the spacing of cells in the grid, i.e. the space around the content of each cell. Default is 0 (no space).</dd> 
<dt>&quot;padding&quot;</dt> 
<dd>This is the corresponding attribute to &quot;&lt;cellpadding&gt;&quot; of the HTML &quot;&lt;table&gt;&quot; tag. Use it to set the padding between cells in the grid, i.e. the inter-cell space. Default is 0 (no space).</dd> 
<dt>&quot;border&quot;</dt> 
<dd>This is the corresponding attribute of the HTML &quot;&lt;table&gt;&quot; tag. Use it to set the border width of the grid. Default is 0 (no border).</dd> 
<dt>&quot;bgcolor&quot;</dt> 
<dd>This is the corresponding attribute of the HTML &quot;&lt;table&gt;&quot; tag. Use it to set the background color of the grid. Default is no specified color.</dd> 
<dt>&quot;color&quot;</dt> 
<dd>This sets the foreground (text) color of the grid's contents. Actually this sets the default for the same attribute of &quot;&lt;cell&gt;&quot;. Default is no specified color.</dd>
</dl>
<p>Second the possible attributes for &quot;&lt;cell&gt;&quot;:</p>
<dl> 
<dt>&quot;align&quot;</dt> 
<dd>This is the corresponding attribute of the HTML &quot;&lt;td&gt;&quot; tag. Use it to set the horizontal alignment of the cell's contents. Default is taken from the same attribute of &quot;&lt;grid&gt;&quot;.</dd> 
<dt>&quot;valign&quot;</dt> 
<dd>This is the corresponding attribute of the HTML &quot;&lt;td&gt;&quot; tag. Use it to set the vertical alignment of the cell's contents. Default is taken from the same attribute of &quot;&lt;grid&gt;&quot;.</dd> 
<dt>&quot;bgcolor&quot;</dt> 
<dd>This is the corresponding attribute of the HTML &quot;&lt;td&gt;&quot; tag. Use it to set the background color of a particular cell. Default is no specified color.</dd> 
<dt>&quot;color&quot;</dt> 
<dd>This sets the foreground (text) color of the cell's contents. This is done via the HTML &quot;&lt;font&gt;&quot; tag. Default is no specified color or the color from the same attribute of &quot;&lt;grid&gt;&quot;.</dd> 
<dt>&quot;rowspan&quot;</dt> 
<dd>This is the corresponding attribute of the HTML &quot;&lt;td&gt;&quot; tag. Use it to span a cell over more then one row of the grid. Default is 1 row.</dd> 
<dt>&quot;colspan&quot;</dt> 
<dd>This is the corresponding attribute of the HTML &quot;&lt;td&gt;&quot; tag. Use it to span a cell over more then one column of the grid. Default is 1 column.</dd> 
<dt>&quot;width&quot;</dt> 
<dd>This is the corresponding attribute of the HTML &quot;&lt;td&gt;&quot; tag. Use it to set the width of the cell. Default is no specified width.</dd> 
<dt>&quot;height&quot;</dt> 
<dd>This is the corresponding attribute of the HTML &quot;&lt;td&gt;&quot; tag. Use it to set the height of the cell. Default is no specified height.</dd>
</dl> <h2>EXAMPLE</h2>
<pre>  &lt;grid bgcolor=&quot;#000000&quot; color=&quot;#ffffff&quot;
        layout=&quot;3x2&quot; align=&quot;llr&quot; valign=&quot;tm&quot;&gt;
    &lt;cell&gt;A&lt;/cell&gt; &lt;cell&gt;B&lt;/cell&gt; &lt;cell&gt;C&lt;/cell&gt;
    &lt;cell&gt;D&lt;/cell&gt; &lt;cell&gt;E&lt;/cell&gt; &lt;cell&gt;F&lt;/cell&gt;
  &lt;/grid&gt;
</pre> <h2>AUTHOR</h2>
<pre> Ralf S. Engelschall
 rse@engelschall.com
 www.engelschall.com
</pre> <h2>REQUIRES</h2>
<pre> Internal: P1, P2, P3, P5
 External: --
</pre> <h2>SEE ALSO</h2>
<p>HTML &lt;&quot;table&quot;&gt;-tag.</p>
