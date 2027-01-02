---
title: "Excel::Template::Element::Formula(3)"
name: "excel-template-element-formula"
section: "3"
letter: "e"
url: "/docs/linux/man/3-excel-template-element-formula/"
description: "Excel::Template::Element::Formula – Excel::Template::Element::Formula"
---

<p>Excel::Template::Element::Formula – Excel::Template::Element::Formula</p> <h2>PURPOSE</h2>
<p>To write formulas to the worksheet</p> <h2>NODE NAME</h2>
<p>FORMULA</p> <h2>INHERITANCE</h2>
<p>Excel::Template::Element::Cell</p> <h2>ATTRIBUTES</h2>
<p>All attributes a CELL can have, a FORMULA can have, including the ability to be referenced using the 'ref' attribute.</p> <h2>CHILDREN</h2>
<p>None</p> <h2>EFFECTS</h2>
<p>This will consume one column on the current row.</p> <h2>DEPENDENCIES</h2>
<p>None</p> <h2>USAGE</h2>
<pre>  &lt;formula text=&quot;=(1 + 2)&quot;/&gt;
  &lt;formula&gt;=SUM(A1:A5)&lt;/formula&gt;
  &lt;formula text=&quot;$Param2&quot;/&gt;
  &lt;formula&gt;=(A1 + &lt;var name=&quot;Param&quot;&gt;)&lt;/formula&gt;
</pre>
<p>In the above example, four formulas are written out. The first two have the formula hard-coded. The second two have variables. The third and fourth items have another thing that should be noted. If you have a formula where you want a variable in the middle, you have to use the latter form. Variables within parameters are the entire parameter's value.</p> <h2>AUTHOR</h2>
<p>Rob Kinyon (rob.kinyon@gmail.com)</p> <h2>SEE ALSO</h2>
<p>CELL</p>
