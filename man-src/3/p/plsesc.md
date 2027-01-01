---
title: "plsesc(3)"
name: "plsesc"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plsesc/"
description: "plsesc – Set the escape character for text strings"
---

<p><b>plsesc</b> - Set the escape character for text strings</p> <h2>SYNOPSIS</h2>
<pre><code>plsesc(esc)</code></pre><h2>DESCRIPTION</h2>
<p>Set the escape character for text strings. From C (in contrast to Fortran, see <b>plsescfortran</b>(3plplot)) you pass <i>esc</i> as a character. Only selected characters are allowed to prevent the user from shooting himself in the foot (For example, a  isn't allowed since it conflicts with C's use of backslash as a character escape). Here are the allowed escape characters and their corresponding decimal ASCII values: !, ASCII 33 #, ASCII 35 $, ASCII 36 %, ASCII 37 &amp;, ASCII 38 *, ASCII 42 @, ASCII 64 ^, ASCII 94 ~, ASCII 126</p>

<p>Redacted form: General: <b>plsesc(esc)</b></p>

<p>This function is used in example 29.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>esc</i> (char, input)</dt> 
<dd>Escape character.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
