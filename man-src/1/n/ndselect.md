---
title: "ndselect(1)"
name: "ndselect"
section: "1"
letter: "n"
url: "/docs/linux/man/1-ndselect/"
description: "ndselect – select lines and fields for numdiff"
---

<p>ndselect – select lines and fields for numdiff</p> <h2>DESCRIPTION</h2>
<p>Usage: ndselect <b>-h</b>|--help|-v|--version or</p>
<p>ndselect [-b N][-e N][-s N][-F N][-L N][-I N][-S IFS][-D DELIMS][-O OSEP][-x][-l PATH][-o PATH] [FILE]</p>
<p>Print to standard output a subset of lines and fields from a given file.</p>
<p>The argument after the options is the name of the file to read from. The complete path of the file should be given, a directory name is not accepted. If no input file is specified, the program reads from the standard input.</p>
<p>Exit status: 0 in case of normal termination, <b>-1</b> (255) in case of error</p>
<p><b>-b</b>, <b>--beginning</b>, <b>--start</b>=<i>N</i></p>
<dl> 
 
<dd>Set to N the number of the first line to print (The default behavior is to start with line number 1)</dd>
</dl>
<p><b>-e</b>, <b>--end</b>=<i>N</i></p>
<dl> 
 
<dd>Set to N the number of the last line that can be printed (The default behavior is to arrive till to the end of the file)</dd>
</dl>
<p><b>-s</b>, <b>--step</b>=<i>N</i></p>
<dl> 
 
<dd>Set to N the increment to use when selecting the lines to print (The default value for the increment is 1)</dd>
</dl>
<p><b>-F</b>, <b>--first-field</b>=<i>N</i></p>
<dl> 
 
<dd>Set to N the number of the first field to print (The default behavior is to start with field number 1)</dd>
</dl>
<p><b>-L</b>, <b>--last-field</b>=<i>N</i></p>
<dl> 
 
<dd>Set to N the number of the last field that can be printed (The default behavior is to arrive till to the end of every line)</dd>
</dl>
<p><b>-I</b>, <b>--increment</b>=<i>N</i></p>
<dl> 
 
<dd>Set to N the increment to use when selecting the fields to print (The default value for the increment is 1)</dd>
</dl>
<p><b>-S</b>, <b>--separators</b>=<i>IFS</i></p>
<dl> 
 
<dd>Specify the set of characters to use as delimiters while splitting the input lines into fields (The default set of delimiters is space, tab and newline)</dd>
</dl>
<p><b>-D</b>, <b>--delimiters</b>=<i>DELIMS</i></p>
<dl> 
 
<dd>Specify the set of strings to use as delimiters while splitting the input lines into fields (The default set of delimiters is space, tab and newline)</dd>
</dl>
<p><b>-O</b>, <b>--output-separator</b>=<i>OSEP</i></p>
<dl> 
 
<dd>Specify the string to use as separator while writing the selected fields to the standard output (The default behavior consists in reusing</dd> 
 
<dd>the delimiters found in the input lines)</dd>
</dl>
<p><b>-x</b>, <b>--omit-empty-lines</b></p>
<dl> 
 
<dd>Do not print empty lines</dd>
</dl>
<p><b>-l</b>, <b>--warnings-to</b>=<i>PATH</i></p>
<dl> 
 
<dd>Redirect warning and error messages from stderr to the indicated file</dd>
</dl>
<p><b>-o</b>, <b>--output</b>=<i>PATH</i></p>
<dl> 
 
<dd>Redirect output from stdout to the indicated file</dd>
</dl>
<p><b>-h</b>, <b>--help</b></p>
<dl> 
 
<dd>Show this help message</dd>
</dl>
<p><b>-v</b>, <b>--version</b></p>
<dl> 
 
<dd>Show version number, Copyright, Distribution Terms and NO-Warranty</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright © 2005, 2006, 2007, 2008, 2009, 2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017 Ivano Primi &lt;ivprimi@libero.it&gt; License GPLv3+: GNU GPL version 3 or later, see &lt;http://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>ndselect</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>ndselect</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info numdiff</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
