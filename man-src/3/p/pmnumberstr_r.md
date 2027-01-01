---
title: "pmNumberStr_r(3)"
name: "pmnumberstr_r"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmnumberstr_r/"
description: "pmNumberStr, pmNumberStr_r – fixed width output format for numbers"
---

<p><b>pmNumberStr</b>, <b>pmNumberStr_r</b> - fixed width output format for numbers</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b></p>
<p>const char *pmNumberStr(double <i>value</i>); <br/> char *pmNumberStr_r(double <i>value</i>, char *<i>buf</i>, int <i>buflen</i>);</p>
<p>cc ... -lpcp</p> <h2>DESCRIPTION</h2>
<p><b>pmNumberStr</b> returns the address of a 8-byte buffer that holds a null-byte terminated representation of <i>value</i> suitable for output with fixed width fields. The <b>pmNumberStr_r</b> function does the same, but stores the result in a user-supplied buffer <i>buf</i> of length <i>buflen</i>, which should have room for at least 8 bytes.</p>
<p>The value is scaled using multipliers in powers of ``one thousand'' (the decimal ``kilo'') and has a bias that provides greater precision for positive numbers as opposed to negative numbers.</p>
<p>The format depends on the sign and magnitude of <i>value</i> as follows (d represents a decimal digit):</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="text-align: center; border-right-style: solid;"><i>value</i> range</td> <td style="text-align: center;">format</td> </tr> <tr> <td style="border-right-style: solid;"> &gt; 999995000000000</td> <td> <b>inf?</b></td> </tr> <tr> <td style="border-right-style: solid;">999995000000000 - 999995000000</td> <td>ddd.dd<b>T</b></td> </tr> <tr> <td style="border-right-style: solid;"> 999995000000 - 999995000</td> <td>ddd.dd<b>G</b></td> </tr> <tr> <td style="border-right-style: solid;"> 999995000 - 999995</td> <td>ddd.dd<b>M</b></td> </tr> <tr> <td style="border-right-style: solid;"> 999995 - 999.995</td> <td>ddd.dd<b>K</b></td> </tr> <tr> <td style="border-right-style: solid;"> 999.995 - 0.005</td> <td>ddd.dd</td> </tr> <tr> <td style="border-right-style: solid;"> 0.005 - -0.005</td> <td><b> 0.00</b></td> </tr> <tr> <td style="border-right-style: solid;"> -0.005 - -99.95</td> <td>-dd.dd</td> </tr> <tr> <td style="border-right-style: solid;"> -99.995 - -99995</td> <td>-dd.dd<b>K</b></td> </tr> <tr> <td style="border-right-style: solid;"> -99995 - -99995000</td> <td>-dd.dd<b>M</b></td> </tr> <tr> <td style="border-right-style: solid;"> -99995000 - -99995000000</td> <td>-dd.dd<b>G</b></td> </tr> <tr> <td style="border-right-style: solid;"> -99995000000 - -99995000000000</td> <td>-dd.dd<b>T</b></td> </tr> <tr> <td style="border-right-style: solid;"> &lt; -99995000000000</td> <td><b>-inf?</b></td> </tr>
</table>
<p>At the boundary points of the ranges, the chosen format will retain the maximum number of significant digits.</p> <h2>NOTES</h2>
<p><b>pmNumberStr</b> returns a pointer to a static buffer and hence is not thread-safe. Multi-threaded applications should use <b>pmNumberStr_r</b> instead.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-printf/">printf</a></b>(3)</p>
