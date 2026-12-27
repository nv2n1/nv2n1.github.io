---
title: "unset(3)"
name: "unset"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unset/"
description: "unset – Delete variables"
---

<p>unset – Delete variables</p> <h2>SYNOPSIS</h2>
<p>unset ?-nocomplain? ?--? ?name name name ...?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This command removes one or more variables. Each <i>name</i> is a variable name, specified in any of the ways acceptable to the <b>set</b> command. If a <i>name</i> refers to an element of an array then that element is removed without affecting the rest of the array. If a <i>name</i> consists of an array name with no parenthesized index, then the entire array is deleted. The <b>unset</b> command returns an empty string as result. If <b>-nocomplain</b> is specified as the first argument, any possible errors are suppressed. The option may not be abbreviated, in order to disambiguate it from possible variable names. The option <b>--</b> indicates the end of the options, and should be used if you wish to remove a variable with the same name as any of the options. If an error occurs during variable deletion, any variables after the named one causing the error are not deleted. An error can occur when the named variable does not exist, or the name refers to an array element but the variable is a scalar, or the name refers to a variable in a non-existent namespace.</p> <h2>EXAMPLE</h2>
<p>Create an array containing a mapping from some numbers to their squares and remove the array elements for non-prime numbers:</p>
 <pre>array set squares {
    1 1    6 36
    2 4    7 49
    3 9    8 64
    4 16   9 81
    5 25  10 100
}
puts &quot;The squares are:&quot;
parray squares
<b>unset</b> squares(1) squares(4) squares(6)
<b>unset</b> squares(8) squares(9) squares(10)
puts &quot;The prime squares are:&quot;
parray squares</pre> <h2>SEE ALSO</h2>
<p>set(3tcl), trace(3tcl), upvar(3tcl)</p> <h2>KEYWORDS</h2>
<p>remove, variable</p>
