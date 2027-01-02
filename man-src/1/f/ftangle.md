---
title: "ftangle(1)"
name: "ftangle"
section: "1"
letter: "f"
url: "/docs/linux/man/1-ftangle/"
description: "ftangle,fweave – WEB processors for C, C++, Fortran, Ratfor, and TeX"
---

<p>ftangle,fweave – WEB processors for C, C++, Fortran, Ratfor, and TeX</p> <h2>SYNOPSIS</h2>
<pre><code>ftangle -|
| [[-option] ...] src_file[.web] [change_file[.ch]]
fweave --|</code></pre><h2>DESCRIPTION</h2>
<p>(This man page is obsolete and is no longer maintained; please see `info fweb' for up-to-date and detailed tree-structured information.)</p>
<p><b>FWEB</b> is an extension of Knuth's <b>WEB</b> system to handle the languages C, C++, Fortran (both Fortran-77 and Fortran-90), Ratfor, and TeX. The philosophy of <b>WEB</b> and all details about using FWEB may be found in the user manual <b>fweb.tex,</b> available on-line as the <b>texinfo</b> (GNU hypertext system) entry <b>`info FWEB'.</b> See also</p>

<p><b>http://w3.pppl.gov/~krommes/fweb_toc.html.</b></p>
<p>An <i>initialization file </i>named <b>.fweb</b> (Unix systems) or <b>fweb.ini</b> (personal computers) may be placed in your home directory. (For Unix systems, that is the value of <b>$HOME.</b> The name can be overridden by the environment variable <b>FWEB_INI.)</b> In this file can be placed any option that is allowed on the command line (one option per line). If the option begins with a hyphen, it is processed before the command line; if it begins with an ampersand, it is processed after the command line (rarely necessary); if it begins with neither, it is interpreted as a file name and processed after the command line.</p>
<p>A <i>style file</i> patterned after the utility <b>makeindex</b> and named <b>fweb.sty</b> may be placed in your current directory. (The directory can be overridden by the environment variable <b>FWEB_STYLE_DIR.)</b> This file is used to customize the appearance of the index and many other parameters controlling the operation of the processors. See the documentation for detailed discussion.</p>
<p>The following list just provides a very brief summary of the command-line options. Please refer to the texinfo entry for more details.</p>
<p><small>FWEB Options</small></p>
<dl> 
<dt><b>filename</b></dt> 
<dd>The first file name identifies the <b>FWEB</b> source file. (If the name does not contain a period, the extension <b>.web</b> is added automatically.) If a second file name is present, it identifies the change file. (If that name does not contain a period, the extension <b>.ch</b> is added automatically.) For an alternative approach to processing extensions, see the -e option.</dd> 
<dt><b>-1</b></dt> 
<dd>Turn on brief debugging mode for <b>FWEAVE.</b></dd> 
<dt><b>-2</b></dt> 
<dd>Turn on verbose debugging mode for <b>FWEAVE.</b></dd> 
<dt><b>-@</b></dt> 
<dd>Display information about control codes.</dd> 
<dt><b>-A</b></dt> 
<dd>Turn on ASCII translations.</dd> 
<dt><b>-B</b></dt> 
<dd>Turn off audible beeps.</dd> 
<dt><b>-b</b></dt> 
<dd>Number <b>do</b> and <b>if</b> blocks in woven Fortran and Ratfor output.</dd> 
<dt><b>-C<i>n</i></b></dt> 
<dd>Set the color mode to <i>n</i>, where <i>n</i> is 0 (no color), 1 (ANSI color), 2 (bilevel), 3 (trilevel), or 4 (user-defined).</dd> 
<dt><b>-c</b></dt> 
<dd>Set the global language to C.</dd> 
<dt><b>-c++</b></dt> 
<dd>Set the global language to C++.</dd> 
<dt><b>-D<i>[letters]</i></b></dt> 
<dd>Display information about reserved words of the current language (beginning with <i>[letters]</i> <i>if present).</i></dd> 
<dt><b>-d<i>[nnnnn]</i></b></dt> 
<dd>Convert unnumbered <b>do...enddo</b> constructions to standard Fortran.</dd> 
<dt><b>-E<i>c</i></b></dt> 
<dd>Change the delimiter of a file-name extension to <i>c.</i></dd> 
<dt><b>-e</b></dt> 
<dd>Turn on automatic file-name completion, using the style-file parameters <b>ext.web, ext.ch, ext.hweb,</b> and <b>ext.hch.</b></dd> 
<dt><b>-F</b></dt> 
<dd>Compare output files with old versions.</dd> 
<dt><b>-f</b></dt> 
<dd>Turn off module references for functions, macro names, etc.</dd> 
<dt><b>-H</b></dt> 
<dd>Scan #include files for typedef and/or class declarations.</dd> 
<dt><b>-h</b></dt> 
<dd>A brief message about where to get help.</dd> 
<dt><b>-I<i>directory</i></b></dt> 
<dd>Append a directory to the list of directories to be searched for include files.</dd> 
<dt><b>-i</b></dt> 
<dd>Read include files named by the <b>@I</b> command, but don't print contents.</dd> 
<dt><b>-i!</b></dt> 
<dd>Don't even read include files named by the <b>@I</b> command.</dd> 
<dt><b>-j</b></dt> 
<dd>Inhibit multiple includes of the same file.</dd> 
<dt><b>-k</b></dt> 
<dd>Recognize lower-case versions of Fortran/Ratfor I/O keywords such as BLOCKSIZE.</dd> 
<dt><b>-L<i>l</i></b></dt> 
<dd>Select language <i>l.</i></dd> 
<dt><b>-l<i>[mmm[:nnn]]</i></b></dt> 
<dd>Echo the input lines between <i>mmm</i> and <i>nnn.</i></dd> 
<dt><b>-m<i>id[=text]</i></b></dt> 
<dd>Define an <b>FWEB</b> macro.</dd> 
<dt><b>-m4</b></dt> 
<dd>Understand (for formatting purposes) the commands of the <b>m4</b> preprocessor.</dd> 
<dt><b>-m;</b></dt> 
<dd>Automatically append pseudo-semicolons to the end of <b>WEB</b> macro definitions. <i>(Not recommended.)</i></dd> 
<dt><b>-n</b></dt> 
<dd>Set the global language to Fortran-77.</dd> 
<dt><b>-n9</b></dt> 
<dd>Set the global language to Fortran-90.</dd> 
<dt><b>-n;</b></dt> 
<dd>For Fortran-77, supply semicolons automatically (default).</dd> 
<dt><b>-n:</b></dt> 
<dd>In Fortran, place statement labels on separate lines.</dd> 
<dt><b>-nb</b></dt> 
<dd>Number the <b>do's</b> and <b>if's</b> in Fortran.</dd> 
<dt><b>-nC</b></dt> 
<dd>Throw away all commet lines.</dd> 
<dt><b>-np</b></dt> 
<dd>Print semicolons in woven Fortran output.</dd> 
<dt><b>-n\</b></dt> 
<dd>Use free-form syntax for Fortran-90; continue lines with backslashes.</dd> 
<dt><b>-n&amp;</b></dt> 
<dd>As above, but continue lines with ampersands.</dd> 
<dt><b>-n/</b></dt> 
<dd>In Fortran, make <b>'//'</b> denote the start of a short comment instead of concatenation. (Use <b>''</b> for concatenation.)</dd> 
<dt><b>-n!</b></dt> 
<dd>In Fortran, make <b>'!'</b> denote the start of a short comment instead of the logical negation.</dd> 
<dt><b>-n)</b></dt> 
<dd>In Fortran, reverse array indices.</dd> 
<dt><b>-o</b></dt> 
<dd>Turn off <b>FWEAVE's</b> mechanisms for overloading operators.</dd> 
<dt><b>-P<i>letter</i></b></dt> 
<dd>Select the TeX processor, where <i>letter</i> is either <b>'T'</b> for <b>TeX</b> or <b>'L'</b> for <b>LaTeX.</b> The default is LaTeX. <i>Note well that Plain TeX is no longer supported!</i></dd> 
<dt><b>-p<i>styleentry</i></b></dt> 
<dd>Buffer up a style-file entry, to be processed just before the local style file is read.</dd> 
<dt><b>-r</b></dt> 
<dd>Set the global language to Ratfor-77.</dd> 
<dt><b>-r9</b></dt> 
<dd>Set the global language to Ratfor-90.</dd> 
<dt><b>-rb</b></dt> 
<dd>Number the <b>do's</b> and <b>if's</b> in Ratfor.</dd> 
<dt><b>-rk<i>[letters]</i></b></dt> 
<dd>Suppress comments about particular Ratfor statement expansions.</dd> 
<dt><b>-rK<i>[letters]</i></b></dt> 
<dd>Include comments about particular Ratfor statement expansions.</dd> 
<dt><b>-r;</b></dt> 
<dd>For Ratfor, turn on the auto-semi mode and assume the ``obviously continued'' syntax. <i>(Not recommended.)</i></dd> 
<dt><b>-r/</b></dt> 
<dd>In Ratfor, make <b>'//'</b> denote the start of a short comment instead of concatenation. (Use <b>''</b> for concatenation.)</dd> 
<dt><b>-r!</b></dt> 
<dd>In Ratfor, make <b>'!'</b> denote the start of a short comment instead of the logical negation.</dd> 
<dt><b>-r)</b></dt> 
<dd>In Ratfor, reverse array indices.</dd> 
<dt><b>-s</b></dt> 
<dd>Print statistics about memory usage.</dd> 
<dt><b>-sm<i>[nnn]</i></b></dt> 
<dd>As above, but also display the dynamic memory allocations as they occur.</dd> 
<dt><b>-T</b></dt> 
<dd>Miscellaneous flag-setting commands for <b>ftangle;</b> see texinfo entry.</dd> 
<dt><b>-t<i>ln[{...}]</i></b></dt> 
<dd>Truncate identifiers of language <i>l</i> to be of length <i>n,</i> after optionally filtering out the characters listed between the braces.</dd> 
<dt><b>-U</b></dt> 
<dd>Convert reserved output tokens to lower case.</dd> 
<dt><b>-u<i>id</i></b></dt> 
<dd>Undefine a predefined or command-line macro.</dd> 
<dt><b>-v</b></dt> 
<dd>Make all comments verbatim.</dd> 
<dt><b>-W@<i>flag</i></b></dt> 
<dd>Set module warning flag [0 for no warnings, or the logical OR of 1 (never used) and/or 2 (multiple uses)].</dd> 
<dt><b>-W1</b></dt> 
<dd>Completely cross-reference single-character identifiers.</dd> 
<dt><b>-W[</b></dt> 
<dd>Turn on special processing of bracketed array indices.</dd> 
<dt><b>-WH</b></dt> 
<dd>Turn on processing of bracketed array indices.</dd> 
<dt><b>-Wd</b></dt> 
<dd>Don't print @d or @D statements in woven output.</dd> 
<dt><b>-Wf</b></dt> 
<dd>Don't print @f statements in woven output.</dd> 
<dt><b>-WF</b></dt> 
<dd>Don't print @F statements in woven output.</dd> 
<dt><b>-Wl</b></dt> 
<dd>Don't print @l statements in woven output.</dd> 
<dt><b>-Wm</b></dt> 
<dd>Don't print @m or @M statements in woven output.</dd> 
<dt><b>-Wv</b></dt> 
<dd>Don't print @v statements in woven output.</dd> 
<dt><b>-Ww</b></dt> 
<dd>Don't print @w or @W statements in woven output.</dd> 
<dt><b>-w<i>[file_name]</i></b></dt> 
<dd>Print <b>`input file_name'</b> instead of <b>`input fwebmac.sty'</b> at beginning of <b>tex</b> output file. With no argument, print nothing.</dd> 
<dt><b>-X<i>[letters]</i></b></dt> 
<dd>Print selected cross-reference information; the opposite of <b>'-x'.</b></dd> 
<dt><b>-x<i>[letters]</i></b></dt> 
<dd>Reduce or eliminate cross-reference information. The optional letters can be one of <b>'c', 'i', 'm',</b> or <b>'*',</b> referring respectively to the table of contents, index, module list, or all cross-reference information.</dd> 
<dt><b>-y<i>a[a][nnnn]</i></b></dt> 
<dd>Override default for dynamic memory allocation. If <i>nnnn</i> is omitted, then simply query the default. The command <b>'-y'</b> with no argument queries everything.</dd> 
<dt><b>-Z<i>[letters]</i></b></dt> 
<dd>Display default values of style-file parameters (starting with <i>letters</i> if present).</dd> 
<dt><b>-z<i>[file_name]</i></b></dt> 
<dd>Override default style-file name.</dd> 
<dt><b>-.</b></dt> 
<dd>Don't recognize dot constants in Fortran and Ratfor.</dd> 
<dt><b>-\</b></dt> 
<dd>Explicitly escape continued strings.</dd> 
<dt><b>-(</b></dt> 
<dd>Continue parenthesized strings with backslashes.</dd> 
<dt><b>-:<i>[nnnnn]</i></b></dt> 
<dd>Set the starting automatic statement number for rtran and </dd> 
<dt><b>-&gt;<i>[l=][name]</i></b></dt> 
<dd>Redirect output.</dd> 
<dt><b>-=</b></dt> 
<dd>Same as above (and easier to type).</dd> 
<dt><b>-#</b></dt> 
<dd>Turn off comments about line numbers and modules in woven output.</dd> 
<dt><b>-+</b></dt> 
<dd>Don't interpret the compound assignment operators in Fortran and Ratfor.</dd> 
<dt><b>-/</b></dt> 
<dd>In Fortran and Ratfor, make <b>'//'</b> denote the start of a short comment instead of concatenation. (Use <b>''</b> for concatenation.)</dd> 
<dt><b>-!</b></dt> 
<dd>In Fortran and Ratfor, make <b>'!'</b> denote the start of a short comment instead of logical negation.  </dd>
</dl> <h2>MANUAL</h2>
<p>Further documentation can be obtained from texinfo, available online through the info browser, either via emacs or stand-alone (menu item <b>fweb),</b> by saying <b>`ftangle -h'</b> or in printed form by saying (from the top-level <b>FWEB</b> installation directory, if it is available) <b>`lpr Manual/fweb.ps'</b> or <b>`texi2dvi Manual/fweb.texinfo'.</b></p> <h2>FILES</h2>
<dl> 
<dt><b>$HOME/.fweb</b></dt> 
<dd>- Optional initialization file (supplied by user).</dd> 
<dt><b>./fweb.sty</b></dt> 
<dd>- Optional style file for configuring the style of an individual document (supplied by user).   </dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><b>FWEB_INCLUDES</b></dt> 
<dd>- Colon-delimited list of directories to be searched for include files.</dd> 
<dt><b>FWEB_INI</b></dt> 
<dd>- Name of the initialization file in user's home directory.</dd> 
<dt><b>FWEB_STYLE_DIR</b></dt> 
<dd>- Directory in which the style file resides.  </dd>
</dl> <h2>BUGS</h2>
<p>Please send bug reports and suggestions to <b>krommes@princeton.edu.</b> FWEB is a spare-time activity, so response may be slow and messages may not be acknowledged individually. However, your input is very useful and much appreciated.</p>
 <h2>AUTHORS</h2>
<p><b>FWEB</b> was written by John A. Krommes, Princeton University. It is a substantial revision and update (more than 50% new) of version 0.5 of Silvio Levy's <b>CWEB,</b> which in turn was based on Donald Knuth's original Pascal <b>WEB.</b> The latter was designed for documenting and maintaining TeX.</p>
