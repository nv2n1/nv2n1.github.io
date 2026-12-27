---
title: "form_field_validation(3)"
name: "form_field_validation"
section: "3"
letter: "f"
url: "/docs/linux/man/3-form_field_validation/"
description: "form_field_validation – data type validation for fields"
---

<p><b>form_field_validation</b> - data type validation for fields</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;form.h&gt;
void *field_arg(const FIELD *field);
FIELDTYPE *field_type(const FIELD *field);
int set_field_type(FIELD *field, FIELDTYPE *type, ...);
/* field types */
FIELDTYPE *TYPE_ALNUM;
FIELDTYPE *TYPE_ALPHA;
FIELDTYPE *TYPE_ENUM;
FIELDTYPE *TYPE_INTEGER;
FIELDTYPE *TYPE_NUMERIC;
FIELDTYPE *TYPE_REGEXP;
FIELDTYPE *TYPE_IPV4;</code></pre><h2>DESCRIPTION</h2>
<p>By default, no validation is done on form fields. You can associate a form with a <i>field type</i>, making the form library validate input.</p> <h3>field_arg</h3>
<p>Returns a pointer to the field's argument block. The <i>argument block</i> is an opaque structure containing a copy of the arguments provided in a <b>set_field_type</b> call.</p> <h3>field_type</h3>
<p>Returns a pointer to the <i>field type</i> associated with the form field, i.e., by calling <b>set_field_type</b>.</p> <h3>set_field_type</h3>
<p>The function <b>set_field_type</b> associates a field type with a given form field. This is the type checked by validation functions. Most field types are configurable, via arguments which the caller provides when calling <b>set_field_type</b>.</p> <h2>FIELD TYPES</h2>
<p>The <i>form</i> library defines several field types. They are implemented via the <b>FIELDTYPE</b> data structure, which contains several pointers to functions.</p>
<p>See the <b>fieldtype</b>(3FORM) manual page, which describes functions which can be used to construct a field-type dynamically.</p>
<p>The predefined types are as follows:</p> <h3>TYPE_ALNUM</h3>
<p>Alphanumeric data. Required parameter:</p>
<dl> 
<dt>•</dt> 
<dd>a third <b>int</b> argument, a minimum field width.</dd>
</dl> <h3>TYPE_ALPHA</h3>
<p>Character data. Required parameter:</p>
<dl> 
<dt>•</dt> 
<dd>a third <b>int</b> argument, a minimum field width.</dd>
</dl> <h3>TYPE_ENUM</h3>
<p>Accept one of a specified set of strings. Required parameters:</p>
<ul> <li>a third <b>(char **)</b> argument pointing to a string list;</li> <li>a fourth <b>int</b> flag argument to enable case-sensitivity;</li> <li>a fifth <b>int</b> flag argument specifying whether a partial match must be a unique one. If this flag is off, a prefix matches the first of any set of more than one list elements with that prefix.</li>
</ul>
<p>The library copies the string list, so you may use a list that lives in automatic variables on the stack.</p> <h3>TYPE_INTEGER</h3>
<p>Integer data, parsable to an integer by <b><a href="/docs/linux/man/3-atoi/">atoi</a></b>(3). Required parameters:</p>
<ul> <li>a third <b>int</b> argument controlling the precision,</li> <li>a fourth <b>long</b> argument constraining minimum value,</li> <li>a fifth <b>long</b> constraining maximum value. If the maximum value is less than or equal to the minimum value, the range is simply ignored.</li>
</ul>
<p>On return, the field buffer is formatted according to the <b>printf</b> format specification “.*ld”, where the “*” is replaced by the precision argument.</p>
<p>For details of the precision handling see <b><a href="/docs/linux/man/3-printf/">printf</a></b>(3).</p> <h3>TYPE_NUMERIC</h3>
<p>Numeric data (may have a decimal-point part). Required parameters:</p>
<ul> <li>a third <b>int</b> argument controlling the precision,</li> <li>a fourth <b>double</b> argument constraining minimum value,</li> <li>and a fifth <b>double</b> constraining maximum value. If your system supports locales, the decimal point character must be the one specified by your locale. If the maximum value is less than or equal to the minimum value, the range is simply ignored.</li>
</ul>
<p>On return, the field buffer is formatted according to the <b>printf</b> format specification “.*f”, where the “*” is replaced by the precision argument.</p>
<p>For details of the precision handling see <b><a href="/docs/linux/man/3-printf/">printf</a></b>(3).</p> <h3>TYPE_REGEXP</h3>
<p>Regular expression data. Required parameter:</p>
<dl> 
<dt>•</dt> 
<dd>a third argument, a regular expression <b>(char *)</b> string. The data is valid if the regular expression matches it.</dd>
</dl>
<p>Regular expressions are in the format of <b>regcomp</b> and <b>regexec</b>.</p>
<p>The regular expression must match the whole field. If you have for example, an eight character wide field, a regular expression &quot;^[0-9]*$&quot; always means that you have to fill all eight positions with digits. If you want to allow fewer digits, you may use for example &quot;^[0-9]* *$&quot; which is good for trailing spaces (up to an empty field), or &quot;^ *[0-9]* *$&quot; which is good for leading and trailing spaces around the digits.</p> <h3>TYPE_IPV4</h3>
<p>An Internet Protocol Version 4 address. Required parameter:</p>
<dl> 
<dt>•</dt> 
<dd>none</dd>
</dl>
<p>The form library checks whether or not the buffer has the form <i>a.b.c.d</i>, where <i>a</i>, <i>b</i>, <i>c</i>, and <i>d</i> are numbers in the range 0 to 255. Trailing blanks in the buffer are ignored. The address itself is not validated.</p>
<p>This is an <i>ncurses</i> extension; this field type may not be available in other curses implementations.</p>
<p>It is possible to set up new programmer-defined field types.</p> <h2>RETURN VALUE</h2>
<p>The functions <b>field_type</b> and <b>field_arg</b> return <i>NULL</i> on error. The function <b>set_field_type</b> returns one of the following:</p>
<dl> 
<dt><b>E_OK</b></dt> 
<dd>The routine succeeded.</dd> 
<dt><b>E_SYSTEM_ERROR</b></dt> 
<dd>System error occurred (see <b><a href="/docs/linux/man/3-errno/">errno</a></b>(3)).</dd>
</dl> <h2>PORTABILITY</h2>
<p>These routines emulate the System V forms library. They were not supported on Version 7 or BSD versions.</p> <h2>AUTHORS</h2>
<p>Juergen Pfeifer. Manual pages and adaptation for new curses by Eric S. Raymond.</p> <h2>SEE ALSO</h2>
<p><b>ncurses</b>(3NCURSES), <b>form</b>(3FORM), <b>fieldtype</b>(3FORM), <b>form_variables</b>(3FORM)</p>
