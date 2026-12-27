---
title: "foreach(3)"
name: "foreach"
section: "3"
letter: "f"
url: "/docs/linux/man/3-foreach/"
description: "foreach – Iterate over all elements in one or more lists"
---

<p>foreach – Iterate over all elements in one or more lists</p> <h2>SYNOPSIS</h2>
<p>foreach varname list body foreach varlist1 list1 ?varlist2 list2 ...? body</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>foreach</b> command implements a loop where the loop variable(s) take on values from one or more lists. In the simplest case there is one loop variable, <i>varname</i>, and one list, <i>list</i>, that is a list of values to assign to <i>varname</i>. The <i>body</i> argument is a Tcl script. For each element of <i>list</i> (in order from first to last), <b>foreach</b> assigns the contents of the element to <i>varname</i> as if the <b>lindex</b> command had been used to extract the element, then calls the Tcl interpreter to execute <i>body</i>.</p>
<p>In the general case there can be more than one value list (e.g., <i>list1</i> and <i>list2</i>), and each value list can be associated with a list of loop variables (e.g., <i>varlist1</i> and <i>varlist2</i>). During each iteration of the loop the variables of each <i>varlist</i> are assigned consecutive values from the corresponding <i>list</i>. Values in each <i>list</i> are used in order from first to last, and each value is used exactly once. The total number of loop iterations is large enough to use up all the values from all the value lists. If a value list does not contain enough elements for each of its loop variables in each iteration, empty values are used for the missing elements.</p>
<p>The <b>break</b> and <b>continue</b> statements may be invoked inside <i>body</i>, with the same effect as in the <b>for</b> command. <b>Foreach</b> returns an empty string.</p> <h2>EXAMPLES</h2>
<p>This loop prints every value in a list together with the square and cube of the value:</p>
 <pre>set values {1 3 5 7 2 4 6 8}	;# Odd numbers first, for fun!
puts &quot;Value\tSquare\tCube&quot;	;# Neat-looking header
<b>foreach</b> x $values {	;# Now loop and print...
    puts &quot; $x\t [expr {$x**2}]\t [expr {$x**3}]&quot;
}</pre> <p>The following loop uses i and j as loop variables to iterate over pairs of elements of a single list.</p>
 <pre>set x {}
<b>foreach</b> {i j} {a b c d e f} {
    lappend x $j $i
}
# The value of x is &quot;b a d c f e&quot;
# There are 3 iterations of the loop.</pre> <p>The next loop uses i and j to iterate over two lists in parallel.</p>
 <pre>set x {}
<b>foreach</b> i {a b c} j {d e f g} {
    lappend x $i $j
}
# The value of x is &quot;a d b e c f {} g&quot;
# There are 4 iterations of the loop.</pre> <p>The two forms are combined in the following example.</p>
 <pre>set x {}
<b>foreach</b> i {a b c} {j k} {d e f g} {
    lappend x $i $j $k
}
# The value of x is &quot;a d e b f g c {} {}&quot;
# There are 3 iterations of the loop.</pre>  <h2>SEE ALSO</h2>
<p>for(3tcl), while(3tcl), break(3tcl), continue(3tcl)</p>
 <h2>KEYWORDS</h2>
<p>foreach, iteration, list, loop</p>
