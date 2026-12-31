---

title: "yapet2csv(1)"
name: "yapet2csv"
section: "1"
letter: "y"
url: "/docs/linux/man/1-yapet2csv/"
description: "yapet2csv – convert YAPET file to CSV file"
---

<p>yapet2csv – convert YAPET file to CSV file</p> <h2>SYNOPSIS</h2>
<pre><code>yapet2csv [[-c] [-h] [-V]] | [[-H] | [-p password] | [-q] [-s separator]] src dst</code></pre><h2>DESCRIPTION</h2>
<p>Convert a YAPET file to a CSV file. The source file specified by <i>src</i> will not be modified.</p>
<p>The resulting CSV file <i>dst</i> has the following format:</p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;">Column #</td> <td style="vertical-align: top;">YAPET record field</td> </tr> <tr> <td style="vertical-align: top;">1</td> <td style="vertical-align: top;">Record Name</td> </tr> <tr> <td style="vertical-align: top;">2</td> <td style="vertical-align: top;">Host Name</td> </tr> <tr> <td style="vertical-align: top;">3</td> <td style="vertical-align: top;">User Name</td> </tr> <tr> <td style="vertical-align: top;">4</td> <td style="vertical-align: top;">Password</td> </tr> <tr> <td style="vertical-align: top;">5</td> <td style="vertical-align: top;">Comment</td> </tr>
</table>
 <h2>OPTIONS</h2>
<p><b>-h</b></p>
<p>Show help.</p>
<p><b>-c</b></p>
<p>Show copyright.</p>
<p><b>-V</b></p>
<p>Show version.</p>
<p><b>-H</b></p>
<p>Add header line to CSV file.</p>
<p><b>-p</b></p>
<p>Use the master password <i>password</i> provided to decrypt <i>src</i>. The use of this option is not recommended for security reasons. By default, <b>yapet2csv</b> prompts for the master password.</p>
<p><b>-q</b></p>
<p>Do not produce verbose output, except for error messages. By default, <b>yapet2csv</b> will print a period for each converted password record to stdout.</p>
<p><i>src</i></p>
<p>Source YAPET fiel name which will be converted to CSV and stored in <i>dst</i>. If the file path does not end in <i>.pet</i>, <b>yapet2csv</b> will append <i>.pet</i> to the operand.</p>
<p><i>dst</i></p>
<p>Pathname where the converted YAPET file will be stored. The file must not exist prior to invoking <b>yapet2csv</b>.</p> <h2>EXIT STATUS</h2>
<p><b>0</b></p>
<p>Successful completion.</p>
<p><b>1</b></p>
<p>Error while parsing command line arguments.</p>
<p><b>2</b></p>
<p>File <i>dst</i> already exists.</p>
<p><b>3</b></p>
<p>An error occurred.</p> <h2>BUGS</h2>
<p>Please report bugs to <i></i> &lt;https://github.com/RafaelOstertag/yapet/issues&gt;.</p> <h2>AUTHORS</h2>
<p>Rafael Ostertag <i></i> &lt;rafi@guengel.ch&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-yapet/">yapet</a></b>(1), <b><a href="/docs/linux/man/1-csv2yapet/">csv2yapet</a></b>(1)</p>
