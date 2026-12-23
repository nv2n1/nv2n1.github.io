---
title: "scols-filter(5)"
name: "scols-filter"
section: "5"
letter: "s"
url: "/docs/linux/man/5-scols-filter/"
description: "scols-filter – syntax for libsmartcols filter expressions"
---

<p>scols-filter – syntax for libsmartcols filter expressions</p> <h2>SYNTAX</h2> <pre>expr: param
      | ( expr )
      | expr &amp;&amp; expr | expr AND expr
      | expr || expr | expr OR expr
      | !expr        | NOT expr
      | expr == expr | expr EQ expr
      | expr != expr | expr NE expr
      | expr &gt;= expr | expr GE expr
      | expr &lt;= expr | expr LE expr
      | expr &gt;  expr | expr GT expr
      | expr &lt;  expr | expr LT expr
      | expr =~ string
      | expr !~ string
param: integer
      | float
      | string
      | boolean
      | holder
integer: [0-9]*
      | [0-9]*[KMGTPEZY]
      | [0-9]*[KMGTPEZY]iB
float: integer.integer
boolean: &quot;true&quot; | &quot;false&quot; | &quot;TRUE&quot; | &quot;FALSE&quot;
string: &quot;[^\n\&quot;]*&quot; | '[^\n\']*'
holder: [a-zA-Z][a-zA-Z_.%:/\-0-9]*</pre> <h2>DESCRIPTION</h2>
<p>The filter expression can be used by application linked with libsmartcols to filter output data. The application can use the filter before it gathers all data for the output to reduce resources and improve performance. This makes scols filter more effective than <b><a href="/docs/linux/man/1-grep/">grep</a></b>(1) on the complete output. For example</p>
 <pre> lsblk --output NAME,LABEL,FSTYPE --filter 'NAME==&quot;sda1&quot;'</pre> <p>helps <b>lsblk</b>(1) to not read LABELs for all block device from udevd or libblkid, but read it only for device sda1.</p>
<p>The filter can be also used for columns which are not used in the output.</p> <h2>SYNTAX NOTES</h2>
<p>An expression consists of holders, params, and operators.</p>
<p>The currently supported holder type is column name only. The name has to be used without quotes. Before evaluation, application maps column names in the given expression to the output table columns and assign column data type to the holder. The default type is &quot;string&quot;.</p>
<p>The param is for representing a value directly. The currently supported data types are integer, float, string and boolean.</p>
<p>An operator works with one or two operand(s). An operator has an expectation about the data type(s) of its operands. Giving an unexpected data type to an operator causes a syntax error. The library can cast between data types, the preferred is always the type as specified by param and in case of expression with number and float the preferred is the float.</p>
<p>Operators taking two operands are and, or, eq, ne, le, lt, ge, gt, =~, !~. Alphabetically named operators have C-language flavored aliases: &amp;&amp;, ||, ==, !=, &lt;, ⇐, &gt;=, and &gt;.</p>
<p>! is the only operator that takes one operand. If no operator is specified then expression is true if param or holder are not empty. For example <b>--filter NAME</b> will return lines where column NAME is not empty.</p>
<p>=~ and !~ is for regular expression matching; if a string at the right side matches (or not matches for !~ a regular expression at the left side), the result is true. The right side operand must be a string literal.</p>
<p>The precedences within operators is or, and, and eq, ne, le, gt, ge, =~, !~, not.</p> <h2>LIMITATIONS</h2>
<p>About float and integer typed values, the filter engine supports only non-negative numbers. The integer is unsigned 64-bit number, and float is long double. The integer may be followed by the multiplicative suffixes KiB, GiB, TiB, PiB, EiB, ZiB, and YiB (the &quot;iB&quot; is optional, e.g., &quot;K&quot; has the same meaning as &quot;KiB&quot;).</p> <h2>AUTHORS</h2>
<p><i>Karel Zak</i> &lt;kzak@redhat.com&gt;</p>
<p>Based on original implementation from <i>Masatake YAMATO</i> &lt;yamato@redhat.com&gt;.</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>libsmartcols</b> library is part of the util-linux package since version 2.25. It can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>
