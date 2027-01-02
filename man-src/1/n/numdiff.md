---
title: "numdiff(1)"
name: "numdiff"
section: "1"
letter: "n"
url: "/docs/linux/man/1-numdiff/"
description: "numdiff – compare similar files with numeric fields"
---

<p>numdiff – compare similar files with numeric fields</p> <h2>DESCRIPTION</h2>
<p>Usage: numdiff <b>-h</b>|--help|-v|--version or</p>
<p>numdiff [-s IFS][-D DELIMS][-a THRVAL[:RANGE|:RANGE1:RANGE2]][-r THRVAL[:RANGE|:RANGE1:RANGE2]][-2][-F NUM][-# NUM][-P][-N][-I][-c CURRNAME][-d C1C2][-t C1C2][-g N1N2][-p C1C2][-n C1C2][-e C1C2][-i C1C2][-X 1:RANGE][-X 2:RANGE][-E][-U][-b][-V][-O[NUM]][--raw][-q][-S][-z 1:RANGE][-z 2:RANGE][-Z 1:RANGE][-Z 2:RANGE][-m][-H][-f[NUM]][-T][-B][-l PATH][-o PATH] FILE1 FILE2</p>
<p>Compare putatively similar files line by line and field by field, ignoring small numeric differences or/and different numeric formats.</p>
<p>RANGE, RANGE1 and RANGE2 stay for a positive integer value or for a range of integer values, like 1-, 3-5 or <b>-7</b>. The two arguments after the options are the names of the files to compare. The complete paths of the files should be given, a directory name is not accepted. The given paths cannot refer to the same file but one of them can be &quot;-&quot;, which refers to stdin.</p>
<p>Exit status: 1 if files differ, 0 if they are equal, <b>-1</b> (255) in case of error</p>
<p><b>-s</b>, <b>--separators</b>=<i>IFS</i></p>
<dl> 
 
<dd>Specify the set of characters to use as delimiters while splitting the input lines into fields (The default set of delimiters is space, tab and newline). If IFS is prefixed with 1: or 2:, use the given delimiter set only for the lines from the first or the second file respectively</dd>
</dl>
<p><b>-D</b>, <b>--delimiters</b>=<i>DELIMS</i></p>
<dl> 
 
<dd>Specify the set of strings to use as delimiters while splitting the input lines into fields (The default set of delimiters is space, tab and newline). If DELIMS is prefixed with 1: or 2:, use the given delimiter set only for the lines from the first or the second file respectively</dd>
</dl>
<p><b>-a</b>, <b>--absolute-tolerance</b>=<i>THRVAL[</i>:RANGE|:RANGE1:RANGE2]</p>
<dl> 
 
<dd>Set to THRVAL the maximum absolute difference permitted before two numeric fields are regarded as different (The default value is zero). If a RANGE is given, use the specified threshold only when comparing fields whose positions lie in RANGE. If both RANGE1 and RANGE2 are given and have the same length, then use the specified threshold when comparing a field of FILE1 lying in RANGE1 with the corresponding field of FILE2 in RANGE2</dd>
</dl>
<p><b>-r</b>, <b>--relative-tolerance</b>=<i>THRVAL[</i>:RANGE|:RANGE1:RANGE2]</p>
<dl> 
 
<dd>Set to THRVAL the maximum relative difference permitted before two numeric fields are regarded as different (The default value is zero). If a RANGE is given, use the specified threshold only when comparing fields whose positions lie in RANGE. If both RANGE1 and RANGE2 are given and have the same length, then use the specified threshold when comparing a field of FILE1 lying in RANGE1 with the corresponding field of FILE2 in RANGE2</dd>
</dl>
<p><b>-2</b>, <b>--strict</b></p>
<dl> 
 
<dd>Consider two numerical values as equal only if both absolute and relative difference do not exceed the respective tolerance threshold</dd>
</dl>
<p><b>-F</b>, <b>--formula</b>=<i>NUM</i></p>
<dl> 
 
<dd>Use the formula indicated by NUM to compute the relative errors. If 'NUM' is 0 use the classic formula. If 'NUM' is 1 compute the relative errors by considering the values in FILE1 as sample values. If 'NUM' is 2 compute the relative errors by considering the values in FILE2 as sample values.</dd>
</dl>
<p>-#, <b>--digits</b>=<i>NUM</i></p>
<dl> 
 
<dd>Set to NUM the number of digits in the significands used in multiple precision arithmetic</dd>
</dl>
<p><b>-P</b>, <b>--positive-differences</b></p>
<dl> 
 
<dd>Ignore all differences due to numeric fields of the second file that are less than the corresponding numeric fields in the first file</dd>
</dl>
<p><b>-N</b>, <b>--negative-differences</b></p>
<dl> 
 
<dd>Ignore all differences due to numeric fields of the second file that are greater than the corresponding numeric fields in the first file</dd>
</dl>
<p><b>-I</b>, <b>--ignore-case</b></p>
<dl> 
 
<dd>Ignore changes in case while doing literal comparisons</dd>
</dl>
<p><b>-c</b>, <b>--currency</b>=<i>CURRNAME</i></p>
<dl> 
 
<dd>Set to CURRNAME the currency name for the two files to compare. CURRNAME must be prefixed with 1: or 2: to specify the currency name only for the first or the second file</dd>
</dl>
<p><b>-d</b>, <b>--decimal-point</b>=<i>C1C2</i></p>
<dl> 
 
<dd>Specify the characters representing the decimal point in the two files to compare</dd>
</dl>
<p><b>-t</b>, <b>--thousands-separator</b>=<i>C1C2</i></p>
<dl> 
 
<dd>Specify the characters representing the thousands separator in the two files to compare</dd>
</dl>
<p><b>-g</b>, <b>--group-length</b>=<i>N1N2</i></p>
<dl> 
 
<dd>Specify the number of digits forming each group of thousands in the two files to compare</dd>
</dl>
<p><b>-p</b>, <b>--plus-prefix</b>=<i>C1C2</i></p>
<dl> 
 
<dd>Specify the (optional) prefixes for positive values used in the two files to compare</dd>
</dl>
<p><b>-n</b>, <b>--minus-prefix</b>=<i>C1C2</i></p>
<dl> 
 
<dd>Specify the prefixes for negative values used in the two files to compare</dd>
</dl>
<p><b>-e</b>, <b>--exponent-letter</b>=<i>C1C2</i></p>
<dl> 
 
<dd>Specify the exponent letters used in the two files to compare</dd>
</dl>
<p><b>-i</b>, <b>--imaginary-unit</b>=<i>C1C2</i></p>
<dl> 
 
<dd>Specify the characters representing the imaginary unit in the two files to compare</dd>
</dl>
<p><b>-X</b>, <b>--exclude</b>=<i>1</i>:RANGE</p>
<dl> 
 
<dd>Select the fields of the first file that have to be ignored</dd>
</dl>
<p><b>-X</b>, <b>--exclude</b>=<i>2</i>:RANGE</p>
<dl> 
 
<dd>Select the fields of the second file that have to be ignored</dd>
</dl>
<p><b>-E</b>, <b>--essential</b></p>
<dl> 
 
<dd>While printing the differences between the two compared files show only the numerical ones</dd>
</dl>
<p><b>-U</b>, <b>--dummy</b></p>
<dl> 
 
<dd>While printing the differences between the two compared files neglect all the numerical ones (dummy mode)</dd>
</dl>
<p><b>-b</b>, <b>--brief</b></p>
<dl> 
 
<dd>Suppress all messages concerning the differences discovered in the structures of the two files</dd>
</dl>
<p><b>-V</b>, <b>--verbose</b></p>
<dl> 
 
<dd>For every couple of lines which differ in at least one field print an header to show how these lines appear in the two compared files</dd>
</dl>
<p><b>-O</b>, <b>--overview</b>[=<i>NUM</i>]</p>
<dl> 
 
<dd>Display a side by side difference listing of the two files showing which lines are present only in one file, which lines are present in both files but with one or more differing fields, and which lines are identical. If 'NUM' is zero or is not specified, output at most 130 columns per line. If 'NUM' is a positive number, output at most 'NUM' columns per line. If 'NUM' is a negative number, do not output common lines and display at most -'NUM' columns per line.</dd>
</dl>
<p><b>--raw</b></p>
<dl> 
 
<dd>Display the differences between the two compared files in raw format (not very convenient for humans)</dd>
</dl>
<p><b>-q</b>, <b>--quiet</b>, <b>--silent</b></p>
<dl> 
 
<dd>Suppress all the standard output</dd>
</dl>
<p><b>-S</b>, <b>--statistics</b></p>
<dl> 
 
<dd>Add some statistics to the standard output</dd>
</dl>
<p><b>-z</b>, <b>--blur-if-numerical</b>=<i>1</i>:RANGE</p>
<dl> 
 
<dd>Select the fields of the first file that have to be blurred during the synchronization procedure only if they turn out to be numeric</dd>
</dl>
<p><b>-z</b>, <b>--blur-if-numerical</b>=<i>2</i>:RANGE</p>
<dl> 
 
<dd>Select the fields of the second file that have to be blurred during the synchronization procedure only if they turn out to be numeric</dd>
</dl>
<p><b>-Z</b>, <b>--blur-unconditionally</b>=<i>1</i>:RANGE</p>
<dl> 
 
<dd>Select the fields of the first file that have to be unconditionally blurred during the synchronization procedure</dd>
</dl>
<p><b>-Z</b>, <b>--blur-unconditionally</b>=<i>2</i>:RANGE</p>
<dl> 
 
<dd>Select the fields of the second file that have to be unconditionally blurred during the synchronization procedure</dd>
</dl>
<p><b>-m</b>, <b>--minimal</b></p>
<dl> 
 
<dd>During synchronization try hard to find a smaller set of changes</dd>
</dl>
<p><b>-H</b>, <b>--speed-large-files</b></p>
<dl> 
 
<dd>During synchronization assume large files and many scattered small changes</dd>
</dl>
<p><b>-f</b>, <b>--test-filter</b>[=<i>NUM</i>]</p>
<dl> 
 
<dd>Run only the filter and then show the results of its attempt to synchronize the two files. If 'NUM' is zero or is not specified, output at most 130 columns per line. If 'NUM' is a positive number, output at most 'NUM' columns per line. If 'NUM' is a negative number, do not output common lines and display at most -'NUM' columns per line.</dd>
</dl>
<p><b>-T</b>, <b>--expand-tabs</b></p>
<dl> 
 
<dd>Expand tabs to spaces in output while displaying the results of the synchronization procedure (meaningful only together with option <b>-O</b> or <b>-f</b>)</dd>
</dl>
<p><b>-B</b>, <b>--binary</b></p>
<dl> 
 
<dd>Treat both files as binary files (only meaningful under Doz/Windoz)</dd>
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
 
<dd>Show help message and predefined settings</dd>
</dl>
<p><b>-v</b>, <b>--version</b></p>
<dl> 
 
<dd>Show version number, Copyright, Distribution Terms and NO-Warranty</dd>
</dl> <h2>Default numeric format (for both files to compare):</h2>
<p>Currency name = &quot;&quot; <br/> Decimal point = `.' <br/> Thousands separator = `,' <br/> Number of digits in each thousands group = 3 <br/> Leading positive sign = `+' <br/> Leading negative sign = `-' <br/> Prefix for decimal exponent = `e' <br/> Symbol used to denote the imaginary unit = `i'</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2005, 2006, 2007, 2008, 2009, 2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017 Ivano Primi &lt;ivprimi@libero.it&gt; <br/> License GPLv3+: GNU GPL version 3 or later, see &lt;http://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>numdiff</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>numdiff</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info numdiff</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
