---
title: "PDF::FromHTML::Template::Container::Conditional(3)"
name: "pdf-fromhtml-template-container-conditional"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-fromhtml-template-container-conditional/"
description: "PDF::FromHTML::Template::Container::Conditional – Conditionally allow children to render"
---

<p>PDF::FromHTML::Template::Container::Conditional – Conditionally allow children to render</p> <h2>NODE NAME</h2>
<p>CONDITIONAL IF (an alias for CONDITIONAL)</p> <h2>INHERITANCE</h2>
<p>PDF::FromHTML::Template::Container</p> <h2>ATTRIBUTES</h2>
<ul> <li>NAME - Required. This is a parameter name, whose value will determine if the conditional passed or fails. If NAME is not specified, the conditional will consider to always fail.</li> <li>OP - defaults to == (numeric equality). If VALUE is specified, this will be how NAME and VALUE are compared. OP can be any of the 6 numeric comparison operators or the 6 string comparison operators.</li> <li>VALUE - if this is specified, OP will be checked. This is a standard attribute, so if you want a parameter, prepend it with '$'.</li> <li>IS - If there is no VALUE attribute, this will be checked. IS can be either 'FALSE' or 'TRUE'. The boolean of NAME will be compared and the conditional will branch appropriately. If NAME has no value, this will fail.</li> <li>NONE - If there is no IS and no VALUE, then an attempt will be made to find the variable defined by NAME. If it exists and is true, the condition will succeed. Otherwise, it will fail.</li>
</ul> <h2>CHILDREN</h2>
<p>None</p> <h2>AFFECTS</h2>
<p>Nothing</p> <h2>DEPENDENCIES</h2>
<p>None</p> <h2>USAGE</h2>
<pre>  &lt;if name=&quot;__PAGE__&quot; OP=&quot;!=&quot; VALUE=&quot;__LAST_PAGE__&quot;&gt;
    ... Children execute if the current page is not the last page ...
  &lt;/if&gt;
  &lt;if name=&quot;Param1&quot; OP=&quot;eq&quot; VALUE=&quot;$Param2&quot;&gt;
    ... Children execute if Param1 is string-wise equals to Param2 ...
  &lt;/if&gt;
</pre> <h2>AUTHOR</h2>
<p>Rob Kinyon (rkinyon@columbus.rr.com)</p>
