---

title: "csv2yapet(1)"
name: "csv2yapet"
section: "1"
letter: "c"
url: "/docs/linux/man/1-csv2yapet/"
description: "csv2yapet – convert CSV file to YAPET file"
---

<p>csv2yapet – convert CSV file to YAPET file</p> <h2>SYNOPSIS</h2>
<pre><code>csv2yapet [[-c] | [-h] | [-V]] | [[-p password] [-q] [-s separator]] src dst</code></pre><h2>DESCRIPTION</h2>
<p>Convert a CSV file <i>src</i> to an YAPET file <i>dst</i>. The default character for delimiting the fields is '<i>,</i>' (comma) unless specified otherwise on the command line by providing the <b>-s</b>.</p>
<p>Fields containing the field separator character have to be enclosed in double quotes (<i>&quot;</i>).</p>
<p>In order to convert a double quote character it has to be preceded by another double quote character.</p>
<p>The following table describes the fields of the source CSV file as expected by <b>csv2yapet</b>:</p>
<p><b>Table 1. Source File Format</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;">Column #</td> <td style="vertical-align: top;">YAPET Record Field</td> <td style="vertical-align: top;">Maximum size in bytes</td> </tr> <tr> <td style="vertical-align: top;">1</td> <td style="vertical-align: top;">Record Name</td> <td style="vertical-align: top;">127</td> </tr> <tr> <td style="vertical-align: top;">2</td> <td style="vertical-align: top;">Host Name</td> <td style="vertical-align: top;">255</td> </tr> <tr> <td style="vertical-align: top;">3</td> <td style="vertical-align: top;">User Name</td> <td style="vertical-align: top;">255</td> </tr> <tr> <td style="vertical-align: top;">4</td> <td style="vertical-align: top;">Password</td> <td style="vertical-align: top;">255</td> </tr> <tr> <td style="vertical-align: top;">5</td> <td style="vertical-align: top;">Comment</td> <td style="vertical-align: top;">511</td> </tr>
</table>
 <h2>OPTIONS</h2>
<p>The following options are supported:</p>
<p><b>-c</b></p>
<p>Show copyright.</p>
<p><b>-h</b></p>
<p>Show help.</p>
<p><b>-V</b></p>
<p>Show version.</p>
<p><b>-p</b> <i>password</i></p>
<p>The password to be used to encrypt the YAPET file. If <b>csv2yapet</b>is invoked without this option, it will prompt for the password on the standard input.</p>
<p><b>-q</b></p>
<p>Enable the quiet mode. No details about errors are reported.</p>
<p><b>-s</b> <i>separator</i></p>
<p>Change the default field separator '<i>,</i>' (comma) to the single character <i>separator</i>.</p>
<p><i>src</i></p>
<p>The source CSV file to be converted.</p>
<p><i>dst</i></p>
<p>The resulting YAPET file holding the content of <i>src</i> encrypted. This file must not exist prior to the conversion process, else <b>csv2yapet</b> will not start the conversion and abort.</p>  <h2>AN EXAMPLE OF A CSV FILE ACCEPTED BY <b>CSV2YAPET</b>.</h2>
<p>The following example shows an excerpt of a CSV file as accepted for conversion by <b>csv2yapet</b>.</p>
<p>As the second line shows, fields can be blank but the separator may not be omitted.</p>
 <pre>ssh host,host.example.org,johndoe,secret,Linux machine
mail account,imap.email.org,john_doe,secret,</pre> <h3>An example of a CSV file accepted by <b>csv2yapet</b> using double quotes.</h3>
<p>The following example shows an excerpt of a CSV file as accepted for conversion by <b>csv2yapet</b>.</p>
<p>The first line demonstrates how to double quote fields containing the separator character. The second line shows how to literally convert double quote characters.</p>
 <pre>&quot;ssh, ftp, and http server&quot;,server.example.org,johndoe,secret,Linux machine
mail account,imap.email.org,john_doe,secret,&quot;John &quot;&quot;the Unknown&quot;&quot; Doe&quot;</pre> <h2>EXIT STATUS</h2>
<p><b>0</b></p>
<p>No error.</p>
<p><b>1</b></p>
<p>Error while parsing command line argument.</p>
<p><b>2</b></p>
<p>The passwords provided on the standard input do not match.</p>
<p><b>3</b></p>
<p>The destination file <i>dst</i> already exists.</p>
<p><b>4</b></p>
<p>An unexpected error occurred.</p> <h2>BUGS</h2>
<p>Please report bugs to <i></i> &lt;https://github.com/RafaelOstertag/yapet/issues&gt;.</p> <h2>AUTHORS</h2>
<p>Rafael Ostertag <i></i> &lt;rafi@guengel.ch&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-yapet/">yapet</a></b>(1), <b><a href="/docs/linux/man/1-yapet2csv/">yapet2csv</a></b>(1)</p>
