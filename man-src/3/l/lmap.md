---
title: "lmap(3)"
name: "lmap"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lmap/"
description: "lmap – Iterate over all elements in one or more lists and collect results"
---

<p>lmap – Iterate over all elements in one or more lists and collect results</p> <h2>SYNOPSIS</h2>
<p>lmap varname list body lmap varlist1 list1 ?varlist2 list2 ...? body</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>lmap</b> command implements a loop where the loop variable(s) take on values from one or more lists, and the loop returns a list of results collected from each iteration.</p>
<p>In the simplest case there is one loop variable, <i>varname</i>, and one list, <i>list</i>, that is a list of values to assign to <i>varname</i>. The <i>body</i> argument is a Tcl script. For each element of <i>list</i> (in order from first to last), <b>lmap</b> assigns the contents of the element to <i>varname</i> as if the <b>lindex</b> command had been used to extract the element, then calls the Tcl interpreter to execute <i>body</i>. If execution of the body completes normally then the result of the body is appended to an accumulator list. <b>lmap</b> returns the accumulator list.</p>
<p>In the general case there can be more than one value list (e.g., <i>list1</i> and <i>list2</i>), and each value list can be associated with a list of loop variables (e.g., <i>varlist1</i> and <i>varlist2</i>). During each iteration of the loop the variables of each <i>varlist</i> are assigned consecutive values from the corresponding <i>list</i>. Values in each <i>list</i> are used in order from first to last, and each value is used exactly once. The total number of loop iterations is large enough to use up all the values from all the value lists. If a value list does not contain enough elements for each of its loop variables in each iteration, empty values are used for the missing elements.</p>
<p>The <b>break</b> and <b>continue</b> statements may be invoked inside <i>body</i>, with the same effect as in the <b>for</b> and <b>foreach</b> commands. In these cases the body does not complete normally and the result is not appended to the accumulator list.</p> <h2>EXAMPLES</h2>
<p>Zip lists together:</p>
 <pre>set list1 {a b c d}
set list2 {1 2 3 4}
set zipped [<b>lmap</b> a $list1 b $list2 {list $a $b}]
# The value of zipped is &quot;{a 1} {b 2} {c 3} {d 4}&quot;</pre> <p>Filter a list to remove odd values:</p>
 <pre>set values {1 2 3 4 5 6 7 8}
proc isEven {n} {expr {($n % 2) == 0}}
set goodOnes [<b>lmap</b> x $values {expr {
    [isEven $x] ? $x : [continue]
}}]
# The value of goodOnes is &quot;2 4 6 8&quot;</pre> <p>Take a prefix from a list based on the contents of the list:</p>
 <pre>set values {8 7 6 5 4 3 2 1}
proc isGood {counter} {expr {$n &gt; 3}}
set prefix [<b>lmap</b> x $values {expr {
    [isGood $x] ? $x : [break]
}}]
# The value of prefix is &quot;8 7 6 5 4&quot;</pre> <h2>SEE ALSO</h2>
<p>break(3tcl), continue(3tcl), for(3tcl), foreach(3tcl), while(3tcl)</p> <h2>KEYWORDS</h2>
<p>foreach, iteration, list, loop, map</p>
