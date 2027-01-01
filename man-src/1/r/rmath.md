---
title: "rmath(1)"
name: "rmath"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rmath/"
description: "rmath – a computer algebra system with functions and readline matho - a computer algebra system with functions"
---

<p>rmath – a computer algebra system with functions and readline <br/> matho - a computer algebra system with functions</p>
 <h2>SYNOPSIS</h2>
<pre><code>rmath [ input_files ]
matho [ input_files ]</code></pre><h2>DESCRIPTION</h2>
<p>Mathomatic is a general-purpose computer algebra system (CAS) that can symbolically solve, simplify, combine, and compare algebraic equations, perform standard, complex number, modular, and polynomial arithmetic, etc. It does some calculus and handles all elementary algebra, except logarithms. Plotting expressions with <b>gnuplot</b> is also supported.</p>
<p><b>rmath</b> and <b>matho</b> are shell scripts that allow you to use Mathomatic with input of functions like <b>sin</b><i>(x)</i> and <b>sqrt</b><i>(x)</i> automatically expanded to equivalent algebraic expressions by the <b>m4</b> macro preprocessor. A matching pair of parentheses is required around the parameters for all functions in m4 Mathomatic; m4 requires this. <b>rmath</b> also runs the <b>rlwrap</b> readline wrapper utility if available, to provide readline input editing support similar to that provided by <b><a href="/docs/linux/man/1-mathomatic/">mathomatic</a></b>(1).</p>
<p><b>rmath</b> and <b>matho</b> define and enable named math functions in Mathomatic. Most functions enabled here should be real number, complex number, and symbolically capable. One exception is the <b>abs</b><i>(x)</i> function, which doesn't work with complex numbers, because it is defined in Mathomatic as (((x)^2)^.5).</p>
<p>The following general functions are defined when using <b>rmath</b> or <b>matho:</b> <b>sqrt</b><i>(x),</i> <b>cbrt</b><i>(x),</i> <b>exp</b><i>(x),</i> <b>pow</b><i>(x,y),</i> <b>abs</b><i>(x),</i> <b>sgn</b><i>(x),</i> <b>factorial</b><i>(x),</i> <b>gamma</b><i>(x),</i> <b>floor</b><i>(x),</i> <b>ceil</b><i>(x),</i> <b>int</b><i>(x),</i> and <b>round</b><i>(x).</i></p>
<p>The following standard trigonometric functions are defined: <b>sin</b><i>(x),</i> <b>cos</b><i>(x),</i> <b>tan</b><i>(x),</i> <b>cot</b><i>(x),</i> <b>sec</b><i>(x),</i> and <b>csc</b><i>(x).</i> <b>sinc</b><i>(x)</i> is the normalized sinc function, defined as <b>sin</b><i>(pi*x)</i><b>/(pi*x)</b><i>.</i></p>
<p>The following standard hyperbolic trigonometric functions are defined: <b>sinh</b><i>(x),</i> <b>cosh</b><i>(x),</i> <b>tanh</b><i>(x),</i> <b>coth</b><i>(x),</i> <b>sech</b><i>(x),</i> and <b>csch</b><i>(x).</i></p>
<p>The following universal constants are defined: <i>pi,</i> <i>e,</i> <i>i</i> (the imaginary unit), <i>euler</i> (the Euler-Mascheroni constant), <i>omega,</i> and <i>phi</i> (the golden ratio).</p>
 <h2>GENERAL</h2>
<p>Text files may be specified on the shell command line that will be automatically read in through the m4 preprocessor into Mathomatic. After any files are read in, Mathomatic prompts for input from the console.</p>
<p>Mathomatic is best run from within a terminal emulator. It uses console line input and output for the user interface. First you type in your mathematical equations in standard algebraic notation, then you can solve them by typing in the variable name at the prompt, or perform operations on them with simple English commands. Type &quot;help&quot; or &quot;?&quot; for the help command, &quot;help examples&quot; to get started. If the command name is longer than 4 letters, you only need to type in the first 4 letters. Most commands operate on the current equation by default.</p>
<p>Complete documentation is available in HTML and PDF formats; see the local documentation directory or online at &quot;http://mathomatic.org/math/doc/&quot; for the latest Mathomatic documentation.</p>
 <h2>FILES</h2>
<dl> 
<dt><b>~/.mathomaticrc</b></dt> 
<dd>Optional startup file containing Mathomatic set command options. It should be a text file with one or more set options per line. For example, the line &quot;no color&quot; will make Mathomatic default to non-color mode, which is useful if you aren't using a supported color device.  </dd>
</dl> <h2>AUTHOR</h2>
<p>Mathomatic has been written by George Gesslein II (gesslein@mathomatic.org), with help from the Internet community.</p>
 <h2>REPORTING BUGS</h2>
<p>Please report any bugs to the author or on the Launchpad website: &quot;https://launchpad.net/mathomatic&quot;.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mathomatic/">mathomatic</a></b>(1), <b><a href="/docs/linux/man/1-matho-primes/">matho-primes</a></b>(1), <b><a href="/docs/linux/man/1-primorial/">primorial</a></b>(1), <b><a href="/docs/linux/man/1-matho-mult/">matho-mult</a></b>(1), <b><a href="/docs/linux/man/1-matho-sum/">matho-sum</a></b>(1), <b><a href="/docs/linux/man/1-matho-pascal/">matho-pascal</a></b>(1), <b><a href="/docs/linux/man/1-matho-sumsq/">matho-sumsq</a></b>(1)</p>
