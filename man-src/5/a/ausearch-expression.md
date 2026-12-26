---
title: "ausearch-expression(5)"
name: "ausearch-expression"
section: "5"
letter: "a"
url: "/docs/linux/man/5-ausearch-expression/"
description: "ausearch-expression – audit search expression format"
---

<p>ausearch-expression – audit search expression format</p>
 <h2>OVERVIEW</h2>
<p>This man page describes the format of &quot;ausearch expressions&quot;. Parsing and evaluation of these expressions is provided by libauparse and is common to applications that use this library.</p>
 <h2>LEXICAL STRUCTURE</h2>
<p>White space (ASCII space, tab and new-line characters) between tokens is ignored. The following tokens are recognized:</p>

<dl> 
<dt>Punctuation</dt> 
<dd><b>( ) \</b>  </dd> 
<dt>Logical operators</dt> 
<dd><b>! &amp;&amp; ||</b>  </dd> 
<dt>Comparison operators</dt> 
<dd><b>&lt; &lt;= == &gt; &gt;= !== i= i!= r= r!=</b>  </dd> 
<dt>Unquoted strings</dt> 
<dd>Any non-empty sequence of ASCII letters, digits, and the <b>_</b> symbol.  </dd> 
<dt>Quoted strings</dt> 
<dd>A sequence of characters surrounded by the <b>&quot;</b> quotes. The <b>\</b> character starts an escape sequence. The only defined escape sequences are <b>\\</b> and <b>\&quot;</b>. The semantics of other escape sequences is undefined.  </dd> 
<dt>Regexps</dt> 
<dd>A sequence of characters surrounded by the <b>/</b> characters. The <b>\</b> character starts an escape sequence. The only defined escape sequences are <b>\\</b> and <b>\/</b>. The semantics of other escape sequences is undefined.  </dd>
</dl>
<p>Anywhere an unquoted string is valid, a quoted string is valid as well, and vice versa. In particular, field names may be specified using quoted strings, and field values may be specified using unquoted strings.</p>
 <h2>EXPRESSION SYNTAX</h2>
<p>The primary expression has one of the following forms:</p>
<dl> 
 
<dd><i>field comparison-operator value</i> <p><b>\regexp</b> <i>string-or-regexp</i></p> </dd>
</dl>
<p><i>field</i> is either a string, which specifies the first field with that name within the current audit record, or the <b>\</b> escape character followed by a string, which specifies a virtual field with the specified name (virtual fields are defined in a later section).</p>
<p><i>field</i> is a string. <i>operator</i> specifies the comparison to perform</p>

<dl> 
<dt><b>r= r!=</b></dt> 
<dd>Get the &quot;raw&quot; string of <i>field</i>, and compare it to <i>value</i>. For fields in audit records, the &quot;raw&quot; string is the exact string stored in the audit record (with all escaping and unprintable character encoding left alone); applications can read the &quot;raw&quot; string using <b><a href="/docs/linux/man/3-auparse_get_field_str/">auparse_get_field_str</a></b>(3). Each virtual field may define a &quot;raw&quot; string. If <i>field</i> is not present or does not define a &quot;raw&quot; string, the result of the comparison is <b>false</b> (regardless of the operator).  </dd> 
<dt><b>i= i!=</b></dt> 
<dd>Get the &quot;interpreted&quot; string of <i>field</i>, and compare it to <i>value</i>. For fields in audit records, the &quot;interpreted&quot; string is an &quot;user-readable&quot; interpretation of the field value; applications can read the &quot;interpreted&quot; string using <b><a href="/docs/linux/man/3-auparse_interpret_field/">auparse_interpret_field</a></b>(3). Each virtual field may define an &quot;interpreted&quot; string. If <i>field</i> is not present or does not define an &quot;interpreted&quot; string, the result of the comparison is <b>false</b> (regardless of the operator).  </dd> 
<dt><b>&lt; &lt;= == &gt; &gt;= !==</b></dt> 
<dd>Evaluate the &quot;value&quot; of <i>field</i>, and compare it to <i>value</i>. A &quot;value&quot; may be defined for any field or virtual field, but no &quot;value&quot; is currently defined for any audit record field. The rules of parsing <i>value</i> for comparing it with the &quot;value&quot; of <i>field</i> are specific for each <i>field</i>. If <i>field</i> is not present, the result of the comparison is <b>false</b> (regardless of the operator). If <i>field</i> does not define a &quot;value&quot;, an error is reported when parsing the expression.</dd>
</dl>
<p>In the special case of <b>\regexp</b> <i>regexp-or-string</i>, the current audit record is taken as a string (without interpreting field values), and matched against <i>regexp-or-string</i>. <i>regexp-or-string</i> is an extended regular expression, using a string or regexp token (in other words, delimited by <b>&quot;</b> or <b>/</b>).</p>
<p>If <i>E1</i> and <i>E2</i> are valid expressions, then <b>!</b> <i>E1</i>, <i>E1</i> <b>&amp;&amp;</b> <i>E2</i>, and <i>E1</i> <b>||</b> <i>E2</i> are valid expressions as well, with the usual C semantics and evaluation priorities. Note that <b>!</b> <i>field op value</i> is interpreted as <b>!(</b><i>field op value</i><b>)</b>, not as <b>(!</b><i>field</i><b>)</b><i> op value</i>.</p>
 <h2>VIRTUAL FIELDS</h2>
<p>The following virtual fields are defined:</p>

<dl> 
<dt><b>\timestamp</b></dt> 
<dd>The value is the timestamp of the current event. <i>value</i> must be formatted as:  <pre>ts:seconds.milli</pre> <p>where <i>seconds</i> and <i>milli</i> are decimal numbers specifying the seconds and milliseconds part of the timestamp, respectively.</p>  </dd> 
<dt><b>\timestamp_ex</b></dt> 
<dd>This is similar to <b>\timestamp</b> but also includes the event's serial number. <i>value</i> must be formatted as:  <pre>ts:seconds.milli:serial</pre> <p>where <i>serial</i> is a decimal number specifying the event's serial number.</p>  </dd> 
<dt><b>\record_type</b></dt> 
<dd>The value is the type of the current record. <i>value</i> is either the record type name, or a decimal number specifying the type.  </dd>
</dl> <h2>SEMANTICS</h2>
<p>The expression as a whole applies to a single record. The expression is <b>true</b> for a specified event if it is <b>true</b> for any record associated with the event.</p>
 <h2>EXAMPLES</h2>
<p>As a demonstration of the semantics of handling missing fields, the following expression is <b>true</b> if <i>field</i> is present:</p>
<dl> 
 
<dd><b>(<i>field</i><b> r= &quot;&quot;) || (</b><i>field</i><b> r!= &quot;&quot;)</b></b></dd>
</dl>
<p>and the same expression surrounded by <b>!(</b> and <b>)</b> is <b>true</b> if <i>field</i> is not present.</p>
 <h2>FUTURE DIRECTIONS</h2>
<p>New escape sequences for quoted strings may be defined.</p>
<p>For currently defined virtual fields that do not define a &quot;raw&quot; or &quot;interpreted&quot; string, the definition may be added. Therefore, don't rely on the fact that comparing the &quot;raw&quot; or &quot;interpreted&quot; string of the field with any value is <b>false</b>.</p>
<p>New formats of value constants for the <b>\timestamp</b> virtual field may be added.</p>
 <h2>AUTHOR</h2>
<p>Miloslav Trmac</p>
