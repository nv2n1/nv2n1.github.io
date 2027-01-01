---
title: "symdiff(3)"
name: "symdiff"
section: "3"
letter: "s"
url: "/docs/linux/man/3-symdiff/"
description: "math::calculus::symdiff – Symbolic differentiation for Tcl"
---

<p>math::calculus::symdiff – Symbolic differentiation for Tcl</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require grammar::aycock 1.0</p><p>package require math::calculus::symdiff 1.0.2</p><p>math::calculus::symdiff::symdiff expression variable</p><p>math::calculus::jacobian variableDict</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>math::calculus::symdiff</b> package provides a symbolic differentiation facility for Tcl math expressions. It is useful for providing derivatives to packages that either require the Jacobian of a set of functions or else are more efficient or stable when the Jacobian is provided.</p> <h2>PROCEDURES</h2>
<p>The <b>math::calculus::symdiff</b> package exports the two procedures:</p>
<dl> 
<dt><b>math::calculus::symdiff::symdiff</b> <i>expression</i> <i>variable</i></dt> 
<dd>Differentiates the given <i>expression</i> with respect to the specified <i>variable</i>. (See <b>Expressions</b> below for a discussion of the subset of Tcl math expressions that are acceptable to <b>math::calculus::symdiff</b>.) The result is a Tcl expression that evaluates the derivative. Returns an error if <i>expression</i> is not a well-formed expression or is not differentiable.</dd> 
<dt><b>math::calculus::jacobian</b> <i>variableDict</i></dt> 
<dd>Computes the Jacobian of a system of equations. The system is given by the dictionary <i>variableDict</i>, whose keys are the names of variables in the system, and whose values are Tcl expressions giving the values of those variables. (See <b>Expressions</b> below for a discussion of the subset of Tcl math expressions that are acceptable to <b>math::calculus::symdiff</b>. The result is a list of lists: the i'th element of the j'th sublist is the partial derivative of the i'th variable with respect to the j'th variable. Returns an error if any of the expressions cannot be differentiated, or if <i>variableDict</i> is not a well-formed dictionary.</dd>
</dl> <h2>EXPRESSIONS</h2>
<p>The <b>math::calculus::symdiff</b> package accepts only a small subset of the expressions that are acceptable to Tcl commands such as <b>expr</b> or <b>if</b>. Specifically, the only constructs accepted are:</p>
<ul> <li>Floating-point constants such as <b>5</b> or <b>3.14159e+00</b>.</li> <li>References to Tcl variable using $-substitution. The variable names must consist of alphanumerics and underscores: the <b>${...}</b> notation is not accepted.</li> <li>Parentheses.</li> <li>The <b>+</b>, <b>-</b>, <b>*</b>, <b>/</b>. and <b>**</b> operators.</li> <li>Calls to the functions <b>acos</b>, <b>asin</b>, <b>atan</b>, <b>atan2</b>, <b>cos</b>, <b>cosh</b>, <b>exp</b>, <b>hypot</b>, <b>log</b>, <b>log10</b>, <b>pow</b>, <b>sin</b>, <b>sinh</b>. <b>sqrt</b>, <b>tan</b>, and <b>tanh</b>.</li>
</ul>
<p>Command substitution, backslash substitution, and argument expansion are not accepted.</p> <h2>EXAMPLES</h2> <pre>math::calculus::symdiff::symdiff {($a*$x+$b)*($c*$x+$d)} x
==&gt; (($c * (($a * $x) + $b)) + ($a * (($c * $x) + $d)))
math::calculus::symdiff::jacobian {x {$a * $x + $b * $y}
                         y {$c * $x + $d * $y}}
==&gt; {{$a} {$b}} {{$c} {$d}}
</pre> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>math :: calculus</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>SEE ALSO</h2>
<p>math::calculus, math::interpolate</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2010 by Kevin B. Kenny &lt;kennykb@acm.org&gt;
Redistribution permitted under the terms of the Open Publication License &lt;http://www.opencontent.org/openpub/&gt;
</pre>
