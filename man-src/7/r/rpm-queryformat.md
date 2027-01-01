---
title: "rpm-queryformat(7)"
name: "rpm-queryformat"
section: "7"
letter: "r"
url: "/docs/linux/man/7-rpm-queryformat/"
description: "rpm-queryformat – RPM query mini-language"
---

<p><b>rpm-queryformat</b> - RPM query mini-language</p> <h2>SYNOPSIS</h2>
<h3>Query format</h3><p>[PLACEHOLDER|ITERATOR|EXPRESSION|TEXT ...]</p><h3>Placeholder</h3><p>%[WIDTH]{TAG[:FORMAT]}</p><h3>Iterator</h3><p>[QUERYFORMAT ...]</p><p>Note: Square brackets are literal and QUERYFORMAT must contain an array placeholder.</p><h3>Expression</h3><p>%|TAG?{PRESENT}:{ABSENT}|</p><p>Note: Vertical bars are literal, PRESENT and ABSENT are query formats.</p><h2>DESCRIPTION</h2>
<p>RPM supports a simple query language for extracting header data to plain text. Its syntax resembles that of <b><a href="/docs/linux/man/3-printf/">printf</a></b>(3) where header tags enclosed in <b>%{</b> and <b>}</b>, for example <b>%{NAME}</b>, are used as placeholders. A string written in this syntax is called a <i>query format</i>.</p>
<p>Query formats are currently accepted in the following places:</p>

<dl> 
<dt>1.</dt> 
<dd>Query operations with <b><a href="/docs/linux/man/8-rpm/">rpm</a></b>(8), as a way to control the output (see <b>--queryformat</b>)</dd> 
<dt>2.</dt> 
<dd><b>rpm-scriptlets</b>(7), to access arbitrary header data at runtime (see <b>-q</b>)</dd> 
<dt>3.</dt> 
<dd>Configuration macros in <b>rpm-config</b>(5) and <b>rpmbuild-config</b>(5), such as <b>%_query_all_fmt</b> or <b>%_rpmfilename</b></dd>
</dl>
<p>See the <b>EXAMPLES</b> section for more details.</p> <h2>SYNTAX</h2>
<p>A valid query format is composed of optional literal text and zero or more <i>placeholders</i>. A placeholder has the following syntax:</p>
 <pre>%[WIDTH]{TAG[:FORMAT]}</pre> <p>When RPM produces output according to a query format, it substitutes each placeholder with the <i>TAG</i> data from the queried package and formats the data according to the specified <i>WIDTH</i> and <i>FORMAT</i> (if given). The rest of the query format is copied to the output unchanged.</p>
<p>Special characters such as <b>\n</b> or <b>\t</b>, with the exception of <b>\0</b>, are also supported. Curly braces, the percent sign and the backslash may be escaped with a backslash.</p>
<p>The individual components of a placeholder, as well as some additional language features, are described in the subsections below.</p> <h3>Tags</h3>
<p>Every RPM package contains a key-value store (the <i>header</i>) that represents the package's properties, such as its name, version or file list. The keys in this store are called <i>tags</i>, and can be used in a query format as placeholders for the values (<i>data</i>) they point to. The data is either a single <i>scalar</i> (string, integer or binary blob), or an <i>array</i> (argv) of multiple scalars of the same type.</p>
<p>To obtain a list of all tags supported by the installed version of RPM, run the following command:</p>
 <pre>rpm -v --querytags</pre> <p>This will print a list of available tags, along with their internal numbers and types, for example:</p>
 <pre>BASENAMES              1117 argv
BUILDHOST              1007 string
BUILDTIME              1006 int32
DESCRIPTION            1005 i18nstring
EPOCH                  1003 int32
INSTALLTIME            1008 int32
NAME                   1000 string
RELEASE                1002 string
SIZE                   1009 int32
SUMMARY                1004 i18nstring
VERSION                1001 string</pre> <p>Tags are case-insensitive. Each tag also has an implicit variant with the <b>RPMTAG_</b> prefix, such as <b>RPMTAG_NAME</b>. Both variants can be used in a query format interchangeably.</p>
<p>See the tags documentation in <b>SEE ALSO</b> for more details.</p> <h3>Formats</h3>
<p>Each tag is printed in a specific output <i>FORMAT</i>. When no format is specified, the default <b>:string</b> is used which displays a bare-bones representation of the data. You can specify a different format by appending its name after a colon, for example:</p>
 <pre>%{INSTALLTIME:date}</pre> <p>This is useful for tags that are not stored in human-readable form, such as sizes, dates or signatures. Some formats allow for performing more complex transformations of the data, such as encoding it in base64 or wrapping it in JSON syntax.</p>
<p>The following formats are currently available:</p>

<table> <tr> <td><b>Name</b></td> <td><b>Description</b></td> </tr> <tr> <td><b>:armor</b></td> <td>Wrap a public key in ASCII armor</td> </tr> <tr> <td><b>:arraysize</b></td> <td>Display number of elements in array tags</td> </tr> <tr> <td><b>:base64</b></td> <td>Encode binary data using base64</td> </tr> <tr> <td><b>:date</b></td> <td>Use <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3) &quot;%c&quot; format</td> </tr> <tr> <td><b>:day</b></td> <td>Use <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3) &quot;%a %b %d %Y&quot; format</td> </tr> <tr> <td><b>:depflags</b></td> <td>Format dependency comparison operator</td> </tr> <tr> <td><b>:deptype</b></td> <td>Format dependency type</td> </tr> <tr> <td><b>:expand</b></td> <td>Perform macro expansion</td> </tr> <tr> <td><b>:fflags</b></td> <td>Format file flags</td> </tr> <tr> <td><b>:fstate</b></td> <td>Format file state</td> </tr> <tr> <td><b>:fstatus</b></td> <td>Format file verify status</td> </tr> <tr> <td><b>:hashalgo</b></td> <td>Display hash algorithm name</td> </tr> <tr> <td><b>:hex</b></td> <td>Format in hexadecimal</td> </tr> <tr> <td><b>:octal</b></td> <td>Format in octal</td> </tr> <tr> <td><b>:humaniec</b></td> <td>Human readable number (in IEC 80000) where K = 1024, M = 1048576, ...</td> </tr> <tr> <td><b>:humansi</b></td> <td>Human readable number (in SI) where K = 1000, M = 1000000, ...</td> </tr> <tr> <td><b>:json</b></td> <td>Wrap data in JSON</td> </tr> <tr> <td><b>:perms</b></td> <td>Format file permissions</td> </tr> <tr> <td><b>:pgpsig</b></td> <td>Display signature fingerprint and time</td> </tr> <tr> <td><b>:shescape</b></td> <td>Escape single quotes for use in a script</td> </tr> <tr> <td><b>:string</b></td> <td>Display string format (default)</td> </tr> <tr> <td><b>:tagname</b></td> <td>Display tag name</td> </tr> <tr> <td><b>:tagnum</b></td> <td>Display tag number</td> </tr> <tr> <td><b>:triggertype</b></td> <td>Display trigger suffix</td> </tr> <tr> <td><b>:vflags</b></td> <td>Format file verification flags</td> </tr> <tr> <td><b>:xml</b></td> <td>Wrap data in simple XML markup</td> </tr>
</table>
<p>Note that some formats are type specific, which means they can only be used with a specific tag type. If you attempt to use them with an incompatible type, RPM will replace them with a placeholder text. For example, the following query format will result in the output &quot;(not a number)&quot;:</p>
 <pre>%{NAME:date}</pre> <p>Similarly, if a tag is not present in the queried package, it will be replaced with the text &quot;(none)&quot;.</p> <h3>Width</h3>
<p>You can specify the minimum <i>WIDTH</i> of the data when printed, by placing a number in between the <b>%</b> and <b>{</b> characters, similarly to field width used in <b><a href="/docs/linux/man/3-printf/">printf</a></b>(3). Optionally, prefix the number with the minus sign to left-justify the text.</p> <h3>Iterators</h3>
<p>Tags pointing to arrays may be expanded to the individual elements by using <i>iterators</i>. An iterator is a query (sub-)format enclosed in square brackets that contains a placeholder for an array, for example:</p>
 <pre>[%{FILENAMES}\n]</pre> <p>RPM will loop through the enclosed array, outputting the (sub-)format each turn and substituting the placeholder with the current element. This example includes a newline character, which will result in one filename per line.</p>
<p>Multiple arrays may be placed into a single iterator. RPM will then iterate over all of them in lockstep, meaning that the first iteration will substitute each placeholder with its array's first element, the second iteration will use each array's second element, and so on. For example:</p>
 <pre>[%10{FILESIZES} %{FILENAMES}\n]</pre> <p>This is useful with <i>parallel</i> arrays that RPM keeps internally. These are sets of arrays where all elements at the same index correspond to each other. One can think of parallel arrays as table columns that can be arbitrarily rearranged. The above example will output a table of files and their sizes.</p>
<p>Sometimes, it is useful to combine an array with one or more scalars in the same iterator. This is possible since RPM internally treats all scalars as arrays of size one. However, iterators may only contain arrays of the same size, otherwise RPM will complain. To avoid that, you can &quot;lock&quot; an array so that only its first element is used in each iteration, by prefixing the tag with the equal sign, for example:</p>
 <pre>[%{=NAME} %{FILENAMES}\n]</pre> <p>This will produce an &quot;annotated&quot; file list where each filename is preceded by the name of the package that contains it.</p> <h3>Expressions</h3>
<p>Simple conditionals may be evaluated through query <i>expressions</i> in the form of</p>
 <pre>%|EXPR|</pre> <p>where <i>EXPR</i> is an expression.</p>
<p>The only type of expression currently supported is a C-like ternary operator for simple if/then/else conditions, which has the syntax</p>
 <pre>%|TAG?{PRESENT}:{ABSENT}|</pre> <p>where <i>PRESENT</i> and <i>ABSENT</i> are query formats that should be expanded if the queried package does and doesn't have the <i>TAG</i>, respectively. Thus, expressions can be nested.</p> <h2>EXAMPLES</h2> <h3>Example 1. Query commands</h3>
<p><b>rpm -qa --queryformat &quot;%-30{NAME} %{SIZE:humaniec}\n&quot;</b></p>
<p>Print a table of all installed package names and their human-readable sizes.</p>
<p><b>rpm -q --queryformat &quot;%{NAME} %{INSTALLTIME:date}\n&quot; fileutils</b></p>
<p>Print the <b>fileutils</b> package name followed by its installation date.</p>
<p><b>rpm -q --queryformat &quot;[%{FILEMODES:perms} %{FILENAMES}\n]&quot; rpm</b></p>
<p>Print all filenames owned by the <b>rpm</b> package, one per line, with each name preceded by a file permissions string similar to the long listing format of <b><a href="/docs/linux/man/1-ls/">ls</a></b>(1).</p>
<p><b>rpm -q --queryformat &quot;[%{REQUIRENAME} %{REQUIREFLAGS:depflags}</b> <b>%{REQUIREVERSION}\n]&quot; vlock</b></p>
<p>Print all capabilities on which the <b>vlock</b> package depends in the form of version comparisons, one per line, with the capability name and the required version as the left and right operand, respectively.</p>
<p><b>rpm -qa --queryformat &quot;%-30{NAME} %|PREINPROG?{ %{PREINPROG}}:{ no}|\n&quot;</b></p>
<p>Print a table of all installed package names in the left column and the program names used for their <b>prein</b> scriptlets (such as the default <b>/bin/sh</b>) in the right column, with the latter being <b>no</b> if the given package has no <b>prein</b> scriptlet.</p> <h3>Example 2. Command aliases</h3>
<p><i>/usr/lib/rpm/rpmpopt-VERSION</i></p>
<p>A <b><a href="/docs/linux/man/3-popt/">popt</a></b>(3) alias file used by <b><a href="/docs/linux/man/8-rpm/">rpm</a></b>(8) itself to implement various shorthand options (such as <b>--scripts</b>) with the help of query formats. Replace <i>VERSION</i> with the version of RPM installed on your system.</p> <h3>Example 3. Transaction scriptlets</h3>
<p>Print the exact file list of a package after its installation:</p>
 <pre>%post -q
for f in [%%{instfilenames} ]; do
    echo $f
done</pre> <p>Note that the trailing space inside the square brackets is required in order for the query format to be expanded to separate words that the <b>for</b> statement can loop over.</p>
<p>See <b>rpm-scriptlets</b>(7) for more information on scriptlets in general.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-rpm/">rpm</a></b>(8), <b>rpm-common</b>(8), <b>rpm-config</b>(5), <b>rpm-scriptlets</b>(7), <b>rpm-spec</b>(5), <b><a href="/docs/linux/man/3-popt/">popt</a></b>(3)</p>
<p><b>https://rpm.org/docs/latest/manual/tags</b> <br/>
</p>
