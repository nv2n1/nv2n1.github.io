---
title: "arithmetic(6)"
name: "arithmetic"
section: "6"
letter: "a"
url: "/docs/linux/man/6-arithmetic/"
description: "arithmetic – quiz on simple arithmetic"
---

<p><code>arithmetic</code> – quiz on simple arithmetic</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>arithmetic</code></td> <td>[<code>-o</code> <var>+-x/</var>] [<code>-r</code> <var>range</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>arithmetic</code> asks you to solve problems in simple arithmetic. Each question must be answered correctly before going on to the next. After every 20 problems, it prints the score so far and the time taken. You can quit at any time by typing the interrupt or end-of-file character.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-o</code></dt> 
<dd>By default, <code>arithmetic</code> asks questions on addition of numbers from 0 to 10, and corresponding subtraction. By supplying one or more of the characters <var>+-x/</var>, you can ask for problems in addition, subtraction, multiplication, and division, respectively. If you give one of these characters more than once, that kind of problem will be asked correspondingly more often.</dd> 
<dt><code>-r</code></dt> 
<dd>If a <var>range</var> is supplied, <code>arithmetic</code> selects the numbers in its problems in the following way. For addition and multiplication, the numbers to be added or multiplied are between 0 and <var>range</var>, inclusive. For subtraction and division, both the required result and the number to divide by or subtract will be between 0 and <var>range</var>. (Of course, <code>arithmetic</code> will not ask you to divide by 0.) The default</dd> 
<dt>range</dt> 
<dd>is 10.</dd>
</dl>
<p>When you get a problem wrong, <code>arithmetic</code> will remember the numbers involved, and will tend to select those numbers more often than others, in problems of the same sort. Eventually it will forgive and forget.</p>
<p><code>arithmetic</code> cannot be persuaded to tell you the right answer. You must work it out for yourself.</p> <h2>DIAGNOSTICS</h2>
<p>“What?” if you get a question wrong. “Right!” if you get it right. “Please type a number.” if <code>arithmetic</code> doesn't understand what you typed.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-bc/">bc</a>(1), <a href="/docs/linux/man/1-dc/">dc</a>(1)</p>
