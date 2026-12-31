---

title: "dc(1)"
name: "dc"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dc/"
description: "dc – desk calculator"
---

<p>dc – desk calculator</p> <h2>SYNOPSIS</h2>
<pre><code>dc [ file ]</code></pre><h2>DESCRIPTION</h2>
<p><i>Dc</i> is an arbitrary precision desk calculator. Ordinarily it operates on decimal integers, but one may specify an input base, output base, and a number of fractional digits to be maintained. The overall structure of <i>dc</i> is a stacking (reverse Polish) calculator. If an argument is given, input is taken from that file until its end, then from the standard input. The following constructions are recognized:</p>
<dl> 
<dt>number</dt> 
<dd>The value of the number is pushed on the stack. A number is an unbroken string of the digits <b>0-9A-F</b> or <b>0-9a-f</b>. A hexadecimal number beginning with a lower case letter must be preceded by a zero to distinguish it from the command associated with the letter. It may be preceded by an underscore <b>_</b> to input a negative number. Numbers may contain decimal points.</dd> 
<dt>+ - / * % ^</dt> 
<dd>Add subtract multiply divide remainder or exponentiate the top two values on the stack. The two entries are popped off the stack; the result is pushed on the stack in their place. Any fractional part of an exponent is ignored.</dd> 
<dt><b>s</b><i>x</i></dt> 
<dd></dd> 
<dt><b>S</b><i>x</i></dt> 
<dd>Pop the top of the stack and store into a register named <i>x</i>, where <i>x</i> may be any character. Under operation <b>S</b> register <i>x</i> is treated as a stack and the value is pushed on it.</dd> 
<dt><b>l</b><i>x</i></dt> 
<dd></dd> 
<dt><b>L</b><i>x</i></dt> 
<dd>Push the value in register <i>x</i> onto the stack. The register <i>x</i> is not altered. All registers start with zero value. Under operation <b>L</b> register <i>x</i> is treated as a stack and its top value is popped onto the main stack.</dd> 
<dt><b>d</b></dt> 
<dd>Duplicate the top value on the stack.</dd> 
<dt><b>p</b></dt> 
<dd>Print the top value on the stack. The top value remains unchanged. <b>P</b> interprets the top of the stack as an text string, removes it, and prints it.</dd> 
<dt><b>f</b></dt> 
<dd>Print the values on the stack.</dd> 
<dt><b>q</b></dt> 
<dd></dd> 
<dt><b>Q</b></dt> 
<dd>Exit the program. If executing a string, the recursion level is popped by two. Under operation <b>Q</b> the top value on the stack is popped and the string execution level is popped by that value.</dd> 
<dt><b>x</b></dt> 
<dd>Treat the top element of the stack as a character string and execute it as a string of <i>dc</i> commands.</dd> 
<dt><b>X</b></dt> 
<dd>Replace the number on the top of the stack with its scale factor.</dd> 
<dt><b>[ ... ]</b></dt> 
<dd>Put the bracketed text string on the top of the stack.</dd> 
<dt><b>&lt;</b><i>x</i></dt> 
 
<dt><b>&gt;</b><i>x</i></dt> 
 
<dt><b>=</b><i>x</i></dt> 
<dd>Pop and compare the top two elements of the stack. Register <i>x</i> is executed if they obey the stated relation.</dd> 
<dt><b>v</b></dt> 
<dd>Replace the top element on the stack by its square root. Any existing fractional part of the argument is taken into account, but otherwise the scale factor is ignored.</dd> 
<dt><b>!</b></dt> 
<dd>Interpret the rest of the line as a shell command.</dd> 
<dt><b>c</b></dt> 
<dd>Clear the stack.</dd> 
<dt><b>i</b></dt> 
<dd>The top value on the stack is popped and used as the number base for further input.</dd> 
<dt><b>I</b></dt> 
<dd>Push the input base on the top of the stack.</dd> 
<dt><b>o</b></dt> 
<dd>The top value on the stack is popped and used as the number base for further output. In bases larger than 10, each `digit' prints as a group of decimal digits.</dd> 
<dt><b>O</b></dt> 
<dd>Push the output base on the top of the stack.</dd> 
<dt><b>k</b></dt> 
<dd>Pop the top of the stack, and use that value as a non-negative scale factor: the appropriate number of places are printed on output, and maintained during multiplication, division, and exponentiation. The interaction of scale factor, input base, and output base will be reasonable if all are changed together.</dd> 
<dt><b>z</b></dt> 
<dd>Push the stack level onto the stack.</dd> 
<dt><b>Z</b></dt> 
<dd>Replace the number on the top of the stack with its length.</dd> 
<dt><b>?</b></dt> 
<dd>A line of input is taken from the input source (usually the terminal) and executed.</dd> 
<dt><b>; :</b></dt> 
<dd>Used by <i>bc</i> for array operations.</dd>
</dl>
<p>The scale factor set by <b>k</b> determines how many digits are kept to the right of the decimal point. If <i>s</i> is the current scale factor, <i>sa</i> is the scale of the first operand, <i>sb</i> is the scale of the second, and <i>b</i> is the (integer) second operand, results are truncated to the following scales.</p>
<dl> 
 
<dd> <pre>+,-	max(<i>sa,sb</i>)
*	min(<i>sa</i>+<i>sb </i>, max(<i>s,sa,sb</i>))
/<i>	s</i>
<i>%</i>	so that dividend = divisor*quotient + remainder; remainder has sign of dividend
^	min(<i>sa</i>×|<i>b</i>|, max(<i>s,sa</i>))
v	max(<i>s,sa</i>)</pre> </dd>
</dl> <h2>EXAMPLES</h2>
<p>Print the first ten values of <i>n</i>!</p>
<dl> 
 
<dd> <pre>[la1+dsa*pla10&gt;y]sy
0sa1
lyx
    </pre> </dd>
</dl> <h2>SOURCE</h2>
<p><b>/src/cmd/dc.c</b></p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-bc/">bc</a></i>(1), <i>hoc</i>(1)</p> <h2>DIAGNOSTICS</h2>
<p><i>x</i> where <i>x</i> is an octal number: an internal error. <br/> `Out of headers' for too many numbers being kept around. <br/> `Nesting depth' for too many levels of nested execution.</p> <h2>BUGS</h2>
<p>When the input base exceeds 16, there is no notation for digits greater than <b>F</b>.</p>
<p>Past its time.</p>
