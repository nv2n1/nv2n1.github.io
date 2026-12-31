---
title: "pmparseunitsstr(3)"
name: "pmparseunitsstr"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmparseunitsstr/"
description: "pmParseUnitsStr – parse units specification"
---

<p><b>pmParseUnitsStr</b> - parse units specification</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b></p>
<p>int pmParseUnitsStr(const char *<i>string</i>, <br/> struct pmUnits *<i>out</i>, double *<i>outMult</i>, char **<i>errMsg</i>); <br/>
</p>
<p>cc ... -lpcp</p> <h2>DESCRIPTION</h2>
<p><b>pmParseUnitsStr</b> is designed to encapsulate the interpretation of a units (dimension and scale) specification in command line switches for use by the PCP client tools.</p>
<p>This function expects to be called with the unit/scale specification as <i>string</i>. This specification takes the general form produced by <b><a href="/docs/linux/man/3-pmunitsstr/">pmUnitsStr</a></b>(3). Briefly, the format allows <b>/</b>-separated divisor and dividend, each listing space-separated dimensions/scales along the space, time, and count axes. There are also a few extra possibilities:</p>
<p>First, multiple equivalent sets of keywords are accepted for the time and space dimensions, insensitive to case. For example, &quot;microseconds&quot;, &quot;microsecond&quot;, &quot;microsec&quot;, &quot;us&quot; are considered synonymous, as are &quot;kilobytes&quot;, &quot;KB&quot;, &quot;KiB&quot;, &quot;kiloByte&quot;, and so on.</p>
<p>Second, units may be offered in any order, e.g., <b>ms kb count x 10^3</b> or <b>count x 10^3 kb ms</b>. They may not be repeated within the denominator or within the numerator. Each scale/unit keyword may be immediately followed by positive or negative exponents, e.g., <b>^-4</b>.</p>
<p>Third, numerical scaling factors may be supplied. These are factored together with implicit scale conversions into the final <i>outMult</i> result.</p>
<p>The <i>out</i> and <i>outMult</i> values must both be allocated before calling <b><a href="/docs/linux/man/3-pmparseunitsstr/">pmParseUnitsStr</a></b>(3). If the conversion is successful, <b>pmParseUnitsStr</b> returns 0, and fills in <b>out</b> and <b>outMult</b> with the unit/scales defined by the input parameter. If the argument strings could not be parsed, it returns a negative status code.</p> <h2>EXAMPLES</h2>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="text-align: center; border-right-style: solid;">string</td> <td style="text-align: center; border-right-style: solid;">out</td> <td style="text-align: center;">outMult</td> </tr> <tr> <td style="border-right-style: solid;">2 count</td> <td style="border-right-style: solid;">{0,1,0,0,0,0}</td> <td>0.5</td> </tr> <tr> <td style="border-right-style: solid;">count / 7.5 nanosecond</td> <td style="border-right-style: solid;">{0,1,-1,0,0,0}</td> <td>7.5</td> </tr> <tr> <td style="border-right-style: solid;">10 kilobytes / 2.5e2 count x 10^3</td> <td style="border-right-style: solid;">{1,-1,0,1,3,0}</td> <td>25</td> </tr> <tr> <td style="border-right-style: solid;">millisecond / second^2</td> <td style="border-right-style: solid;">{0,0,-1,0,0,3}</td> <td>1000</td> </tr> <tr> <td style="border-right-style: solid;">mib/s</td> <td style="border-right-style: solid;">{1,0,-1,2,0,3}</td> <td>1</td> </tr>
</table> <h2>BUGS</h2>
<p>For backward compatibility, this interface interprets several traditional computer science interpretations of space units incorrectly according to the International System of Units (SI) standard.</p>
<p>The accepted unit string - in either singular or plural form - and the <b>pmParseUnitsStr</b> interpretation for each are: <b>megabyte</b> (is really <b>mebibyte</b>), <b>gigabyte</b> (is really <b>gibibyte</b>), <b>terabyte</b> (is really <b>tebibyte</b>), <b>petabyte</b> (is really <b>pebibyte</b>), <b>exabyte</b> (is really <b>exbibyte</b>), <b>zettabyte</b> (is really <b>zebibyte</b>) and <b>yottabyte</b> (is really <b>yobibyte</b>).</p> <h2>RETURN VALUE</h2>
<p>A zero status indicates success. A negative status indicates an error, in which case the <i>errMsg</i> pointer will contain a textual error message, which the caller should later <b><a href="/docs/linux/man/3-free/">free</a></b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmunitsstr/">pmUnitsStr</a></b>(3), <b><a href="/docs/linux/man/3-pmconvscale/">pmConvScale</a></b>(3), and <b><a href="/docs/linux/man/3-pmlookupdesc/">pmLookupDesc</a></b>(3).</p>
