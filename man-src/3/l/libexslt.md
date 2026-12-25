---

title: "libexslt(3)"
name: "libexslt"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libexslt/"
description: "libexslt – extension library for XSLT"
---

<p>libexslt – extension library for XSLT</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libexslt/exslt.h&gt;
void exsltCommonRegister(void);
  
  void exsltDateRegister(void);
  
  void exsltDynRegister(void);
  
  void exsltFuncRegister(void);
  
  void exsltMathRegister(void);
  
  void exsltSetsRegister(void);
  
  void exsltStrRegister(void);
  
  void exsltRegisterAll(void);
  
  void exsltSaxonRegister(void);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>libexslt</b> library is used to provide extensions to <small>XSLT</small> functions. These extensions come from the <small>EXSLT</small> project &lt;http://www.exslt.org/&gt;</p> <h2>USAGE</h2>
<p>To make use of these functions in <small>XSLT</small> the appropriate namespace must be defined on the <b>xsl:stylesheet</b> element. To enable support for them in <b><a href="/docs/linux/man/3-libxslt/">libxslt</a></b>(3) you must call the appropriate functions (listed in the <b>SYNOPSIS</b> section) to register the extensions. The <i>xslt-config</i> shell script can be used to obtain the necessary flags for the pre-processor and linker. The supported extensions are:</p> <h3>COMMON</h3>
<dl> 
<dt>Namespace: http://exslt.org/common</dt> 
 
<dt>See http://www.exslt.org/exsl/index.html for a description.</dt> 
 
<dt><b>node-set()</b></dt> 
<dd>convert the given RTF into a node-set.</dd> 
<dt><b>object-type()</b></dt> 
<dd>returns the type of the given argument.</dd> 
<dt><b>document</b></dt> 
<dd>Create multiple output documents. See http://www.exslt.org/exsl/elements/document/index.html  </dd>
</dl> <h3>MATH</h3>
<dl> 
<dt>Namespace: http://exslt.org/math</dt> 
 
<dt>See http://www.exslt.org/math/index.html for a description.</dt> 
 
<dt><b>min()</b></dt> 
<dd>returns the minimum value of the given node-set</dd> 
<dt><b>max()</b></dt> 
<dd>returns the maximum value of the given node-set</dd> 
<dt><b>highest()</b></dt> 
<dd>returns the nodes in the node-set whose value is the maximum value for the node-set.</dd> 
<dt><b>lowest()</b></dt> 
<dd>returns the nodes in the node-set whose value is the minimum value for the node-set.</dd> 
<dt><b>constant()</b></dt> 
<dd>returns a number value of the given constant with the given precision. The constants are PI, E, SQRRT2, LN2, LN10, LOG2E, and SQRT1_2.</dd> 
<dt><b>random()</b></dt> 
<dd>returns a random number between 0 and 1 inclusive.</dd> 
<dt><b>abs()</b></dt> 
<dd>returns the absolute value of the argument.</dd> 
<dt><b>sqrt()</b></dt> 
<dd>returns the square root of the argument.</dd> 
<dt><b>power()</b></dt> 
<dd>returns the power base and power arguments.</dd> 
<dt><b>log()</b></dt> 
<dd>returns the natural log of the argument.</dd> 
<dt><b>sin()</b></dt> 
<dd>returns the sine of the argument.</dd> 
<dt><b>cos()</b></dt> 
<dd>returns the cosine of the argument.</dd> 
<dt><b>tan()</b></dt> 
<dd>returns the tangent of the argument.</dd> 
<dt><b>asin()</b></dt> 
<dd>returns the arc sine of the argument.</dd> 
<dt><b>acos()</b></dt> 
<dd>returns the arc cosine of the argument.</dd> 
<dt><b>atan()</b></dt> 
<dd>returns the arc tangent of the argument.</dd> 
<dt><b>atan2()</b></dt> 
<dd>returns the arc tangent function of the y/x arguments.</dd> 
<dt><b>exp()</b></dt> 
<dd>returns the exponential function of the argument.  </dd>
</dl> <h3>SETS</h3>
<dl> 
<dt>Namespace: http://exslt.org/sets</dt> 
 
<dt>See http://www.exslt.org/set/index.html for a description.</dt> 
 
<dt><b>difference()</b></dt> 
<dd>returns the difference between the two given node-sets.</dd> 
<dt><b>intersection()</b></dt> 
<dd>returns a node-set of the nodes within both given node-sets.</dd> 
<dt><b>distinct()</b></dt> 
<dd>returns a node-set of all nodes in the first argument that are not in the seconds argument.</dd> 
<dt><b>has-same-node()</b></dt> 
<dd>returns TRUE if there is an intersection between the two given node-sets.</dd> 
<dt><b>leading()</b></dt> 
<dd>returns a node-set of all nodes in the first argument that precede the first node in the second argument.</dd> 
<dt><b>trailing()</b></dt> 
<dd>returns a node-set of all nodes in the first argument that follow the first node in the second argument.  </dd>
</dl> <h3>DATES and TIMES</h3>
<dl> 
<dt>Namespace: http://exslt.org/dates-and-times</dt> 
 
<dt>See http://www.exslt.org/date/date.html for a description.</dt> 
 
<dt><b>date-time()</b></dt> 
<dd>returns the current date and time as a date/time string.</dd> 
<dt><b>date()</b></dt> 
<dd>returns the date specified in the given date/time string.</dd> 
<dt><b>time()</b></dt> 
<dd>returns the time specified in the date/time string given as the argument.</dd> 
<dt><b>year()</b></dt> 
<dd>returns the year of a date as a number.</dd> 
<dt><b>leap-year()</b></dt> 
<dd>returns true if the year given in a date is a leap year.</dd> 
<dt><b>month-in-year()</b></dt> 
<dd>returns the month of a date as a number.</dd> 
<dt><b>month-name()</b></dt> 
<dd>returns the full name of the month of a date.</dd> 
<dt><b>month-abbreviation()</b></dt> 
<dd>returns the abbreviation of the month of a date.</dd> 
<dt><b>week-in-year()</b></dt> 
<dd>returns the week of the year as a number.</dd> 
<dt><b>week-in-month()</b></dt> 
<dd>returns the week in a month of a date as a number.</dd> 
<dt><b>day-in-year()</b></dt> 
<dd>returns the month of a date as a number.</dd> 
<dt><b>day-in-month()</b></dt> 
<dd>returns the day of a date as a number.</dd> 
<dt><b>day-of-week-in-month()</b></dt> 
<dd>returns the day-of-the-week in a month of a date as a number.</dd> 
<dt><b>day-in-week()</b></dt> 
<dd>returns the day of the week given in a date as a number.</dd> 
<dt><b>day-name()</b></dt> 
<dd>returns the full name of the day of the week of a date.</dd> 
<dt><b>day-abbreviation()</b></dt> 
<dd>returns the abbreviation of the day of the week of a date.</dd> 
<dt><b>hour-in-day()</b></dt> 
<dd>returns the hour of the day as a number.</dd> 
<dt><b>minute-in-hour()</b></dt> 
<dd>returns the minute of the hour as a number.</dd> 
<dt><b>second-in-minute()</b></dt> 
<dd>returns the second of the minute as a number.</dd> 
<dt><b>seconds()</b></dt> 
<dd>returns the number of seconds specified by the argument string.</dd> 
<dt><b>add()</b></dt> 
<dd>returns the date/time resulting from adding a duration to a date/time.</dd> 
<dt><b>add-duration()</b></dt> 
<dd>returns the duration resulting from adding two given durations together.</dd> 
<dt><b>difference()</b></dt> 
<dd>returns the duration between the first date and the second date.</dd> 
<dt><b>duration()</b></dt> 
<dd>returns a duration string that represents the given number of seconds since 1970-01-01T00:00:00.  </dd>
</dl> <h3>STRINGS</h3>
<dl> 
<dt>Namespace: http://exslt.org/strings</dt> 
 
<dt>See http://www.exslt.org/str/index.html for a description.</dt> 
 
<dt><b>tokenize()</b></dt> 
<dd>returns a node set of token elements, each containing one token from the string.</dd> 
<dt><b>padding()</b></dt> 
<dd>returns a string padded to a certain length.</dd> 
<dt><b>align()</b></dt> 
<dd>returns a string aligned within another string.</dd> 
<dt><b>concat()</b></dt> 
<dd>returns the concatenation of the string values of the nodes in that node set.  </dd>
</dl> <h3>FUNCTIONS</h3>
<dl> 
<dt>Namespace: http://exslt.org/functions</dt> 
 
<dt>See http://www.exslt.org/func/index.html for a description.</dt> 
 
<dt><b>function</b></dt> 
<dd>declares an extension function.</dd> 
<dt><b>result</b></dt> 
<dd>returns the result of an extension function declared in function().</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/usr/bin/xslt-config</i></dt> 
<dd>shell script giving pre-processor and linker flags.</dd> 
<dt><i>/usr/lib/libexslt.a</i></dt> 
<dd>static library</dd> 
<dt><i>/usr/lib/libexslt.so</i></dt> 
<dd>sharable library</dd>
</dl> <h2>AUTHORS</h2>
<p>Manual page by Heiko W. Rupp (hwr@pilhuhn.de)</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libxml/">libxml</a></b>(3), <b><a href="/docs/linux/man/3-libxslt/">libxslt</a></b>(3), <b><a href="/docs/linux/man/1-xmllint/">xmllint</a></b>(1) <b><a href="/docs/linux/man/1-xsltproc/">xsltproc</a></b>(1),</p>
