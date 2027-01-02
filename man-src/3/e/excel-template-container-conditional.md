---
title: "Excel::Template::Container::Conditional(3)"
name: "excel-template-container-conditional"
section: "3"
letter: "e"
url: "/docs/linux/man/3-excel-template-container-conditional/"
description: "Excel::Template::Container::Conditional – Excel::Template::Container::Conditional"
---

<p>Excel::Template::Container::Conditional – Excel::Template::Container::Conditional</p> <h2>PURPOSE</h2>
<p>To provide conditional execution of children nodes</p> <h2>NODE NAME</h2>
<p>IF</p> <h2>INHERITANCE</h2>
<p>CONTAINER</p> <h2>ATTRIBUTES</h2>
<ul> <li>NAME <p>This is the name of the parameter to test. It is resolved like any other parameter name. (q.v. VAR for more info.)</p> </li> <li>VALUE <p>If VALUE is set, then a comparison operation is done. The value of NAME is compared to VALUE using the value of OP.</p> </li> <li>OP <p>If VALUE is set, then this is checked. If it isn't present, then '==' (numeric equality) is assumed. OP must be one of Perl the numeric comparison operators or the string comparison operators. All 6 of each kind is supported.</p> <p><b>Note</b>: If you want to use &lt; or &lt;=, you must instead use &amp;lt; or &amp;lt;=. This is to make sure it will parse with XML::Parser. You should not need to use &amp;gt; or &amp;gt;= instead of &gt; and &gt;=, respectively.</p> </li> <li>IS <p>If VALUE is not set, then IS is checked. IS is allowed to be either &quot;TRUE&quot; or &quot;FALSE&quot;. The boolean value of NAME is checked against IS.</p> </li>
</ul> <h2>CHILDREN</h2>
<p>None</p> <h2>EFFECTS</h2>
<p>None</p> <h2>DEPENDENCIES</h2>
<p>None</p> <h2>USAGE</h2>
<pre>  &lt;if name=&quot;__ODD__&quot; is=&quot;false&quot;&gt;
    ... Children here
  &lt;/if&gt;
</pre>
<p>In the above example, the children will be executed if the value of __ODD__ (which is set by the LOOP node) is false. So, for all even iterations.</p> <h2>AUTHOR</h2>
<p>Rob Kinyon (rob.kinyon@gmail.com)</p> <h2>SEE ALSO</h2>
<p>LOOP, VAR</p>
