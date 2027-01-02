---
title: "Excel::Template::Container::Worksheet(3)"
name: "excel-template-container-worksheet"
section: "3"
letter: "e"
url: "/docs/linux/man/3-excel-template-container-worksheet/"
description: "Excel::Template::Container::Worksheet – Excel::Template::Container::Worksheet"
---

<p>Excel::Template::Container::Worksheet – Excel::Template::Container::Worksheet</p> <h2>PURPOSE</h2>
<p>To provide a new worksheet.</p> <h2>NODE NAME</h2>
<p>WORKSHEET</p> <h2>INHERITANCE</h2>
<p>Excel::Template::Container</p> <h2>ATTRIBUTES</h2>
<ul> <li>NAME <p>This is the name of the worksheet to be added.</p> </li> <li>PROTECT <p>If the attribute exists, it will mark the worksheet as being protected. Whatever value is set will be used as the password.</p> <p>This activates the HIDDEN and LOCKED nodes.</p> </li> <li>KEEP_LEADING_ZEROS <p>This will change the behavior of the worksheet to preserve leading zeros.</p> </li> <li>HIDE_GRIDLINE <p>his method is used to hide the gridlines on the screen and printed page. Gridlines are the lines that divide the cells on a worksheet. Screen and printed gridlines are turned on by default in an Excel worksheet. If you have defined your own cell borders you may wish to hide the default gridlines.</p> <p>$worksheet-&gt;<b>hide_gridlines()</b>;</p> <p>The following values of $option are valid:</p>  <pre>    0 : Don't hide gridlines
    1 : Hide printed gridlines only
    2 : Hide screen and printed gridlines
    </pre> <p>If you don't supply an argument or use undef the default option is 1, i.e. only the printed gridlines are hidden.</p> </li> <li>LANDSCAPE <p>This will set the worksheet's orientation to landscape.</p> </li> <li>PORTRAIT <p>This will set the worksheet's orientation to portrait.</p> <p>While this is the default, it's useful to override the default at times. For example, in the following situation:</p>  <pre>  &lt;workbook landscape=&quot;1&quot;&gt;
    &lt;worksheet&gt;
      ...
    &lt;/worksheet
    &lt;worksheet portrait=&quot;1&quot;&gt;
      ...
    &lt;/worksheet
    &lt;worksheet&gt;
      ...
    &lt;/worksheet
  &lt;/workbook&gt;
    </pre> <p>In that example, the first and third worksheets will be landscape (inheriting it from the workbook node), but the second worksheet will be portrait.</p> </li> <li>AUTOFILTER <p>With these attribute, you can add the autofilter to a worksheet. An autofilter is a way of adding drop down lists to the headers of a 2D range of worksheet data. This is turn allow users to filter the data based on simple criteria so that some data is shown and some is hidden.</p> <p>Example to add an autofilter to a worksheet: <br/> &lt;workbook&gt; <br/> &lt;worksheet autofilter='A1:D11' /&gt; <br/> &lt;worksheet autofilter='0, 0, 10, 3' /&gt; <br/> &lt;/workbook&gt;</p> </li>
</ul> <h2>CHILDREN</h2>
<p>None</p> <h2>EFFECTS</h2>
<p>None</p> <h2>DEPENDENCIES</h2>
<p>None</p> <h2>USAGE</h2>
<pre>  &lt;worksheet name=&quot;My Taxes&quot;&gt;
    ... Children here
  &lt;/worksheet&gt;
</pre>
<p>In the above example, the children will be executed in the context of the &quot;My Taxes&quot; worksheet.</p> <h2>AUTHOR</h2>
<p>Rob Kinyon (rob.kinyon@gmail.com)</p> <h2>SEE ALSO</h2>
<p>ROW, CELL, FORMULA</p>
