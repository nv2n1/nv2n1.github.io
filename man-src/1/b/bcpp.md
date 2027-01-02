---
title: "bcpp(1)"
name: "bcpp"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bcpp/"
description: "bcpp – make C++ beautifier"
---

<p><b>bcpp</b> - make C++ beautifier</p> <h2>SYNOPSIS</h2>
<pre><code>bcpp [options] [files]
cb++ [files]</code></pre><h2>DESCRIPTION</h2>
<p>This program enables a user to reformat certain elements of a C, or C++ source code. This helps if one person's code is a little unreadable, or has been indented to a style that you dislike. Using this program will hopefully help in re-styling the code so that it closely meets your style. However, due to the many styles of C(++) that can be coded, there are limits to how well this program will handle the source code, and resulting re-formatted source.</p>
<p>The following are a list of features implemented:</p>
<ul> <li>Reposition comments at certain locations.</li> <li>Remove non-printable characters not contained within quotes.</li> <li>Convert non-printable characters within quotes to octal/character notation.</li> <li>Re-space line spacing between functions.</li> <li>Trim trailing spaces from all lines, as well as leading and trailing blank lines from the file.</li> <li>Reposition opening braces to Kernighan/Ritchie style, or to Pascal style.</li> <li>Use of tabs, or spaces in indenting.</li> <li>Indention of single line code, according to certain C condition statements, including embedded SQL statements.</li>
</ul> <h3>Operation</h3>
<p>Operation of the program is via the command line (CLI), and with help from a configuration file you can define your format requirements. Basically each command directive starts with a dash &quot;-&quot; followed my the command name. If another parameter is need for the command, the parameter is added after the command, and separated with a space (i.e., bcpp -fi input.cpp).</p>
<p>N.B: Do not enter bcpp.exe on its own to find its command help, use bcpp -?, or bcpp -h. This is due to the input redirection from the O/S. Keeping to Unix CLI convention, a string that is read from the CLI and does not have a command directive is considered a input file. If there are two such occurrences on the command line, the precedence will be input file first, and output file second (i.e., bcpp infile.cpp outfile.cpp -lg), a third such occurrence will generate a error message.</p>
<p>If no output file is presented, its assumed output is via the standard output. This automatically turns off program output. Parameters entered on the command line will override parameters that have been read from the configuration file.</p>
<p>Example:</p>
<pre>     bcpp -fi input.cpp -f 2 -qb 5 -na -no -cc 60 &gt; output.cpp</pre>
<p>Synopsis</p>
<p> <br/> -fi input.cpp Input file = input.cpp <br/> -f 2 Function spacing = 2 <br/> -qb 2 Internal Queue Buffer = 5 <br/> -na Remove non-ascii chars <br/> -no Suppress program output <br/> -cc 60 Comments that appear on same line as <br/> code will be placed in column 60. <br/> &gt; output.cpp Output of program is redirected to <br/> &quot;output.cpp&quot;</p>
<p>A configuration file can be used to specify most of the non- changing elements in reformatting of code. The configuration file consists of some fairly lengthy words that are used to explain the output style of the code. However setting these parameters is very easy, they basically consist of two types, Boolean, or Integer types. Using your favorite text editor, you can change the following within the configuration file ...</p>
<p>The following parameters will be contained within the configuration file (default is bcpp.cfg). The program will attempt to read the default configuration file at the program source (i.e., which path bcpp was run). Using the -fnc option you can define a custom configuration file name, and path from the CLI.</p> <h3>Data Types</h3>
<ul> <li>Integer Type Ranges : 0 - 5000</li> <li>Boolean Type Ranges : On, Yes, or Off, No</li>
</ul> <h3>Parameters</h3>
<dl> 
<dt>Function_Spacing : Integer</dt> 
<dd>This parameter specifies how many lines separate two functions. <p>e.g., <br/> function_spacing = 2</p> <p>CLI <br/> -f 2</p> </dd> 
<dt>Use_Tabs: Boolean</dt> 
<dd>Specifies whether to use tabs in indenting code. <p>e.g., <br/> use_tabs = no</p> <p>CLI <br/> -t (Turn tabs on, default uses spaces) <br/> -s (Use tabs for indenting)</p> </dd> 
<dt>Indent_Spacing : Integer</dt> 
<dd>Specifies how many spaces to indent. This parameter also sets the width of tabs. Bcpp considers the width of a tab to be the same as the width of an indent. <p>E.G. <br/> indent_spacing = 4</p> <p>CLI <br/> -i 4</p> </dd> 
<dt>Comments_With_Code : Integer</dt> 
<dd>Defines the column in which comments that appear after code on a line will be placed. <p>e.g., <br/> comments_with_code = 50</p> <p>CLI <br/> -cc 50</p> </dd> 
<dt>Comments_With_Nocode : Integer</dt> 
<dd>Defines the column in which comments that appear in a line will be placed. <p>e.g., <br/> comments_with_nocode = 0</p> <p>CLI <br/> -nc 0</p> </dd> 
<dt>Indent_Preprocessor: Boolean</dt> 
<dd>If true, bcpp will indent preprocessor lines to the indention of the C(++) code. If false, preprocessor lines will be in the first column. Unrecognized (i.e., nonstandard) preprocessor lines are always put into the first column.</dd> 
<dt>Indent_Exec_Sql: Boolean</dt> 
<dd>If true, bcpp looks for embedded SQL statements (e.g., EXEC SQL), and formats them specially.</dd> 
<dt>Keep_Comments_With_Code : Boolean</dt> 
<dd>This option overrides the &quot;Comments_With_Code&quot; option. Setting this option On will make comments which do not fit as inline comments append to the code anyway.</dd> 
<dt>Leave_Comments_NoCode : Boolean</dt> 
<dd>This option overrides the &quot;Comments_With_Nocode&quot; option. Setting this option On will indent comments that do not occur on the same line as code to the same indention as code. <p>e.g., <br/> leave_comments_nocode = on</p> <p>CLI <br/> -nlcnc (Turn off Leave_Comments_NoCode) <br/> -ylcnc (Turn on Leave_Comments_NoCode)</p>  </dd> 
<dt>NonAscii_Quotes_To_Octal : Boolean</dt> 
<dd>Use this option to change non-ASCII (non-printable) chars to octal notation if they lie within quotes. This parameter does not take effect unless either the Ascii_Chars_Only or Leave_Graphic_Chars parameters have been set. <p>e.g., <br/> NonAscii_Quotes_to_Octal = no</p> <p>CLI <br/> -nq (Turn off non-ascii chars in quotes to octal) <br/> -yq (Turn on non-ascii chars in quotes to octal)</p> </dd> 
<dt>Leave_Graphic_Chars : Boolean</dt> 
<dd>Setting this parameter to yes will strip non-printable characters from the source file, but leave any characters that are IBM graphics alone. Any non-printable characters that lie within quotes will be transformed into octal/character notation, if NonAscii_Quotes_To_Octal parameter is set to True. <p>E.G. <br/> leave_graphic_chars = yes</p> <p>CLI <br/> -lg</p>  </dd> 
<dt>Ascii_Chars_Only : Boolean</dt> 
<dd>Setting this parameter to yes will strip any non-printable, non-ASCII characters from the input file. Any non-printable characters that lie within quotes will be transformed into octal/character notation if NonAscii_Quotes_To_Octal is set to True. Comment out this parameter if you are using Leave_Graphic_Chars parameter, as this parameter will override it. <p>e.g., <br/> ascii_chars_only = yes</p> <p>CLI <br/> -na (Do not remove non-ASCII characters) <br/> -ya (Yes remove non-ASCII characters)</p>  </dd> 
<dt>Place_Brace_On_New_Line : Boolean</dt> 
<dd>When set to 'on' bcpp will place opening braces on new lines (&quot;Pascal&quot; style C coding), when set to 'off' bcpp will use &quot;K&amp;R&quot; style C coding. <p>Pascal style C coding: <br/> if (condition) <br/> { <br/> statements; <br/> }</p> <p>K&amp;R style C coding: <br/> if (condition) { <br/> statements; <br/> }</p> <p>e.g., <br/> place_brace_on_new_line = on</p> <p>CLI <br/> -bnl (on ) <br/> -bcl (off)</p> </dd> 
<dt>Program_Output : Boolean</dt> 
<dd>This parameter will stop output from the program corrupting output that may exit from the program via the standard output. If this parameter is set to off/no then no output is generated from the program, unless an error is encountered. The standard error is used to display any errors encountered while processing. <p>E.G <br/> program_output = off</p> <p>CLI <br/> -no (default is generate output if possible, this will <br/> force output off) <br/> -yo (turn on program output if possible)</p> </dd> 
<dt>Queue_Buffer : Integer</dt> 
<dd>Specifies what the internal memory requires will be in size of the line processing buffer. This is used for open brace relocation in Kernighan/Ritchie style. Extending this buffer to large amounts of memory will slow processing on small machines. <p>e.g., <br/> Queue_Buffer = 2</p> <p>CLI <br/> -qb 2</p> </dd> 
<dt>; : Not Applicable</dt> 
<dd>Placing a semicolon in front of text makes everything after the semicolon a comment.</dd> 
<dt>Backup_File : Boolean</dt> 
<dd>This option will backup the input file to a file with the extension &quot;.bac&quot; and overwrite the input file with the reformatted version. <p>e.g., <br/> backup_file = yes</p> <p>CLI <br/> -yb (yes, backup input file if possible) <br/> -nb (no, do not backup input file)</p> </dd>
</dl> <h3>Loading Configuration File : CLI only</h3>
<p>Bcpp implements a configuration setting to allow custom file selection from a specific path/file defined by a user.</p>
<p>e.g., <br/> bcpp input.cpp -yb (read bcpp.cfg configuration file <br/> before processing CLI options)</p>
<p> <br/> bcpp -fnc /bin/bcpp.cfg (load configuration file at <br/> said location)</p>
<p>CLI <br/> -fnc (use user defined)</p>
<dl> 
<dt>Input File Name : CLI only</dt> 
<dd>This option directs bcpp to read data at a given path, and file name. <p>E.G <br/> bcpp -fi input.cpp &gt; output.cpp</p> <p>CLI <br/> -fi</p> </dd> 
<dt>Output File Name : CLI only</dt> 
<dd>This defines the output file name that data is to be written to. <p>e.g., <br/> Has to be like this, (in DOS, at least):</p> <p> <br/> bcpp -fo output.cpp &lt; input.cpp</p> <p>ClI <br/> -fo</p> </dd> 
<dt>Online Help : CLI only</dt> 
<dd>Some online help which is brief but to the point exists within the program. The help lists all of the CLI commands available within the program. <p>E.G bcpp -h</p> <p>CLI bcpp -? <br/> bcpp -h</p> </dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>If you enter a command/parameter incorrectly within the configuration file, upon the executable program reading it, the program will generate a error message along with its line number.</p> <h3>Configuration File Processing</h3>
<p>The following is an explanation of error messages that may occur while reading parameters within the configuration file.</p> <dl> 
<dt>Syntax Error After Key Word :</dt> 
<dd>Error occurs because the character/word after a parameter was incorrect, or expected another keyword (e.g =, Yes, No, On, Off)</dd> 
<dt>Range Error :</dt> 
<dd>Error occurs when integer parameters have a invalid numeric setting (i.e., A number is not within 0 - 5000).</dd> 
<dt>Expected Numeric Data :</dt> 
<dd>This error occurs when alpha-numeric data is in place of numeric data for integer type parameters.</dd> 
<dt>Cannot Decipher :</dt> 
<dd>The parameter at said line is not valid (i.e., not recognizable).</dd>
</dl> <p>If any errors have occurred after reading the configuration file; the user is prompted with a [y/n] continuation prompt to either fix the configuration error(s) before processing, or continue with current set parameters.</p> <h3>Input File Processing</h3> <dl> 
<dt>Memory Allocation Failed :</dt> 
<dd>The program was unable to allocate memory to process data. This error will stop processing of data.</dd> 
<dt>Error In Line Construction</dt> 
 
<dt>Expected Some Sort Of Code ! Data Type = ? :</dt> 
<dd>This error is generated within the line construction process. The decoded line from the input file may be too indecipherable for this program. Find the line in the input file, and see if it can be altered so that processing can continue.</dd>
</dl> <h2>BUGS</h2>
<p>This section highlights certain areas within code where bcpp will fail to reconstruct the output code to the desired style (although it may still be able to compile).</p>
<ul> <li>All code that is fed through this program should be in a compilable state. This means that there should be closing braces that cancel out opening braces. Bcpp does no syntax checking at all upon the code, but reformats it according to open, closing braces, and a handful of key words for single line indentation.</li> <li>There is also a limitation on how far the movement of open braces can be processed. This is due to the current design of the program (this can fixed easily by extending the internal queue buffer size), memory requirements, processing speed. Dynamic memory allocation is used extensively throughout the program, and may exceed current limits if certain conditions arise. <p>The example shows that the movements of the brace from the new line to the above code line will not take place as it would be out of scope for the program if the internal queue buffer is limited to 2 lines in size.</p> <p> <br/> Example of brace movement scope:</p> <p> <br/> if (a == b) <br/> // Brace will not be re-positioned <br/> { <br/> b = c; <br/> }</p> <p> <br/> if (a == b) // Brace will be re-positioned <br/> { <br/> b = c; <br/> }</p> <p> <br/> End Result</p> <p> <br/> if (a == b) <br/> // Brace will not be re-positioned <br/> { <br/> b = c; <br/> }</p> <p> <br/> if (a == b){ // Brace will be re-positioned <br/> b = c; <br/> }</p> </li> <li>There is a constraint that a single line of code should only have one type of comment. If there are both C, and C++ existing on the same line then the line construction phase of the program will become confused, and generate a error message. The following line will produce a Line Construction Error message. <p>Example of multiple comments.</p> <p> <br/> /* C Comment */ a = b; // C++ Comment</p> <p>The above line will generate an error. Remedy this by removing one type of comment, combine them, or place one on a new line.</p> </li>
</ul> <h2>AUTHORS</h2>
<p>Written By Steven De Toni December 1995 <br/> Updated by Thomas Dickey 1997-2024</p>
<p>You can contact Steven De Toni via various online networks:</p>
<p> <br/> Internet Address <br/> tge@midland.co.nz <br/> steve@alpha.ocbbs.gen.nz</p>
<p> <br/> Net Mail Via Fido-Net (Dog Net) <br/> Steven De Toni, <br/> &quot;The Great Escape&quot;, <br/> Hamilton, <br/> New Zealand</p>
<p> <br/> Demi-Monde New Zealand National Mail Net Work <br/> (see Dog Net)</p>
<p>If all else fails, send snail mail to:</p>
<p> <br/> 17 Garden Heights Ave, <br/> Melville, <br/> Hamilton, <br/> New Zealand</p>
<p>Thomas Dickey can be reached at</p>
<p> <br/> dickey@invisible-island.net</p>
<p>Special thanks goes out to Glyn Webster for proof reading my manual, and testing my program.</p>
<p>Thanks to Justin Slootsky for his input, and changes for this version.</p>
