---
title: "Excel::Template::Iterator(3)"
name: "excel-template-iterator"
section: "3"
letter: "e"
url: "/docs/linux/man/3-excel-template-iterator/"
description: "Excel::Template::Iterator – Excel::Template::Iterator"
---

<p>Excel::Template::Iterator – Excel::Template::Iterator</p> <h2>PURPOSE</h2>
<p>This is meant for internal use only. Documentation is provided for subclassing.</p> <h2>NODE NAME</h2>
<p>None</p> <h2>INHERITANCE</h2>
<p>None</p> <h2>ATTRIBUTES</h2>
<p>None</p> <h2>CHILDREN</h2>
<p>None</p> <h2>AFFECTS</h2>
<p>This is a helper class for LOOP</p> <h2>DEPENDENCIES</h2>
<p>None</p> <h2>METHODS</h2> <h3>can_continue</h3>
<p>Determines if the iterator can continue.</p>
<p>Currently, this wraps <b>more_params()</b>, but there other possible situations, such as the page ending.</p> <h3>more_params</h3>
<p>Determines if the iterator for the loop has more parameters that it can consume</p> <h3>next</h3>
<p>Go to the next iteration of the loop</p> <h2>AUTHOR</h2>
<p>Rob Kinyon (rob.kinyon@gmail.com)</p> <h2>SEE ALSO</h2>
<p>LOOP</p>
