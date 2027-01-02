---
title: "etags.xemacs21(1)"
name: "etags-xemacs21"
section: "1"
letter: "e"
url: "/docs/linux/man/1-etags-xemacs21/"
description: "etags, ctags – generate tag file for Emacs, vi"
---

<p>etags, ctags – generate tag file for Emacs, vi</p> <h2>SYNOPSIS</h2>
<p>etags [-aCDGImRVh] [-i file] [-l language] [-o tagfile] [-r regexp] [--append] [--no-defines] [--no-globals] [--include=file] [--ignore-indentation] [--language=language] [--members] [--output=tagfile] [--regex=regexp] [--no-regex] [--ignore-case-regex=regexp] [--help] [--version] file ...</p><pre><code>ctags [-aCdgImRVh] [-BtTuvwx] [-l language]
[-o tagfile] [-r regexp]
[--append] [--backward-search] [--cxref] [--defines] [--forward-search] [--globals] [--ignore-indentation] [--language=language] [--members] [--output=tagfile] [--regex=regexp] [--ignore-case-regex=regexp] [--typedefs] [--typedefs-and-c++] [--update] [--no-warn] [--help] [--version] file ...</code></pre><h2>DESCRIPTION</h2>
<p>The `<b>etags</b>' program is used to create a tag table file, in a format understood by <b>emacs</b>(<b>1</b>); the `<b>ctags</b>' program is used to create a similar table in a format understood by <b>vi</b>(<b>1</b>). Both forms of the program understand the syntax of C, Objective C, C++, Java, Fortran, Ada, Cobol, Erlang, LaTeX, Emacs Lisp/Common Lisp, makefiles, Pascal, Perl, Postscript, Python, Prolog, Scheme and most assembler-like syntaxes. Both forms read the files specified on the command line, and write a tag table (defaults: `TAGS' for <b>etags</b>, `tags' for <b>ctags</b>) in the current working directory. Files specified with relative file names will be recorded in the tag table with file names relative to the directory where the tag table resides. Files specified with absolute file names will be recorded with absolute file names. The programs recognize the language used in an input file based on its file name and contents. The --language switch can be used to force parsing of the file names following the switch according to the given language, overriding guesses based on filename extensions.</p> <h2>OPTIONS</h2>
<p>Some options make sense only for the <b>vi</b> style tag files produced by ctags; <b>etags</b> does not recognize them. The programs accept unambiguous abbreviations for long option names.</p>
<dl> 
<dt><b>-a, --append</b></dt> 
<dd>Append to existing tag file. (For vi-format tag files, see also <b>--update</b>.)</dd> 
<dt><b>-B, --backward-search</b></dt> 
<dd>Tag files written in the format expected by <b>vi</b> contain regular expression search instructions; the <b>-B</b> option writes them using the delimiter `<b>?</b>', to search <i>backwards</i> through files. The default is to use the delimiter `<b>/</b>', to search <i>forwards</i> through files. Only <b>ctags</b> accepts this option.</dd> 
<dt><b>--declarations</b></dt> 
<dd>In C and derived languages, create tags for function declarations, and create tags for extern variables unless --no-globals is used.</dd> 
<dt><b>-d, --defines</b></dt> 
<dd>Create tag entries for C preprocessor constant definitions and enum constants, too. This is the default behavior for <b>etags</b>.</dd> 
<dt><b>-D, --no-defines</b></dt> 
<dd>Do not create tag entries for C preprocessor constant definitions and enum constants. This may make the tags file much smaller if many header files are tagged. This is the default behavior for <b>ctags</b>.</dd> 
<dt><b>-g, --globals</b></dt> 
<dd>Create tag entries for global variables in C, C++, Objective C, Java, and Perl. This is the default behavior for <b>etags</b>.</dd> 
<dt><b>-G, --no-globals</b></dt> 
<dd>Do not tag global variables. Typically this reduces the file size by one fourth. This is the default behavior for <b>ctags</b>.</dd> 
<dt><b>-i</b> <i>file</i>, <b>--include=</b><i>file</i><b></b></dt> 
<dd>Include a note in the tag file indicating that, when searching for a tag, one should also consult the tags file <i>file</i> after checking the current file. This options is only accepted by <b>etags</b>.</dd> 
<dt><b>-I, --ignore-indentation</b></dt> 
<dd>Don't rely on indentation as much as we normally do. Currently, this means not to assume that a closing brace in the first column is the final brace of a function or structure definition in C and C++.</dd> 
<dt><b>-l</b> <i>language</i>, <b>--language=</b><i>language</i><b></b></dt> 
<dd>Parse the following files according to the given language. More than one such options may be intermixed with filenames. Use <b>--help</b> to get a list of the available languages and their default filename extensions. The `auto' language can be used to restore automatic detection of language based on the file name. The `none' language may be used to disable language parsing altogether; only regexp matching is done in this case (see the <b>--regex</b> option).</dd> 
<dt><b>-m, --members</b></dt> 
<dd>Create tag entries for variables that are members of structure-like constructs in C++, Objective C, Java.</dd> 
<dt><b>-M, --no-members</b></dt> 
<dd>Do not tag member variables. This is the default behavior.</dd> 
<dt><b>--packages-only</b></dt> 
<dd>Only tag packages in Ada files.</dd> 
<dt><b>-o</b> <i>tagfile</i>, <b>--output=</b><i>tagfile</i><b></b></dt> 
<dd>Explicit name of file for tag table; overrides default `TAGS' or `tags'. (But ignored with <b>-v</b> or <b>-x</b>.)</dd> 
<dt><b>-r</b> <i>regexp</i>, <b>--regex=</b><i>regexp</i><b>, </b><b>--ignore-case-regex=</b><i>regexp</i><b></b></dt> 
<dd>Make tags based on regexp matching for each line of the files following this option, in addition to the tags made with the standard parsing based on language. When using --regex, case is significant, while it is not with --ignore-case-regex. May be freely intermixed with filenames and the <b>-R</b> option. The regexps are cumulative, i.e. each option will add to the previous ones. The regexps are of the form: <br/> <b>/</b><i>tagregexp</i>[<b>/</b><i>nameregexp</i>]<b>/</b> <p>where <i>tagregexp</i> is used to match the lines that must be tagged. It should not match useless characters. If the match is such that more characters than needed are unavoidably matched by <i>tagregexp</i>, it may be useful to add a <i>nameregexp</i>, to narrow down the tag scope. <b>ctags</b> ignores regexps without a <i>nameregexp</i>. The syntax of regexps is the same as in emacs, augmented with intervals of the form \{m,n\}, as in ed or grep. <br/> Here are some examples. All the regexps are quoted to protect them from shell interpretation.</p> <p>Tag the DEFVAR macros in the emacs source files: <br/> <i>--regex='/[ \t]*DEFVAR_[A-Z_ \t(]+&quot;\([^&quot;]+\)&quot;'</i></p> <p>Tag VHDL files (this example is a single long line, broken here for formatting reasons): <br/> <i>--language=none --regex='/[ \t]*\(ARCHITECTURE\|\</i> <i>CONFIGURATION\) +[^ ]* +OF/' --regex='/[ \t]*\</i> <i>\(ATTRIBUTE\|ENTITY\|FUNCTION\|PACKAGE\( BODY\)?\</i> <i>\|PROCEDURE\|PROCESS\|TYPE\)[ \t]+\([^ \t(]+\)/\3/'</i></p> <p>Tag TCL files (this last example shows the usage of a <i>tagregexp</i>): <br/> <i>--lang=none --regex='/proc[ \t]+\([^ \t]+\)/\1/'</i></p> <p>A regexp can be preceded by {lang}, thus restriciting it to match lines of files of the specified language. Use <b>etags --help</b> to obtain a list of the recognised languages. This feature is particularly useful inside <b>regex files</b>. A regex file contains one regex per line. Empty lines, and those lines beginning with space or tab are ignored. Lines beginning with @ are references to regex files whose name follows the @ sign. Other lines are considered regular expressions like those following --regex. <br/> For example, the command <br/> etags --regex=@regex.file *.c <br/> reads the regexes contained in the file regex.file.</p> </dd> 
<dt><b>-R, --no-regex</b></dt> 
<dd>Don't do any more regexp matching on the following files. May be freely intermixed with filenames and the <b>--regex</b> option.</dd> 
<dt><b>-t, --typedefs</b></dt> 
<dd>Record typedefs in C code as tags. Since this is the default behaviour of <b>etags</b>, only <b>ctags</b> accepts this option.</dd> 
<dt><b>-T, --typedefs-and-c++</b></dt> 
<dd>Generate tag entries for typedefs, struct, enum, and union tags, and C++ member functions. Since this is the default behaviour of <b>etags</b>, only <b>ctags</b> accepts this option.</dd> 
<dt><b>-u, --update</b></dt> 
<dd>Update tag entries for <i>files</i> specified on command line, leaving tag entries for other files in place. Currently, this is implemented by deleting the existing entries for the given files and then rewriting the new entries at the end of the tags file. It is often faster to simply rebuild the entire tag file than to use this. Only <b>ctags</b> accepts this option.</dd> 
<dt><b>-v, --vgrind</b></dt> 
<dd>Instead of generating a tag file, write index (in <b>vgrind</b> format) to standard output. Only <b>ctags</b> accepts this option.</dd> 
<dt><b>-w, --no-warn</b></dt> 
<dd>Suppress warning messages about duplicate entries. The <b>etags</b> program does not check for duplicate entries, so this option is not allowed with it.</dd> 
<dt><b>-x, --cxref</b></dt> 
<dd>Instead of generating a tag file, write a cross reference (in <b>cxref</b> format) to standard output. Only <b>ctags</b> accepts this option.</dd> 
<dt><b>-h, -H, --help</b></dt> 
<dd>Print usage information.</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Print the current version of the program (same as the version of the emacs <b>etags</b> is shipped with).  </dd>
</dl> <h2>SEE ALSO</h2>
<p>`<b>emacs</b>' entry in <b>info</b>; <i>GNU Emacs Manual</i>, Richard Stallman. <br/> <b>cxref</b>(<b>1</b>), <b>emacs</b>(<b>1</b>), <b>vgrind</b>(<b>1</b>), <b>vi</b>(<b>1</b>).</p>
 <h2>COPYING</h2>
<p>Copyright (c) 1999 Free Software Foundation, Inc.</p>
<p>Permission is granted to make and distribute verbatim copies of this manual provided the copyright notice and this permission notice are preserved on all copies.</p>
<p>Permission is granted to copy and distribute modified versions of this manual under the conditions for verbatim copying, provided that the entire resulting derived work is distributed under the terms of a permission notice identical to this one.</p>
<p>Permission is granted to copy and distribute translations of this manual into another language, under the above conditions for modified versions, except that this permission notice may be included in translations approved by the Free Software Foundation instead of in the original English.</p>
