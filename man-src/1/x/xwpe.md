---
title: "xwpe(1)"
name: "xwpe"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xwpe/"
description: "xwpe, xwe, wpe, we – X-Window Programming Environment"
---

<p>xwpe, xwe, wpe, we – X-Window Programming Environment</p> <h2>SYNOPSIS</h2>
<pre><code>xwpe [ options ] file ...
 xwe [ options ] file ...
 wpe [ options ] file ...
  we [ options ] file ...</code></pre><h2>DESCRIPTION</h2>
<p>Xwpe can be used with or without the programming interface. It has its own X interface but can be used also on a character terminal. <i>xwpe</i> fires up the X interface together with the programming interface. <i>xwe</i> is the X version but without the special features of the programming interface. In connection with a simple character terminal you can use <i>wpe</i> to program and <i>we</i> as editor.</p>
<p>Xwpe is a X-window programming environment designed for use on UNIX-systems. It is similar to the 'Borland C++ or Turbo Pascal' environments. The differences between the programming environments from Borland and xwpe is that many compilers, linkers, and debuggers can be used in xwpe. Menus and commands are accessible via both the keyboard and mouse.</p>
<p>Errors that occur while compiling and linking a program can be examined in the sources. The cursor will jump to the corresponding line in the source-file. Programs using more than one source-file can be managed with the so called &quot;project-option&quot; (see also <i>project-file</i>). The program can be started from within the <i>Programming-Environment</i> and errors may be found using a debugger. The <i>debugging-environment</i> allows the user to set and unset breakpoints directly in the source code. The contents of variables may be displayed in a special window, the <i>Watch-Window</i>. This window is updated while reaching a breakpoint. The <i>Stack-Window</i> displays the program stack.</p>
<p>Help is available for xwpe and the man-pages installed on the system may be displayed. All this can be reached via the <i>help-functions</i>.</p>
<p>The <i>editor</i> may be used to edit up to 35 files at the same time. They are all displayed in a window of their own. A <i>mouse</i> is used to select special editor functions from the top menu. These functions can also be selected by hitting a <i>special key</i> or combinations of keys. Some of these features are a complete search and replace function (yes, it can search for regular expressions) and a <i>file-manager</i>. The file-manager is used to open, copy, rename and move or delete files.</p>
<p>The X-window programming environment can be used without the special programming features. If it is invoked as `<i>xwe</i>' (`<i>we</i>' if used with a character terminal) it can be used as an editor e.g. for shell-programming.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-pm</b></dt> 
<dd>The next file is a message-file.  </dd> 
<dt><b>-r</b></dt> 
<dd>Start <i>xwpe</i> in the <i>recover mode</i>. The internal buffers are saved in files with the postfix `.ESV' in the name if a signal is caught by <i>xwpe</i> (except for SIGKILL). If the editor is invoked with the `-r' option is specified in the command line, the old session will be recovered.  </dd> 
<dt><b>-sf </b><i>file</i><b></b></dt> 
<dd><i>file</i> will be used instead of the personal option file, <i>$HOME/.xwpe/xwperc</i>.  </dd> 
<dt><b>-so</b></dt> 
<dd>The default options are used. The option file will not be read.  </dd>
</dl>
<p>The following standard X command line options are available for the X-Window versions.</p>

<dl> 
<dt><b>-display </b><i>display</i><b></b></dt> 
<dd>This option specifies the X server to contact; see <i>X(1)</i>.  </dd> 
<dt><b>-font </b><i>font, </i><b>-fn </b><i>font</i><b></b></dt> 
<dd>The font to used for the text can be specified with this option. The default is <i>8x13</i>.  </dd> 
<dt><b>-geometry </b><i>geometry, </i><b>-g </b><i>geometry</i><b></b></dt> 
<dd>This option specifies the preferred size and and position of the editor; see <i>X(1)</i>.  </dd> 
<dt><b>-iconic</b></dt> 
<dd>This indicates that <i>xwpe</i> should ask the window manager to start as icon rather than a normal window.  </dd> 
<dt><b>-pcmap</b></dt> 
<dd>This starts <i>xwpe</i> with a private colormap.   </dd>
</dl> <h2>INVOCATION</h2>
<p>On startup (subject to the <b>-sf</b> and <b>-so</b> options), xwpe reads the personal initialization file <i>$HOME/.xwpe/xwperc</i>. If no such file exists, the system wide initialization file, <i>/usr/local/lib/xwpe/xwperc</i>, is read. If neither file exists, the default options will be used.</p>
<p><i>xwperc</i> is a text file written by the programming environment. Although modification by hand is possible comments will be erased if the options are latter saved from within xwpe.</p>

 <h2>RESOURCES</h2>
<p>The following resources are available. The application name is either &quot;xwe&quot; or &quot;xwpe&quot;. Both belong to the &quot;Xwpe&quot; class.</p>

<dl> 
<dt><b>font (</b>class <b>Font)</b></dt> 
<dd>Specifies the name of the font to use. The default is ``8x13.''  </dd> 
<dt><b>geometry (</b>class <b>Geometry)</b></dt> 
<dd>Specifies the preferred size and position of the editor. Sizes of less than 80 x 25 are ignored.  </dd> 
<dt><b>color1 (</b>class <b>Color1)</b></dt> 
 
<dt><b>...</b></dt> 
 
<dt><b>color16 (</b>class <b>Color16)</b></dt> 
<dd><i>xwpe</i> uses 16 colors. The default setting is similar to the PC-color set.   </dd>
</dl> <h2>SYNTAX-SUPPORT:</h2>
<p>Xwpe supports the syntax of a language by using different colors to display <i>keywords</i>, <i>constants</i>, <i>preprocessor</i>, <i>comments</i>, <i>operators</i> and everything else. This support is defined already for the programming languages C, C++, and FORTRAN. More languages can be added to the user's syntax definition file, <i>$HOME/.xwpe/syntax_def</i>. The syntax of any predefined language can also be overridden. If no personal syntax definition file exists, the system definition file, <i>/usr/local/lib/xwpe/syntax_def</i>, will be used.</p>
<p>Each syntax highlighting is distinguished by the file extension. The <i>syntax_def</i> uses the following format for language definition.</p>
<pre>&quot;string:  The postfix for the filename.&quot;
&quot;integer: The number of keywords.&quot;
&quot;strings: The keywords.&quot;
&quot;integer: Number of operators with more than one
          character length.&quot;
&quot;strings: Operators with more than one character
          length.&quot;
&quot;string:  Operators containing one character.&quot;
&quot;string:  Beginning of comment&quot;
&quot;string:  End of comment&quot;
&quot;string:  Beginning of comment reaching until the end
          of the line.&quot;
&quot;string:  Characters used for comments depending on the
          column.&quot;
&quot;string:  Special single characters.&quot;
&quot;integer: Column for comments (-1 for none).&quot;
&quot;integer: Column for continuing line (-1 for none)&quot;
&quot;Integer: Column for comment till the end of line (1000
          for none)&quot;
</pre><p>Strings and integers are separated by blanks or carriage returns. The strings used for single character operators and for column depending comments must not contain blanks. All strings used for comments can contain NULL to indicate that there is no such comment. An integer can be zero if there is no keyword or multiple character operators. The string for special single characters contains the following fields:</p><pre>Character for string-constants
Character for character-constants
Character for preprocessor-commands
Character for quoting the next character
Character for next line is continuing line
          (if it is the last character in the line)
Character (if not empty: the language is not
           case sensitive)
</pre>
<p>If one character is not defined (e.g. missing) a blank is inserted at the corresponding position.</p>
<p>An example:</p>

<pre> .c
 32
 auto break case char const continue default do
 double else enum extern float for goto if int
 long register return short signed sizeof static
 struct switch typedef union unsigned void volatile
 while
 0
 ~^()[]{}&lt;&gt;+-/*%=|&amp;!.?:,; /* */ NULL NULL &quot;'#\  -1 -1 1000
 .f
 64
 ACCESS ASSIGN BACKSPACE BLANK BLOCKDATA CALL CHARACTER
 CLOSE COMMON COMPLEX CONTINUE DATA DIMENSION DIRECT DO
 DOUBLE PRECISION ELSE END ENDFILE ENTRY EQUIVALENCE ERR
 EXIST EXTERNAL FILE FMT FORM FORMAT FORMATTED FUNCTION
 GOTO IF IMPLICIT INQUIRE INTEGER INTRINSIC IOSTAT
 LOGICAL NAME NAMED NEXTREC NUMBER OPEN OPENED
 PARAMETER PAUSE PRINT PROGRAM READ REAL REC RECL
 RETURN REWIND SAVE SEQUENTIAL STATUS STOP SUBROUTINE
 TO UNFORMATED UNIT WRITE
 13
 .AND. .EQ. .EQV. .FALSE. .GE. .GT. .LE. .LT. .NE.
 .NEQV. .NOT. .OR. .TRUE.
 ()+-/*=$.:, NULL NULL ! C* '    1  0 5 72
</pre>

 <h2>COPYRIGHTS</h2>
<p>Copyright (C) 1993 Fred Kruse Xwpe is free. Anyone may redistribute copies of xwpe to anyone under the terms stated in the <i>GNU General Public License</i>. The author assumes no responsibility for errors or omissions or damages resulting from the use of xwpe or this manual.</p>
 <h2>MAINTAINER</h2>
<p>Send questions or problems to Dennis Payne, dulsi@identicalsoftware.com.</p>
 <h2>BUGS</h2>
<p>Debugging leaks memory. The exact cause is still unknown.</p>
<p>Unsure if the column for continuing previous line is working. Information on how to test this and what the result should be would be greatly appreciated.</p>
<p>Documentation hasn't been updated.</p>
<p>Compilers are assumed to have a -c and -o option. This causes problems for those who wish to use java, perl, or other languages.</p>
<p><b>make install</b> installs x versions even if not compiled in.</p>
<p>Adding items when no project is open has odd behavior.</p>
<p>Changing the maximum column and using cut &amp; paste can crash xwpe.</p>
<p>Clicking &quot;edit&quot; in the project menu when not on a file it loads a file with a name of &quot; &quot;.</p>
<p>Esc key requires 3 presses to do the regular escape function under Linux console (and perhaps other terminal types).</p>
<p>No error for disk full.</p>
<p>Check headers doesn't correctly handle comments and &quot;ifndef&quot; protection.</p>
