---
title: "VistaIOoption(3)"
name: "vistaiooption"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vistaiooption/"
description: "VistaIOoption – table describing command line options"
---

<p>VistaIOoption – table describing command line options</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;vistaio.h&gt;
typedef struct {
VistaIOStringConst keyword;	/* keyword signaling option */
VistaIORepnKind repn;	/* type of value supplied by option */
int number;	/* number of values supplied */
VistaIOPointer value;	/* location for storing value(s) */
VistaIOBoolean *found;	/* whether optional arg found */
VistaIODictEntry *dict;	/* optional dict of value keywords */
VistaIOStringConst blurb;	/* on-line help blurb */
} VistaIOOptionDescRec;
typedef struct {
int number;	/* number of arguments */
VistaIOPointer vector;	/* vector of arguments */
} VistaIOArgVector;
#define VistaIORequiredOpt ((VistaIOBoolean *) ...)
#define VistaIOOptionalOpt ((VistaIOBoolean *) ...)</code></pre><h2>DESCRIPTION</h2>
<p>Routines for parsing command line options and reporting help information on command usage require a description of a program's valid options. That description is a table whose entries are <b>VistaIOOptionDescRec</b> records. Each table entry describes a single option. This manual page describes how table entries should be set up to describe options of various forms.</p>
<p>An option appears in a command line as an argument of the form -<i>keyword</i>; it may be followed by additional arguments that supply values for the option. The <b>keyword</b> field of a <b>VistaIOOptionDescRec</b> contains the keyword used to identify that option (without the leading ``<b>-</b>'' character). On a command line this keyword can be entered in abbreviated form as long as the abbreviation is unambiguous — i.e., it matches the first characters of only a single option keyword.</p>
<p>An option is used to communicate one or more values to a program. These values are of the type indicated by the <b>repn</b> field, which contains one of the constants <b>VistaIOBitRepn</b>, <b>VistaIOUByteRepn</b>, <b>VistaIOSByteRepn</b>, <b>VistaIOShortRepn</b>, <b>VistaIOLongRepn</b>, <b>VistaIOFloatRepn</b>, <b>VistaIODoubleRepn</b>, <b>VistaIOBooleanRepn</b>, or <b>VistaIOStringRepn</b>.</p>
<p>The <b>number</b> field indicates how many values are to be entered with the option. If <b>number</b> is positive, exactly that many values are to be supplied on the command line. If <b>number</b> is zero, any number of values may be supplied (including none at all).</p>
<p>The <b>value</b> field specifies where the entered values are to be stored. If <b>number</b> is positive, <b>value</b> points to a vector of <b>number</b> entries of the type indicated by the <b>repn</b> field. (E.g., if <b>number</b> is 2 and <b>repn</b> is <b>VistaIOShortRepn</b> then <b>value</b> points to a vector of two <b>VistaIOShort</b>'s.)</p>
<p>If <b>number</b> is zero, <b>value</b> points to a variable of type <b>VistaIOArgVector</b>, which is a structure that describes a variable length vector. This structure needn't be initialized prior to parsing a program's command line options; rather, its fields are set during parsing to indicate the number of values actually found and the location of memory allocated to contain those values. The structure's <b>number</b> field specifies the number of values found. Its <b>vector</b> field points to a vector of <b>number</b> elements of the type specified by <b>repn</b>.</p>
<p>The <b>found</b> field of a <b>VistaIOOptionDescRec</b> indicates whether an option is required (must be specified on the command line) or optional (need not be specified). To signal a required option (oxymoron noted), <b>found</b> should contain the value <b>VistaIORequiredOpt</b>. To signal an optional option (redundancy noted), <b>found</b> should contain <b>VistaIOOptionalOpt</b>, or the address of a <b>VistaIOBoolean</b> variable. When a command line is parsed the <b>VistaIOBoolean</b> variable will be set to <small><b>TRUE</b></small> if the option is encountered, and <small><b>FALSE</b></small> if it is not.</p>
<p>An option's values are entered as command line arguments in a form that depends on the option's <b>repn</b> field:</p>
<dl> 
<dt><b>VistaIOBitRepn</b> through <b>VistaIOLongRepn</b></dt> 
<dd>Each value may be an integer number with an optional sign. If its first digit is 0, it is assumed to be an octal number. If it begins with <b>0x</b> or <b>0X</b> (following any sign), it is assumed to be a hexadecimal number. Otherwise, it is assumed to be a decimal number.</dd> 
<dt><b>VistaIOFloatRepn</b> or <b>VistaIODoubleRepn</b></dt> 
<dd>Each value may be a floating-point number.</dd> 
<dt><b>VistaIOBooleanRepn</b></dt> 
<dd>Each value may be one of the keywords <b>false</b>, <b>no</b>, or <b>off</b> (representing <small><b>FALSE</b></small>), or <b>true</b>, <b>yes</b>, or <b>on</b> (representing <small><b>TRUE</b></small>). In addition, if a Boolean option requires a single value and the option keyword is not followed by a recognized value keyword, a value of <small><b>TRUE</b></small> is assumed.</dd> 
<dt><b>VistaIOStringRepn</b></dt> 
<dd>Each value is any command line argument not starting with a single ``<b>-</b>'' character. However, an argument consisting only of ``<b>-</b>'' is interpreted as a string value, and an argument beginning with at least two ``<b>-</b>'' characters is interpreted as a string value beginning with one fewer ``<b>-</b>''. These conventions allow string values to be distinguished from options while still permitting entry of any string value desired.</dd>
</dl>
<p>One may specify a dictionary of keywords to supplement the recognized forms of option values. Dictionaries are described by the <b>VistaIOdictionary</b>(3) manual page. The <b>dict</b> field of the <b>VistaIOOptionDescRec</b> points to such a dictionary, or it contains <small><b>NULL</b></small> if there is no dictionary of keywords for the option's values. The example below demonstrates how a dictionary is supplied.</p>
<p>Finally, the <b>blurb</b> field of the <b>VistaIOOptionDescRec</b> contains a short string describing the purpose of the option or the form of its value arguments. This string will be included when any help information about command usage is printed.</p> <h2>EXAMPLES</h2>
<p>Consider a program that accepts the following options:</p> <dl> 
<dt><b>-in</b></dt> 
<dd>Optional, and followed by any number of string values.</dd> 
<dt><b>-out</b></dt> 
<dd>Optional, and followed by a single string value.</dd> 
<dt><b>-color</b></dt> 
<dd>Required, and followed by one of the keywords <b>red</b>, <b>green</b>, or <b>blue</b>.</dd> 
<dt><b>-scale</b></dt> 
<dd>Optional, and followed by two floating-point numbers. If not specified, this option's values should both default to 1.0.</dd> 
<dt><b>-iff</b></dt> 
<dd>An optional boolean flag.</dd>
</dl> <p>The following code fragment defines an option table for this program:</p>

 <pre>static VistaIOArgVector in_args;
static VistaIOString out_arg;
static VistaIOLong color_arg;
static VistaIOFloat scale_args[2] = { 1.0, 1.0 };
static VistaIOBoolean iff_arg = FALSE;
static VistaIOBoolean in_found, out_found;</pre>
<pre><b>static VistaIODictEntry dictionary[] = {</b></pre> <pre>{ &quot;red&quot;, 0 },
{ &quot;blue&quot;, 1 },
{ &quot;green&quot;, 2 },
{ NULL }</pre> <pre>};</pre>
<pre><b>static VistaIOOptionDescRec options[] = {</b></pre> <pre>{ &quot;in&quot;, VistaIOStringRepn, 0, &amp; in_args, &amp; in_found, NULL,
    &quot;Image to be processed&quot; },
{ &quot;out&quot;, VistaIOStringRepn, 1, &amp; out_arg, &amp; out_found, NULL,
    &quot;File to receive result&quot; },
{ &quot;color&quot;, VistaIOLongRepn, 1, &amp; color, VistaIORequiredOpt, &amp; dictionary,
    &quot;Color band&quot; },
{ &quot;scale&quot;, VistaIOFloatRepn, 2, scale_args, VistaIOOptionalOpt, NULL,
    &quot;Scaling in each dimension&quot; },
{ &quot;iff&quot;, VistaIOBooleanRepn, 1, &amp; iff_arg, VistaIOOptionalOpt, NULL,
    &quot;Output in UBC IFF format&quot; }</pre> <pre>};</pre> 
<p>This program may be invoked with any of the following commands:</p> <p><b>program -color red</b></p>
<p><b>program -in file1 file2 -color red</b></p>
<p><b>program -in - -out file3 -color blue -scale 0.5 0.5</b></p>
<p><b>program -color green -iff</b></p>
<p><b>program -iff false -color red</b></p> <h2>SEE ALSO</h2>
<p><b>VistaIOParseCommand</b>(3), <b>VistaIOPrintOptions</b>(3), <b>VistaIOPrintOptionValue</b>(3), <b>VistaIOReportBadArgs</b>(3), <b>VistaIOReportUsage</b>(3), <b>VistaIOIdentifyFiles</b>(3), <br/> <b>VistaIOdictionary</b>(3),</p>
 <h2>AUTHOR</h2>
<p>Art Pope &lt;pope@cs.ubc.ca&gt;</p>
<p>Adaption to vistaio: Gert Wollny &lt;gw.fossdev@gmail.com&gt;</p>
