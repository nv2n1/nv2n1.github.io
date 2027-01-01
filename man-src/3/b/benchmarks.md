---
title: "benchmarks(3)"
name: "benchmarks"
section: "3"
letter: "b"
url: "/docs/linux/man/3-benchmarks/"
description: "benchmarks – Benchmarks"
---

<p>benchmarks – Benchmarks</p>
<p>The results below can only give a rough estimate of the resources necessary for using certain library functions. There is a number of factors which can both increase or reduce the effort required:</p>

<dl> 
<dt>•</dt> 
<dd>Expenses for preparation of operands and their stack are not considered.</dd>
</dl>

<dl> 
<dt>•</dt> 
<dd>In the table, the size includes all additional functions (for example, function to multiply two integers) but they are only linked from the library.</dd>
</dl>

<dl> 
<dt>•</dt> 
<dd>Expenses of time of performance of some functions essentially depend on parameters of a call, for example, <b>qsort()</b> is recursive, and <b>sprintf()</b> receives parameters in a stack.</dd>
</dl>

<dl> 
<dt>•</dt> 
<dd>Different versions of the compiler can give a significant difference in code size and execution time. For example, the <b>dtostre()</b> function, compiled with avr-gcc 3.4.6, requires 930 bytes. After transition to avr-gcc 4.2.3, the size become 1088 bytes.</dd>
</dl> <h2>A few of libc functions.</h2>
<p>Avr-gcc version is 4.7.1</p>

<p>The size of function is given in view of all picked up functions. By default AVR-LibC is compiled with -mcall-prologues option. In brackets the size without taking into account modules of a prologue and an epilogue is resulted. Both of the size can coincide, if function does not cause a prologue/epilogue.</p>

<p> <br/> <b>Function</b><b>Units</b><b>Avr2</b><b>Avr25</b><b>Avr4</b>atoi (&quot;12345&quot;)Flash bytes <br/> Stack bytes <br/> MCU clocks82 (82) <br/> 2 <br/> 15578 (78) <br/> 2 <br/> 14974 (74) <br/> 2 <br/> 149atol (&quot;12345&quot;)Flash bytes <br/> Stack bytes <br/> MCU clocks122 (122) <br/> 2 <br/> 221118 (118) <br/> 2 <br/> 219118 (118) <br/> 2 <br/> 219dtostre (1.2345, s, 6, 0)Flash bytes <br/> Stack bytes <br/> MCU clocks1116 (1004) <br/> 17 <br/> 12471048 (938) <br/> 17 <br/> 11051048 (938) <br/> 17 <br/> 1105dtostrf (1.2345, 15, 6, s)Flash bytes <br/> Stack bytes <br/> MCU clocks1616 (1616) <br/> 38 <br/> 16341508 (1508) <br/> 38 <br/> 14621508 (1508) <br/> 38 <br/> 1462itoa (12345, s, 10)Flash bytes <br/> Stack bytes <br/> MCU clocks110 (110) <br/> 2 <br/> 879102 (102) <br/> 2 <br/> 875102 (102) <br/> 2 <br/> 875ltoa (12345L, s, 10)Flash bytes <br/> Stack bytes <br/> MCU clocks134 (134) <br/> 2 <br/> 1597126 (126) <br/> 2 <br/> 1593126 (126) <br/> 2 <br/> 1593malloc (1)Flash bytes <br/> Stack bytes <br/> MCU clocks768 (712) <br/> 6 <br/> 215714 (660) <br/> 6 <br/> 201714 (660) <br/> 6 <br/> 201realloc ((void *)0, 1)Flash bytes <br/> Stack bytes <br/> MCU clocks1284 (1172) <br/> 18 <br/> 3051174 (1064) <br/> 18 <br/> 2861174 (1064) <br/> 18 <br/> 286qsort (s, sizeof(s), 1, cmp)Flash bytes <br/> Stack bytes <br/> MCU clocks1252 (1140) <br/> 42 <br/> 219961022 (912) <br/> 42 <br/> 199051028 (918) <br/> 42 <br/> 17541sprintf_min (s, &quot;%d&quot;, 12345)Flash bytes <br/> Stack bytes <br/> MCU clocks1224 (1112) <br/> 53 <br/> 18411092 (982) <br/> 53 <br/> 16941088 (978) <br/> 53 <br/> 1689sprintf (s, &quot;%d&quot;, 12345)Flash bytes <br/> Stack bytes <br/> MCU clocks1614 (1502) <br/> 58 <br/> 16471476 (1366) <br/> 58 <br/> 15521454 (1344) <br/> 58 <br/> 1547sprintf_flt (s, &quot;%e&quot;, 1.2345)Flash bytes <br/> Stack bytes <br/> MCU clocks3228 (3116) <br/> 67 <br/> 25732990 (2880) <br/> 67 <br/> 23112968 (2858) <br/> 67 <br/> 2311sscanf_min (&quot;12345&quot;, &quot;%d&quot;, &amp;i)Flash bytes <br/> Stack bytes <br/> MCU clocks1532 (1420) <br/> 55 <br/> 16071328 (1218) <br/> 55 <br/> 14461328 (1218) <br/> 55 <br/> 1446sscanf (&quot;12345&quot;, &quot;%d&quot;, &amp;i)Flash bytes <br/> Stack bytes <br/> MCU clocks2008 (1896) <br/> 55 <br/> 16101748 (1638) <br/> 55 <br/> 14491748 (1638) <br/> 55 <br/> 1449sscanf (&quot;point,color&quot;, &quot;%[a-z]&quot;, s)Flash bytes <br/> Stack bytes <br/> MCU clocks2008 (1896) <br/> 86 <br/> 30671748 (1638) <br/> 86 <br/> 28061748 (1638) <br/> 86 <br/> 2806sscanf_flt (&quot;1.2345&quot;, &quot;%e&quot;, &amp;x)Flash bytes <br/> Stack bytes <br/> MCU clocks3464 (3352) <br/> 71 <br/> 24973086 (2976) <br/> 71 <br/> 22813070 (2960) <br/> 71 <br/> 2078strtod (&quot;1.2345&quot;, &amp;p)Flash bytes <br/> Stack bytes <br/> MCU clocks1632 (1520) <br/> 20 <br/> 12351536 (1426) <br/> 20 <br/> 11771480 (1480) <br/> 21 <br/> 1124strtol (&quot;12345&quot;, &amp;p, 0)Flash bytes <br/> Stack bytes <br/> MCU clocks918 (806) <br/> 22 <br/> 956834 (724) <br/> 22 <br/> 891792 (792) <br/> 28 <br/> 794</p> <h2>Math functions.</h2>
<p>The table contains the number of MCU clocks to calculate a function with a given argument(s). The main reason of a big difference between Avr2 and Avr4 is a hardware multiplication.</p>

<p><b>Function</b><b>Avr2</b><b>Avr4</b>__addsf3 (1.234, 5.678)113108__mulsf3 (1.234, 5.678)375138__divsf3 (1.234, 5.678)466465acos (0.54321)44112455asin (0.54321)45172556atan (0.54321)47102271atan2 (1.234, 5.678)52702857cbrt (1.2345)26842555ceil (1.2345)177177cos (1.2345)33871671cosh (1.2345)49222979exp (1.2345)47082765fdim (5.678, 1.234)111111floor (1.2345)180180fmax (1.234, 5.678)3937fmin (1.234, 5.678)3535fmod (5.678, 1.234)131131frexp (1.2345, 0)4241hypot (1.234, 5.678)1341866ldexp (1.2345, 6)4242log (1.2345)41422134log10 (1.2345)44982260modf (1.2345, 0)433429pow (1.234, 5.678)92935047round (1.2345)150150sin (1.2345)33531653sinh (1.2345)49463003sqrt (1.2345)494492tan (1.2345)43812426tanh (1.2345)51263173trunc (1.2345)178178</p>
