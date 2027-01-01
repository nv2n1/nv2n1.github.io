---
title: "Syntax::Highlight::Engine::Kate(3)"
name: "syntax-highlight-engine-kate"
section: "3"
letter: "s"
url: "/docs/linux/man/3-syntax-highlight-engine-kate/"
description: "Syntax::Highlight::Engine::Kate – a port to Perl of the syntax highlight engine of the Kate text editor."
---

<p>Syntax::Highlight::Engine::Kate – a port to Perl of the syntax highlight engine of the Kate text editor.</p> <h2>SYNOPSIS</h2>
<pre><code> #if you want to create a compiled executable, you may want to do this:
 use Syntax::Highlight::Engine::Kate::All;
 use Syntax::Highlight::Engine::Kate;
 my $hl = Syntax::Highlight::Engine::Kate-&gt;new(
     language      =&gt; 'Perl',
     substitutions =&gt; {
         "&lt;"  =&gt; "&amp;lt;",
         "&gt;"  =&gt; "&amp;gt;",
         "&amp;"  =&gt; "&amp;amp;",
         " "  =&gt; "&amp;nbsp;",
         "\t" =&gt; "&amp;nbsp;&amp;nbsp;&amp;nbsp;",
         "\n" =&gt; "&lt;BR&gt;\n",
     },
     format_table =&gt; {
         Alert        =&gt; [ "&lt;font color=\"#0000ff\"&gt;",       "&lt;/font&gt;" ],
         BaseN        =&gt; [ "&lt;font color=\"#007f00\"&gt;",       "&lt;/font&gt;" ],
         BString      =&gt; [ "&lt;font color=\"#c9a7ff\"&gt;",       "&lt;/font&gt;" ],
         Char         =&gt; [ "&lt;font color=\"#ff00ff\"&gt;",       "&lt;/font&gt;" ],
         Comment      =&gt; [ "&lt;font color=\"#7f7f7f\"&gt;&lt;i&gt;",    "&lt;/i&gt;&lt;/font&gt;" ],
         DataType     =&gt; [ "&lt;font color=\"#0000ff\"&gt;",       "&lt;/font&gt;" ],
         DecVal       =&gt; [ "&lt;font color=\"#00007f\"&gt;",       "&lt;/font&gt;" ],
         Error        =&gt; [ "&lt;font color=\"#ff0000\"&gt;&lt;b&gt;&lt;i&gt;", "&lt;/i&gt;&lt;/b&gt;&lt;/font&gt;" ],
         Float        =&gt; [ "&lt;font color=\"#00007f\"&gt;",       "&lt;/font&gt;" ],
         Function     =&gt; [ "&lt;font color=\"#007f00\"&gt;",       "&lt;/font&gt;" ],
         IString      =&gt; [ "&lt;font color=\"#ff0000\"&gt;",       "" ],
         Keyword      =&gt; [ "&lt;b&gt;",                            "&lt;/b&gt;" ],
         Normal       =&gt; [ "",                               "" ],
         Operator     =&gt; [ "&lt;font color=\"#ffa500\"&gt;",       "&lt;/font&gt;" ],
         Others       =&gt; [ "&lt;font color=\"#b03060\"&gt;",       "&lt;/font&gt;" ],
         RegionMarker =&gt; [ "&lt;font color=\"#96b9ff\"&gt;&lt;i&gt;",    "&lt;/i&gt;&lt;/font&gt;" ],
         Reserved     =&gt; [ "&lt;font color=\"#9b30ff\"&gt;&lt;b&gt;",    "&lt;/b&gt;&lt;/font&gt;" ],
         String       =&gt; [ "&lt;font color=\"#ff0000\"&gt;",       "&lt;/font&gt;" ],
         Variable     =&gt; [ "&lt;font color=\"#0000ff\"&gt;&lt;b&gt;",    "&lt;/b&gt;&lt;/font&gt;" ],
         Warning      =&gt; [ "&lt;font color=\"#0000ff\"&gt;&lt;b&gt;&lt;i&gt;", "&lt;/b&gt;&lt;/i&gt;&lt;/font&gt;" ],
     },
 );
 #or
 my $hl = Syntax::Highlight::Engine::Kate::Perl-&gt;new(
     substitutions =&gt; {
         # ...
     },
     format_table =&gt; {
         # ...
     },
 );
 print "&lt;html&gt;\n&lt;head&gt;\n&lt;/head&gt;\n&lt;body&gt;\n";
 while ( my $in = &lt;&gt; ) {
     print $hl-&gt;highlightText($in);
 }
 print "&lt;/body&gt;\n&lt;/html&gt;\n";</code></pre><h2>DESCRIPTION</h2>
<p><b>This module is now deprecated</b>.</p>
<p>It is superseded and replaced by <b>Syntax::Kamelon</b>. Best use <b>Syntax::Kamelon</b> for new projects.</p>
<p>Syntax::Highlight::Engine::Kate is a port to Perl of the syntax highlight engine of the Kate text editor.</p>
<p>The language XML files of Kate have been rewritten to Perl modules using a script. These modules function as plugins to this module.</p>
<p>Syntax::Highlight::Engine::Kate inherits Syntax::Highlight::Engine::Kate::Template.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>language</b></dt> 
<dd>Specify the language you want highlighted. Look in the <b>PLUGINS</b> section for supported languages.</dd> 
<dt><b>plugins</b></dt> 
<dd>If you created your own language plugins you may specify a list of them with this option.  <pre> plugins =&gt; [
   [&quot;MyModuleName&quot;, &quot;MyLanguageName&quot;, &quot;*,ext1;*.ext2&quot;, &quot;Section&quot;],
   ....
 ]
    </pre> </dd> 
<dt><b>format_table</b></dt> 
<dd>This option must be specified if the <b>highlightText</b> method needs to do anything useful for you. All mentioned keys in the synopsis must be specified.</dd> 
<dt><b>substitutions</b></dt> 
<dd>With this option you can specify additional formatting options.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt><b>extensions</b></dt> 
<dd>Returns a reference to the extensions hash.</dd> 
<dt><b>language</b>(<i>?$language?</i>)</dt> 
<dd>Sets and returns the current language that is highlighted. When setting the language a reset is also done.</dd> 
<dt><b>languageAutoSet</b>(<i>$filename</i><i></i>)</dt> 
<dd>Suggests language name for the given file <b>$filename</b><b></b>.</dd> 
<dt><b>languageList</b></dt> 
<dd>Returns a list of languages for which plugins have been defined.</dd> 
<dt><b>languagePlug</b>(<i>$language</i><i></i>, <i>?$insensitive?</i>)</dt> 
<dd>Returns the module name of the plugin for <b>$language</b><b></b>. <p>If <b>$insensitive</b><b></b> is set it will also try to match names ignoring case and return the correct module name of the plugin.</p> <p>e.g. &quot;$highlighter-&gt;languagePlug('HtMl', 1);&quot; will return &quot;HTML&quot;.</p> </dd> 
<dt><b>languagePropose</b>(<i>$filename</i><i></i>)</dt> 
<dd>Suggests language name for the given file <b>$filename</b><b></b>.</dd> 
<dt><b>sections</b></dt> 
<dd>Returns a reference to the sections hash.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>In the Kate XML syntax files you find under the section <b>&lt;itemDatas</b>&gt; entries like &quot;&lt;itemData name=&quot;Unknown Property&quot; defStyleNum=&quot;dsError&quot; italic=&quot;1&quot;/&gt;&quot;. Kate is an editor so it is ok to have definitions for foreground and background colors and so on. However, since this module is supposed to be a more universal highlight engine, the attributes need to be fully abstract. In which case, Kate does not have enough default attributes defined to fulfill all needs. Kate defines the following standard attributes:</p>
<ul> <li><b>dsNormal</b></li> <li><b>dsKeyword</b></li> <li><b>dsDataType</b></li> <li><b>dsDecVal</b></li> <li><b>dsBaseN</b></li> <li><b>dsFloat</b></li> <li><b>dsChar</b></li> <li><b>dsString</b></li> <li><b>dsComment</b></li> <li><b>dsOthers</b></li> <li><b>dsAlert</b></li> <li><b>dsFunction</b></li> <li><b>dsRegionMarker</b></li> <li><b>dsError</b></li>
</ul>
<p>This module leaves out the <b>&lt;ds</b>&gt; part and uses following additional attributes:</p>
<ul> <li><b>BString</b></li> <li><b>IString</b></li> <li><b>Operator</b></li> <li><b>Reserved</b></li> <li><b>Variable</b></li>
</ul>
<p>I have modified the XML files so that each highlight mode would get its own attribute. In quite a few cases still not enough attributes were defined. So in some languages different modes have the same attribute.</p> <h2>PLUGINS</h2>
<p>Below is an overview of existing plugins. All have been tested on use and can be created. The ones for which no sample file is available are marked. Those marked OK have highlighted the test file without apparent mistakes. This does not mean that all bugs are shaken out.</p>

<pre> LANGUAGE             MODULE                   COMMENT
 ********             ******                   ******
 .desktop             Desktop                  OK
 4GL                  FourGL                   No sample file
 4GL-PER              FourGLminusPER           No sample file
 ABC                  ABC                      OK
 AHDL                 AHDL                     OK
 ANSI C89             ANSI_C89                 No sample file
 ASP                  ASP                      OK
 AVR Assembler        AVR_Assembler            OK
 AWK                  AWK                      OK
 Ada                  Ada                      No sample file
                      Alerts                   OK hidden module
 Ansys                Ansys                    No sample file
 Apache Configuration Apache_Configuration     No sample file
 Asm6502              Asm6502                  No sample file
 Bash                 Bash                     OK
 BibTeX               BibTeX                   OK
 C                    C                        No sample file
 C#                   Cdash                    No sample file
 C++                  Cplusplus                OK
 CGiS                 CGiS                     No sample file
 CMake                CMake                    OK
 CSS                  CSS                      OK
 CUE Sheet            CUE_Sheet                No sample file
 Cg                   Cg                       No sample file
 ChangeLog            ChangeLog                No sample file
 Cisco                Cisco                    No sample file
 Clipper              Clipper                  OK
 ColdFusion           ColdFusion               No sample file
 Common Lisp          Common_Lisp              OK
 Component-Pascal     ComponentminusPascal     No sample file
 D                    D                        No sample file
 Debian Changelog     Debian_Changelog         No sample file
 Debian Control       Debian_Control           No sample file
 Diff                 Diff                     No sample file
 Doxygen              Doxygen                  OK
 E Language           E_Language               OK
 Eiffel               Eiffel                   No sample file
 Email                Email                    OK
 Euphoria             Euphoria                 OK
 Fortran              Fortran                  OK
 FreeBASIC            FreeBASIC                No sample file
 GDL                  GDL                      No sample file
 GLSL                 GLSL                     OK
 GNU Assembler        GNU_Assembler            No sample file
 GNU Gettext          GNU_Gettext              No sample file
 HTML                 HTML                     OK
 Haskell              Haskell                  OK
 IDL                  IDL                      No sample file
 ILERPG               ILERPG                   No sample file
 INI Files            INI_Files                No sample file
 Inform               Inform                   No sample file
 Intel x86 (NASM)     Intel_X86_NASM           seems to have issues
 JSP                  JSP                      OK
 Java                 Java                     OK
 JavaScript           JavaScript               OK
 Javadoc              Javadoc                  No sample file
 KBasic               KBasic                   No sample file
 Kate File Template   Kate_File_Template       No sample file
 LDIF                 LDIF                     No sample file
 LPC                  LPC                      No sample file
 LaTeX                LaTex                    OK
 Lex/Flex             Lex_Flex                 OK
 LilyPond             LilyPond                 OK
 Literate Haskell     Literate_Haskell         OK
 Lua                  Lua                      No sample file
 M3U                  M3U                      OK
 MAB-DB               MABminusDB               No sample file
 MIPS Assembler       MIPS_Assembler           No sample file
 Makefile             Makefile                 No sample file
 Mason                Mason                    No sample file
 Matlab               Matlab                   has issues
 Modula-2             Modulaminus2             No sample file
 Music Publisher      Music_Publisher          No sample file
 Octave               Octave                   OK
 PHP (HTML)           PHP_HTML                 OK
                      PHP_PHP                  OK hidden module
 POV-Ray              POV_Ray                  OK
 Pascal               Pascal                   No sample file
 Perl                 Perl                     OK
 PicAsm               PicAsm                   OK
 Pike                 Pike                     OK
 PostScript           PostScript               OK
 Prolog               Prolog                   No sample file
 PureBasic            PureBasic                OK
 Python               Python                   OK
 Quake Script         Quake_Script             No sample file
 R Script             R_Script                 No sample file
 REXX                 REXX                     No sample file
 RPM Spec             RPM_Spec                 No sample file
 RSI IDL              RSI_IDL                  No sample file
 RenderMan RIB        RenderMan_RIB            OK
 Ruby                 Ruby                     OK
 SGML                 SGML                     No sample file
 SML                  SML                      No sample file
 SQL                  SQL                      No sample file
 SQL (MySQL)          SQL_MySQL                No sample file
 SQL (PostgreSQL)     SQL_PostgreSQL           No sample file
 Sather               Sather                   No sample file
 Scheme               Scheme                   OK
 Sieve                Sieve                    No sample file
 Spice                Spice                    OK
 Stata                Stata                    OK
 TI Basic             TI_Basic                 No sample file
 TaskJuggler          TaskJuggler              No sample file
 Tcl/Tk               TCL_Tk                   OK
 UnrealScript         UnrealScript             OK
 VHDL                 VHDL                     No sample file
 VRML                 VRML                     OK
 Velocity             Velocity                 No sample file
 Verilog              Verilog                  No sample file
 WINE Config          WINE_Config              No sample file
 Wikimedia            Wikimedia                No sample file
 XML                  XML                      OK
 XML (Debug)          XML_Debug                No sample file
 Yacc/Bison           Yacc_Bison               OK
 de_DE                De_DE                    No sample file
 en_EN                En_EN                    No sample file
 ferite               Ferite                   No sample file
 nl                   Nl                       No sample file
 progress             Progress                 No sample file
 scilab               Scilab                   No sample file
 txt2tags             Txt2tags                 No sample file
 x.org Configuration  X_org_Configuration      OK
 xHarbour             XHarbour                 OK
 xslt                 Xslt                     No sample file
 yacas                Yacas                    No sample file
</pre>
<p>Module Syntax::Highlight::Engine::Kate::Convert::ToolKit and script hl-kate-convert can be used to convert existing Kate/KTextEditor Syntax Highlighting file from XML format to Perl.</p> <h2>BUGS</h2>
<p>Float is detected differently than in the Kate editor.</p>
<p>The regular expression engine of the Kate editor, qregexp, appears to be more tolerant to mistakes in regular expressions than Perl. This might lead to error messages and differences in behaviour. Most of the problems were sorted out while developing, because error messages appeared. For as far as differences in behaviour is concerned, testing is the only way to find out, so I hope the users out there will be able to tell me more.</p>
<p>This module is mimicking the behaviour of the syntax highlight engine of the Kate editor. If you find a bug/mistake in the highlighting, please check if Kate behaves in the same way. If yes, the cause is likely to be found there.</p> <h2>TO DO</h2>
<p>Rebuild the scripts I am using to generate the modules from XML files so they are more pro-actively tracking flaws in the build of the XML files like missing lists. Also regular expressions in the XML can be tested better before they are used in plugins.</p>
<p>Refine the test methods in Syntax::Highlight::Engine::Kate::Template, so that choices for case sensitivity, dynamic behaviour and lookahead can be determined at generate time of the plugin, might increase throughput.</p>
<p>Implement code folding.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>All the people who wrote Kate and the syntax highlight XML files.</p> <h2>AUTHOR AND COPYRIGHT</h2>
<p>This module is written and maintained by:</p>
<p>Hans Jeuken &lt; haje at toneel dot demon dot nl &gt;</p>
<p>Copyright (c) 2006 by Hans Jeuken, all rights reserved.</p>
<p>You may freely distribute and/or modify this module under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<ul> <li>Syntax::Highlight::Engine::Kate::Template</li> <li>&lt;http://www.kate-editor.org&gt;</li> <li>KTextEditor Syntax Highlighting Repository &lt;https://quickgit.kde.org/?p=ktexteditor.git&amp;a=tree&amp;f=src%2Fsyntax%2Fdata&gt;</li>
</ul>
