---
title: "Data::FormValidator::ConstraintsFactory(3)"
name: "data-formvalidator-constraintsfactory"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-formvalidator-constraintsfactory/"
description: "Data::FormValidator::ConstraintsFactory – Module to create constraints for HTML::FormValidator."
---

<p>Data::FormValidator::ConstraintsFactory – Module to create constraints for HTML::FormValidator.</p> <h2>DESCRIPTION</h2>
<p>This module contains functions to help generate complex constraints.</p>
<p>If you are writing new code, take a look at Data::FormValidator::Constraints::MethodsFactory instead. It's a modern alternative to what's here, offering improved names and syntax.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Data::FormValidator::ConstraintsFactory qw( :set :bool );
    constraints =&gt; {
    param1 =&gt; make_or_constraint(
            make_num_set_constraint( -1, ( 1 .. 10 ) ),
            make_set_constraint( 1, ( 20 .. 30 ) ),
          ),
    province =&gt; make_word_set_constraint( 1, "AB QC ON TN NU" ),
    bid  =&gt; make_range_constraint( 1, 1, 10 ),
    }</code></pre><h2>BOOLEAN CONSTRAINTS</h2>
<p>Those constraints are available by using the &quot;:bool&quot; tag.</p> <h3>make_not_constraint( $c1 )</h3>
<p>This will create a constraint that will return the negation of the result of constraint $c1.</p> <h3>make_or_constraint( @constraints )</h3>
<p>This will create a constraint that will return the result of the first constraint that return an non false result.</p> <h3>make_and_constraint( @constraints )</h3>
<p>This will create a constraint that will return the result of the first constraint that return an non false result only if all constraints returns a non-false results.</p> <h2>SET CONSTRAINTS</h2>
<p>Those constraints are available by using the &quot;:set&quot; tag.</p> <h3>make_set_constraint( $res, @elements )</h3>
<p>This will create a constraint that will return $res if the value is one of the @elements set, or the negation of $res otherwise.</p>
<p>The &quot;eq&quot; operator is used for comparison.</p> <h3>make_num_set_constraint( $res, @elements )</h3>
<p>This will create a constraint that will return $res if the value is one of the @elements set, or the negation of $res otherwise.</p>
<p>The &quot;==&quot; operator is used for comparison.</p> <h3>make_word_set_constraint( $res, $set )</h3>
<p>This will create a constraint that will return $res if the value is a word in $set, or the negation of $res otherwise.</p> <h3>make_cmp_set_constraint( $res, $cmp, @elements )</h3>
<p>This will create a constraint that will return $res if the value is one of the @elements set, or the negation of $res otherwise.</p>
<p>$cmp is a function which takes two argument and should return true or false depending if the two elements are equal.</p> <h2>NUMERICAL LOGICAL CONSTRAINTS</h2>
<p>Those constraints are available by using the &quot;:num&quot; tag.</p> <h3>make_clamp_constraint( $res, $low, $high )</h3>
<p>This will create a constraint that will return $res if the value is between $low and $high bounds included or its negation otherwise.</p> <h3>make_lt_constraint( $res, $bound )</h3>
<p>This will create a constraint that will return $res if the value is lower than $bound, or the negation of $res otherwise.</p> <h3>make_le_constraint( $res, $bound )</h3>
<p>This will create a constraint that will return $res if the value is lower or equal than $bound, or the negation of $res otherwise.</p> <h3>make_gt_constraint( $res, $bound )</h3>
<p>This will create a constraint that will return $res if the value is greater than $bound, or the negation of $res otherwise.</p> <h3>make_ge_constraint( $res, $bound )</h3>
<p>This will create a constraint that will return $res if the value is greater or equal than $bound, or the negation of $res otherwise.</p> <h2>OTHER CONSTRAINTS</h2> <h3>make_length_constraint($max_length)</h3>
<p>This will create a constraint that will return true if the value has a length of less than or equal to $max_length</p> <h2>SEE ALSO</h2>
<p><b>Data::FormValidator</b>(3)</p> <h2>AUTHOR</h2>
<p>Author: Francis J. Lacoste &lt;francis.lacoste@iNsu.COM&gt; Maintainer: Mark Stosberg &lt;mark@summersault.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2000 iNsu Innovations Inc. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms as perl itself.</p>
