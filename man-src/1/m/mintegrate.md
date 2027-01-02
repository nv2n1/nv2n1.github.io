---
title: "mintegrate(1)"
name: "mintegrate"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mintegrate/"
description: "mintegrate – evaluate average/sum/integral/derivative of 1-d numerical data"
---

<p>mintegrate – evaluate average/sum/integral/derivative of 1-d numerical data</p> <h2>SYNOPSIS</h2>
<pre><code>mintegrate [OPTION]... [FILE]</code></pre><h2>DESCRIPTION</h2>
<p>mintegrate is a program to compute averages, sums, integrals or derivatives of numerical 1-d data in situations where ultimate numerical precision is not needed.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b></dt> 
<dd>compute mean value (arithmetic average) and standard deviation</dd> 
<dt><b>-c</b></dt> 
<dd>compute integral on closed x-data interval; In case that dx is not specified by the '-d' flag, the data are supposed to be from an irregular x-grid, and dx is computed separately for every x-interval. The integral is computed by the trapezoidal rule.</dd> 
<dt><b>-d</b> &lt;float&gt;</dt> 
<dd>compute integral on open x-data interval with the specified dx; Can be used also in combination with '-D' and '-c'.</dd> 
<dt><b>-D</b></dt> 
<dd>compute difference btw. numbers or derivative of the y-data; In the default scenario where x- and y-data column are same, the difference btw. the current and the previous data value will be output. In this case when '-d' is defined as 0, the x-data value will be print out in front of the calculated difference. If x-and the y-column are different and if the x-data resolution is not defined or it is !=0, then the derivative of the y-data is calculated. When the x-data resolution is constant, specify it explicitly by '-d' to achieve a higher numerical precision by a 'leapfrog' algorithm.</dd> 
<dt><b>-x</b> &lt;int&gt;</dt> 
<dd>x-data column (default is 1). If 0, the x-range is an index;</dd> 
<dt><b>-y</b> &lt;int&gt;</dt> 
<dd>y-data column, where y=f(x) (default is 1)</dd> 
<dt><b>-r</b> x_0:x_1</dt> 
<dd>x-data range to consider</dd> 
<dt><b>-s</b></dt> 
<dd>print out accumulated y_i sums: x_i versus accumulated f(x_i); In the case of a closed integral you have to specify also the x-data resolution dx (see '-d' above).</dd> 
<dt><b>-S</b></dt> 
<dd>compute the accumulated y_i-sums and add it to the output</dd> 
<dt><b>-p</b> &lt;str&gt;</dt> 
<dd>print format of the result (&quot;%.10g&quot; is default)</dd> 
<dt><b>-t</b> &lt;str&gt;</dt> 
<dd>output text in front of the result (invalid with '-s' or '-S'); A blank can be printed by using a double underscore character</dd> 
<dt><b>-F</b> &lt;str&gt;</dt> 
<dd>sets the field separator (default is a single space character) '__'.</dd> 
<dt><b>-T</b></dt> 
<dd>run a self-test that the program is working correctly</dd> 
<dt><b>-V</b></dt> 
<dd>print version number</dd> 
<dt><b>--version</b></dt> 
<dd>output version and license message</dd> 
<dt><b>--help</b>|-H</dt> 
<dd>display help</dd> 
<dt><b>-h</b></dt> 
<dd>display short help (options summary)</dd>
</dl>
<p>If none of the options '-a', '-D', '-d', or '-c' is used, then the sum of the provided data will be computed. Empty lines or lines starting with '#' are skipped.</p>
<p>This program is perfectly suitable as a basic tool for initial data analysis and will meet the expected accuracy of a numerical solution for the most demanding computer users and professionals. Yet be aware that, although the computations are carried with double floating precision, the computational techniques used for evaluating an integral or a standard deviation are analytically low-order approximations, and thus not intended to be used for numerical computations in engineering or mathematical sciences for cases where an ultimate numerical precision is a must. For deeper understanding of the topic see http://en.wikipedia.org/wiki/Numerical_analysis.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 1997, 2001, 2006-2007, 2009, 2011-2014 Dimitar Ivanov</p>
<p>License: GNU GPL version 3 or later &lt;http://gnu.org/licenses/gpl.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
