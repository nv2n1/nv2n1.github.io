---
title: "numgrep(1)"
name: "numgrep"
section: "1"
letter: "n"
url: "/docs/linux/man/1-numgrep/"
description: "numgrep – This program is the numeric equivilent of the grep utility."
---

<p>numgrep – This program is the numeric equivilent of the grep utility.</p> <h2>SYNOPSIS</h2>
<p>numgrep [-dhlV] &lt;FILE&gt;</p><pre><code>| numgrep [-dhlV] (Input on STDIN from pipeline.)
numgrep [-dhlV] (Input on STDIN. Use Ctrl-D to stop.)</code></pre><h2>DESCRIPTION</h2>
<p><b>numgrep</b> searches for different occurrences of numbers through the use of numeric expressions.</p> <h2>OPTIONS</h2>
<pre>    -l  Print the matching numbers out one per line
        instead of printing the entire line they are on.
    -h  Help: You're looking at it.
    -V  Increase verbosity.
    -d  Debug mode.  For developers
</pre> <h2>EXPRESSIONS</h2>
<p><b>numgrep</b> uses a special numeric expression matching system. Basically, it searches for ranges, factors and sequences of numbers. Here is a list of the syntax characters and some sample expressions that will get you going:</p>

<pre>    /&lt;expression&gt;/
         Put your expression or set of expressions between these
         two forward slashes.
    ..   Range expression.  A number must be used on the left
         and/or right of this expression to specify that numbers
         between, greater than or less than the numbers specified
         should be matched.
    ,    Expression separator.  The comma separates one complete
         expression from another in a set enclosed by //.
    m&lt;n&gt; Multiples of &lt;n&gt;.  This operator, followed by a number
          &lt;n&gt; will match any number &lt;x&gt; that is an integer
          multiple of &lt;n&gt;.  Meaning that &lt;x&gt; = &lt;n&gt; times &lt;y&gt;,
          where &lt;y&gt; is any integer.
    f&lt;n&gt; Factors of &lt;n&gt;.  This operator, followed by a number &lt;n&gt;
         will match any number &lt;x&gt; that is an integer factor of
         &lt;n&gt;.  Meaning that &lt;x&gt; = &lt;n&gt; divided by &lt;y&gt;, where &lt;y&gt;
         is any integer.
</pre>
<p><b> NOTE:</b> Checking for factors and multiples is very fast because it <br/> is checked by doing a single modulus operation on two numbers.</p>
<p><b>Examples:</b></p>

<pre>    /2..10/  Match any number between 2 and 10.
    /2..10,20..30/  Match any number between 2 and 10 or between 20 and 30.
    /56,34,512,45,67/  Match any of the numbers 56, 34, 512, 45 or 67.
    /m3/  Match any integer that is a multiple of 3.
    /f1024/  Match any integer that is a factor of 1024.
    $ numrange -N /1..1000/ | numgrep /f1024/
    1
    2
    4
    8
    16
    32
    64
    128
    256
    512
    $
</pre> <h2>BUGS</h2>
<p><b>numgrep</b> can't handle certain situations properly. Such as if it encounters a number with leading zeros, it will treat it as an octal number and thus might not match the way you would expect.</p>
<p><b>numgrep</b> does not yet allow you to mix numbers and text in the matching expression. So you can not do something like 'numgrep /port=0..1023/ firewall.log'. But this will be changed in the future.</p> <h2>SEE ALSO</h2>
<p><b>numaverage</b>(1), <b>numbound</b>(1), <b>numinterval</b>(1), <b>numnormalize</b>(1), <b>numprocess</b>(1), <b>numsum</b>(1), <b>numrandom</b>(1), <b>numrange</b>(1), <b>numround</b>(1)</p> <h2>COPYRIGHT</h2>
<p>numgrep is part of the num-utils package, which is copyrighted by Suso Banderas and released under the GPL license. Please read the COPYING and LICENSE files that came with the num-utils package</p>

<pre>  Developers can read the GOALS file and contact me about providing
submitions or help for the project.
</pre> <h2>BUGS</h2>
<pre> numgrep will round decimal numbers with more than 15 digits of accuracy.  This is
mostly due to limit's in the way programming languages deal directly with numbers.
</pre> <h2>MORE INFO</h2>
<p>More info on numgrep can be found at:</p>
<dl> 
<dt><b>http://suso.suso.org/xulu/Num-utils</b></dt> 

</dl>
