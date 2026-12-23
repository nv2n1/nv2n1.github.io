---
title: "ctags-universal(1)"
name: "ctags-universal"
section: "1"
letter: "c"
url: "/docs/linux/man/1-ctags-universal/"
description: "ctags – Generate tag files for source code"
---

<p>ctags - Generate tag files for source code</p> <h2>SYNOPSIS</h2>
<pre><code>ctags [&lt;options&gt;] [&lt;source_file(s)&gt;]
etags [&lt;options&gt;] [&lt;source_file(s)&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>ctags</i> and <i>etags</i> (see <b>-e</b> option) programs (hereinafter collectively referred to as ctags, except where distinguished) generate an index (or &quot;tag&quot;) file for a variety of <i>language objects</i> found in <i>source file(s)</i>. This tag file allows these items to be quickly and easily located by a text editor or other utilities (<i>client tools</i>). A <i>tag</i> signifies a language object for which an index entry is available (or, alternatively, the index entry created for that object).</p>
<p>Alternatively, ctags can generate a cross reference file which lists, in human readable form, information about the various language objects found in a set of source files.</p>
<p>Tag index files are supported by numerous editors, which allow the user to locate the object associated with a name appearing in a source file and jump to the file and line which defines the name. See the manual of your favorite editor about utilizing ctags command and the tag index files in the editor.</p>
<p>ctags is capable of generating different <i>kinds</i> of tags for each of many different <i>languages</i>. For a complete list of supported languages, the names by which they are recognized, and the kinds of tags which are generated for each, see the <b>--list-languages</b> and <b>--list-kinds-full</b> options.</p>
<p>This man page describes <i>Universal Ctags</i>, an implementation of ctags derived from <i>Exuberant Ctags</i>. The major incompatible changes between Universal Ctags and Exuberant Ctags are enumerated in ctags-incompatibilities(7).</p>
<p>One of the advantages of Exuberant Ctags is that it allows a user to define a new parser from the command line. Extending this capability is one of the major features of Universal Ctags. ctags-optlib(7) describes how the capability is extended.</p>
<p>Newly introduced experimental features are not explained here. If you are interested in such features and ctags internals, visit &lt;https://docs.ctags.io/&gt;.</p> <h2>COMMAND LINE INTERFACE</h2>
<p>Despite the wealth of available options, defaults are set so that ctags is most commonly executed without any options (e.g. &quot;<b>ctags *</b>&quot;, or &quot;<b>ctags -R</b>&quot;), which will create a tag file in the current directory for all recognized source files. The options described below are provided merely to allow custom tailoring to meet special needs.</p>
<p>Note that spaces separating the single-letter options from their parameters are optional.</p>
<p>Note also that the boolean parameters to the long form options (those beginning with <b>--</b> and that take a <b>[=(yes|no)]</b> parameter) may be omitted, in which case <b>=yes</b> is implied. (e.g. <b>--sort</b> is equivalent to <b>--sort=yes</b>). Note further that <b>=1</b>, <b>=on</b>, and <b>=true</b> are considered synonyms for <b>=yes</b>, and that <b>=0</b>, <b>=off</b>, and <b>=false</b> are considered synonyms for <b>=no</b>.</p>
<p>Some options are either ignored or useful only when used while running in etags mode (see <b>-e</b> option). Such options will be noted.</p>
<p><i>&lt;options&gt;</i> must precede the <i>&lt;source_file(s)&gt;</i> following the standard POSIX convention.</p>
<p>Options taking language names will accept those names in either upper or lower case. See the <b>--list-languages</b> option for a complete list of the built-in language names.</p> <h3>Letters and names</h3>
<p>Some options take one-letter flags as parameters (e.g. <b>--kinds-&lt;LANG&gt;</b> option). Specifying just letters help a user create a complicated command line quickly. However, a command line including sequences of one-letter flags becomes difficult to understand.</p>
<p>Universal Ctags accepts long-name flags in addition to such one-letter flags. The long-name and one-letter flags can be mixed in an option parameter by surrounding each long-name by braces. Thus, for an example, the following three notations for <b>--kinds-C</b> option have the same meaning:</p> 
<pre>--kinds-C=+pLl
--kinds-C=+{prototype}{label}{local}
--kinds-C=+{prototype}L{local}
</pre>
<p>Note that braces may be meta characters in your shell. Put single quotes in such case.</p>
<p><b>--list-...</b> options shows one-letter flags and associated long-name flags.</p> <h3>List options</h3>
<p>Universal Ctags introduces many <b>--list-...</b> options that provide the internal data of Universal Ctags (See &quot;Listing Options&quot;). Both users and client tools may use the data. <b>--with-list-header</b> and <b>--machinable</b> options adjust the output of the most of <b>--list-...</b> options.</p>
<p>The default setting (<b>--with-list-header=yes</b> and <b>--machinable=no</b>) is for using interactively from a terminal. The header that explains the meaning of columns is simply added to the output, and each column is aligned in all lines. The header line starts with a hash ('<b>#</b>') character.</p>
<p>For scripting in a client tool, <b>--with-list-header=no</b> and <b>--machinable=yes</b> may be useful. The header is not added to the output, and each column is separated by tab characters.</p>
<p>Note the order of columns will change in the future release. However, labels in the header will not change. So by scanning the header, a client tool can find the index for the target column.</p> <h2>OPTIONS</h2>
<p>ctags has more options than listed here. Options starting with an underscore character, such as <b>--_echo=&lt;msg&gt;</b>, are not listed here. They are experimental or for debugging purpose.</p>
<p>Notation: <b>&lt;foo&gt;</b> is for a variable string <b>foo</b>, <b>[ ... ]</b> for optional, <b>|</b> for selection, and <b>( ... )</b> for grouping. For example <b>--foo[=(yes|no)]</b> means <b>--foo</b>, <b>--foo=yes</b>, or <b>--foo=no</b>.</p> <h3>Input/Output File Options</h3> <dl> 
<dt><b><b>--exclude=&lt;pattern&gt;</b></b></dt> 
<dd>Add <i>&lt;pattern&gt;</i> to a list of excluded files and directories. This option may be specified as many times as desired. For each file name considered by ctags, each pattern specified using this option will be compared against both the complete path (e.g. <b>some/path/base.ext</b>) and the base name (e.g. <b>base.ext</b>) of the file, thus allowing patterns which match a given file name irrespective of its path, or match only a specific path. <p>If appropriate support is available from the runtime library of your C compiler, then pattern may contain the usual shell wildcards (not regular expressions) common on Unix (be sure to quote the option parameter to protect the wildcards from being expanded by the shell before being passed to ctags; also be aware that wildcards can match the slash character, '<b>/</b>'). You can determine if shell wildcards are available on your platform by examining the output of the <b>--list-features</b> option, which will include <b>wildcards</b> in the compiled feature list; otherwise, pattern is matched against file names using a simple textual comparison.</p> <p>If <i>&lt;pattern&gt;</i> begins with the character '<b>@</b>', then the rest of the string is interpreted as a file name from which to read exclusion patterns, one per line. If pattern is empty, the list of excluded patterns is cleared.</p> <p>Note that at program startup, the default exclude list contains names of common hidden and system files, patterns for binary files, and directories for which it is generally not desirable to descend while processing the <b>--recurse</b> option. To see the list of built-in exclude patterns, use <b>--list-excludes</b>.</p> <p>See also the description for <b>--exclude-exception=</b> option.</p> </dd> 
<dt><b><b>--exclude-exception=&lt;pattern&gt;</b></b></dt> 
<dd>Add <i>&lt;pattern&gt;</i> to a list of included files and directories. The pattern affects the files and directories that are excluded by the pattern specified with <b>--exclude=</b> option. <p>For an example, you want ctags to ignore all files under <b>foo</b> directory except <b>foo/main.c</b>, use the following command line: <b>--exclude=foo/* --exclude-exception=foo/main.c</b>.</p> </dd> 
<dt><b><b>--filter[=(yes|no)]</b></b></dt> 
<dd>Makes ctags behave as a filter, reading source file names from standard input and printing their tags to standard output on a file-by-file basis. If <b>--sort</b> is enabled, tags are sorted only within the source file in which they are defined. File names are read from standard input in line-oriented input mode (see note for <b>-L</b> option) and only after file names listed on the command line or from any file supplied using the <b>-L</b> option. When this option is enabled, the options <b>-f</b>, <b>-o</b>, and <b>--totals</b> are ignored. This option is quite esoteric and is disabled by default.</dd> 
<dt><b><b>--filter-terminator=&lt;string&gt;</b></b></dt> 
<dd>Specifies a <i>&lt;string&gt;</i> to print to standard output following the tags for each file name parsed when the <b>--filter</b> option is enabled. This may permit an application reading the output of ctags to determine when the output for each file is finished. <p>Note that if the file name read is a directory and <b>--recurse</b> is enabled, this string will be printed only once at the end of all tags found for by descending the directory. This string will always be separated from the last tag line for the file by its terminating newline.</p> <p>This option is quite esoteric and is empty by default.</p> </dd> 
<dt><b><b>--links[=(yes|no)]</b></b></dt> 
<dd>Indicates whether symbolic links (if supported) should be followed. When disabled, symbolic links are ignored. This option is on by default.</dd> 
<dt><b><b>--maxdepth=&lt;N&gt;</b></b></dt> 
<dd>Limits the depth of directory recursion enabled with the <b>--recurse</b> (<b>-R</b>) option.</dd> 
<dt><b><b>--recurse[=(yes|no)]</b></b></dt> 
<dd>Recurse into directories encountered in the list of supplied files. <p>If the list of supplied files is empty and no file list is specified with the <b>-L</b> option, then the current directory (i.e. '<b>.</b>') is assumed. Symbolic links are followed by default (See <b>--links</b> option). If you don't like these behaviors, either explicitly specify the files or pipe the output of <b><a href="/docs/linux/man/1-find/">find</a>(1)</b> into &quot;<b>ctags -L -</b>&quot; instead. See, also, the <b>--exclude</b> and <b>--maxdepth</b> to limit recursion.</p> <p>Note: This option is not supported on all platforms at present. It is available if the output of the <b>--help</b> option includes this option.</p> </dd>
</dl><dl> 
<dt><b><b>-R</b></b></dt> 
<dd>Equivalent to <b>--recurse</b>.</dd> 
<dt><b><b>-L &lt;file&gt;</b></b></dt> 
<dd>Read from <i>&lt;file&gt;</i> a list of file names for which tags should be generated. <p>If file is specified as '<b>-</b>', then file names are read from standard input. File names read using this option are processed following file names appearing on the command line. Options are also accepted in this input. If this option is specified more than once, only the last will apply.</p> <p>Note: file is read in line-oriented mode, where a new line is the only delimiter and non-trailing white space is considered significant, in order that file names containing spaces may be supplied (however, trailing white space is stripped from lines); this can affect how options are parsed if included in the input.</p> </dd> 
<dt><b><b>--append[=(yes|no)]</b></b></dt> 
<dd>Indicates whether tags generated from the specified files should be appended to those already present in the tag file or should replace them. This option is <b>no</b> by default.</dd> 
<dt><b><b>-a</b></b></dt> 
<dd>Equivalent to <b>--append</b>.</dd> 
<dt><b><b>-f &lt;tagfile&gt;</b></b></dt> 
<dd>Use the name specified by <i>&lt;tagfile&gt;</i> for the tag file (default is &quot;<b>tags</b>&quot;, or &quot;<b>TAGS</b>&quot; when running in etags mode). If <i>&lt;tagfile&gt;</i> is specified as '<b>-</b>', then the tags are written to standard output instead. <p>ctags will stubbornly refuse to take orders if tagfile exists and its first line contains something other than a valid tags line. This will save your neck if you mistakenly type &quot;<b>ctags -f</b> <b>*.c</b>&quot;, which would otherwise overwrite your first C file with the tags generated by the rest! It will also refuse to accept a multi-character file name which begins with a '<b>-</b>' (dash) character, since this most likely means that you left out the tag file name and this option tried to grab the next option as the file name. If you really want to name your output tag file <b>-ugly</b>, specify it as &quot;<b>-f ./-ugly</b>&quot;.</p> <p>This option must appear before the first file name. If this option is specified more than once, only the last will apply.</p> </dd> 
<dt><b><b>-o &lt;tagfile&gt;</b></b></dt> 
<dd>Equivalent to &quot;<b>-f tagfile</b>&quot;.</dd>
</dl><h3>Output Format Options</h3> <dl> 
<dt><b><b>--format=(1|2)</b></b></dt> 
<dd>Change the format of the output tag file. Currently the only valid values for level are 1 or 2. Level 1 specifies the original tag file format and level 2 specifies a new extended format containing extension fields (but in a manner which retains backward-compatibility with original <b><a href="/docs/linux/man/1-vi/">vi</a>(1)</b> implementations). The default level is 2. [Ignored in etags mode]</dd> 
<dt><b><b>--output-format=(u-ctags|e-ctags|etags|xref|json)</b></b></dt> 
<dd>Specify the output format. The default is <b>u-ctags</b>. See tags(5) for <b>u-ctags</b> and <b>e-ctags</b>. <b>TAG_OUTPUT_MODE</b> pseudo tag indicates the choice, <b>u-ctags</b> or <b>e-ctags</b>. See ctags-client-tools(7) for more about the pseudo tag. <p>See <b>-e</b> for <b>etags</b>, and <b>-x</b> for <b>xref</b>. <b>json</b> format is available only if the ctags executable is built with <b>libjansson</b>. See ctags-json-output(5) for more about <b>json</b> format.</p> <p>See also <b>--list-output-formats</b>.</p> </dd> 
<dt><b><b>-e</b></b></dt> 
<dd>Same as <b>--output-format=etags</b>. Enable etags mode, which will create a tag file for use with the Emacs editor. Alternatively, if ctags is invoked by a name containing the string &quot;etags&quot; (either by renaming, or creating a link to, the executable), etags mode will be enabled.</dd> 
<dt><b><b>-x</b></b></dt> 
<dd>Same as <b>--output-format=xref</b>. Print a tabular, human-readable cross reference (xref) file to standard output instead of generating a tag file. The information contained in the output includes: the tag name; the kind of tag; the line number, file name, and source line (with extra white space condensed) of the file which defines the tag. No tag file is written and all options affecting tag file output will be ignored. <p>Example applications for this feature are generating a listing of all functions located in a source file (e.g. &quot;<b>ctags -x --kinds-c=f file</b>&quot;), or generating a list of all externally visible global variables located in a source file (e.g. &quot;<b>ctags -x --kinds-c=v --extras=-F file</b>&quot;).</p> </dd> 
<dt><b><b>--sort=(yes|no|foldcase)</b></b></dt> 
<dd>Indicates whether the tag file should be sorted on the tag name (default is <b>yes</b>). Note that the original <b><a href="/docs/linux/man/1-vi/">vi</a>(1)</b> required sorted tags. The <b>foldcase</b> value specifies case insensitive (or case-folded) sorting. Fast binary searches of tag files sorted with case-folding will require special support from tools using tag files, such as that found in the ctags readtags library, or Vim version 6.2 or higher (using &quot;<b>set ignorecase</b>&quot;). [Ignored in etags mode]</dd> 
<dt><b><b>-u</b></b></dt> 
<dd>Equivalent to <b>--sort=no</b> (i.e. &quot;unsorted&quot;).</dd> 
<dt><b><b>--etags-include=&lt;file&gt;</b></b></dt> 
<dd>Include a reference to <i>&lt;file&gt;</i> in the tag file. This option may be specified as many times as desired. This supports Emacs' capability to use a tag file which <i>includes</i> other tag files. [Available only in etags mode]</dd> 
<dt><b><b>--input-encoding=&lt;encoding&gt;</b></b></dt> 
<dd>Specifies the <i>&lt;encoding&gt;</i> of the input files. If this option is specified, Universal Ctags converts the input from this encoding to the encoding specified by <b>--output-encoding=encoding</b>.</dd> 
<dt><b><b>--input-encoding-&lt;LANG&gt;=&lt;encoding&gt;</b></b></dt> 
<dd>Specifies a specific input <i>&lt;encoding&gt;</i> for <i>&lt;LANG&gt;</i>. It overrides the global default value given with <b>--input-encoding</b>.</dd> 
<dt><b><b>--output-encoding=&lt;encoding&gt;</b></b></dt> 
<dd>Specifies the <i>&lt;encoding&gt;</i> of the tags file. Universal Ctags converts the encoding of input files from the encoding specified by <b>--input-encoding=&lt;encoding&gt;</b> to this encoding. <p>In addition <i>&lt;encoding&gt;</i> is specified at the top the tags file as the value for the <b>TAG_FILE_ENCODING</b> pseudo-tag. The default value of <i>&lt;encoding&gt;</i> is <b>UTF-8</b>.</p> </dd>
</dl><h3>Language Selection and Mapping Options</h3> <dl> 
<dt><b><b>--language-force=(&lt;language&gt;|auto)</b></b></dt> 
<dd>By default, ctags automatically selects the language of a source file, ignoring those files whose language cannot be determined (see &quot;Determining file language&quot;). This option forces the specified <i>language</i> (case-insensitive; either built-in or user-defined) to be used for every supplied file instead of automatically selecting the language based upon its extension. <p>In addition, the special value <b>auto</b> indicates that the language should be automatically selected (which effectively disables this option).</p> </dd> 
<dt><b><b>--languages=[+|-](&lt;list&gt;|all)</b></b></dt> 
<dd>Specifies the languages for which tag generation is enabled, with <i>&lt;list&gt;</i> containing a comma-separated list of language names (case-insensitive; either built-in or user-defined). <p>If the first language of <i>&lt;list&gt;</i> is not preceded by either a '<b>+</b>' or '<b>-</b>', the current list (the current settings of enabled/disabled languages managed in ctags internally) will be cleared before adding or removing the languages in <i>&lt;list&gt;</i>. Until a '<b>-</b>' is encountered, each language in the <i>&lt;list&gt;</i> will be added to the current list.</p> <p>As either the '<b>+</b>' or '<b>-</b>' is encountered in the <i>&lt;list&gt;</i>, the languages following it are added or removed from the current list, respectively. Thus, it becomes simple to replace the current list with a new one, or to add or remove languages from the current list.</p> <p>The actual list of files for which tags will be generated depends upon the language extension mapping in effect (see the <b>--langmap</b> option). Note that the most of languages, including user-defined languages, are enabled unless explicitly disabled using this option. Language names included in list may be any built-in language or one previously defined with <b>--langdef</b>.</p> <p>The default is <b>all</b>, which is also accepted as a valid argument. See the <b>--list-languages</b> option for a list of the all (built-in and user-defined) language names.</p> <p>Note <b>--languages=</b> option works cumulative way; the option can be specified with different arguments multiple times in a command line.</p> </dd> 
<dt><b><b>--alias-&lt;LANG&gt;=[+|-](&lt;pattern&gt;|default)</b></b></dt> 
<dd>Adds ('<b>+</b>') or removes ('<b>-</b>') an alias <i>&lt;pattern&gt;</i> to a language specified with <i>&lt;LANG&gt;</i>. ctags refers to the alias pattern in &quot;Determining file language&quot; stage. <p>The parameter <i>&lt;pattern&gt;</i> is not a list. Use this option multiple times in a command line to add or remove multiple alias patterns.</p> <p>To restore the default language aliases, specify <b>default</b>.</p> <p>Using <b>all</b> for <i>&lt;LANG&gt;</i> has meaning in following two cases:</p> </dd>
</dl> <dl> 
<dt><b><b>--alias-all=</b></b></dt> 
<dd>This clears aliases setting of all languages.</dd> 
<dt><b><b>--alias-all=default</b></b></dt> 
<dd>This restores the default languages aliases for all languages.</dd>
</dl>
<dl> 
<dt><b><b>--guess-language-eagerly</b></b></dt> 
<dd>Looks into the file contents for heuristically guessing the proper language parser. See &quot;Determining file language&quot;.</dd> 
<dt><b><b>-G</b></b></dt> 
<dd>Equivalent to <b>--guess-language-eagerly</b>.</dd> 
<dt><b><b>--langmap=&lt;map&gt;[,&lt;map&gt;[...]]</b></b></dt> 
<dd>Controls how file names are mapped to languages (see the <b>--list-maps</b> option). Each comma-separated <i>&lt;map&gt;</i> consists of the language name (either a built-in or user-defined language), a colon, and a list of <i>file</i> <i>extensions</i> and/or <i>file name patterns</i>. A file extension is specified by preceding the extension with a period (e.g. <b>.c</b>). A file name pattern is specified by enclosing the pattern in parentheses (e.g. <b>([Mm]akefile)</b>). <p>If appropriate support is available from the runtime library of your C compiler, then the file name pattern may contain the usual shell wildcards common on Unix (be sure to quote the option parameter to protect the wildcards from being expanded by the shell before being passed to ctags). You can determine if shell wildcards are available on your platform by examining the output of the <b>--list-features</b> option, which will include <b>wildcards</b> in the compiled feature list; otherwise, the file name patterns are matched against file names using a simple textual comparison.</p> <p>When mapping a file extension with <b>--langmap</b> option, it will first be unmapped from any other languages. (<b>--map-&lt;LANG&gt;</b> option provides more fine-grained control.)</p> <p>If the first character in a <i>&lt;map&gt;</i> is a plus sign ('<b>+</b>'), then the extensions and file name patterns in that map will be appended to the current map for that language; otherwise, the map will replace the current map. For example, to specify that only files with extensions of <b>.c</b> and <b>.x</b> are to be treated as C language files, use <b>--langmap=c:.c.x</b>; to also add files with extensions of <b>.j</b> as Java language files, specify <b>--langmap=c:.c.x,java:+.j</b>. To map makefiles (e.g. files named either <b>Makefile</b>, <b>makefile</b>, or having the extension <b>.mak</b>) to a language called <b>make</b>, specify <b>--langmap=make:([Mm]akefile).mak</b>. To map files having no extension, specify a period not followed by a non-period character (e.g. '<b>.</b>', <b>..x</b>, <b>.x.</b>).</p> <p>To clear the mapping for a particular language (thus inhibiting automatic generation of tags for that language), specify an empty extension list (e.g. <b>--langmap=fortran:</b>). To restore the default language mappings for a particular language, supply the keyword <b>default</b> for the mapping. To specify restore the default language mappings for all languages, specify <b>--langmap=default</b>.</p> <p>Note that file name patterns are tested before file extensions when inferring the language of a file. This order of Universal Ctags is different from Exuberant Ctags. See ctags-incompatibilities(7) for the background of this incompatible change.</p> </dd> 
<dt><b><b>--map-&lt;LANG&gt;=[+|-]&lt;extension&gt;|&lt;pattern&gt;</b></b></dt> 
<dd>This option provides the way to control mapping(s) of file names to languages in a more fine-grained way than <b>--langmap</b> option. <p>In ctags, more than one language can map to a file name <i>&lt;pattern&gt;</i> or file <i>&lt;extension&gt;</i> (<i>N:1 map</i>). Alternatively, <b>--langmap</b> option handle only <i>1:1 map</i>, only one language mapping to one file name <i>&lt;pattern&gt;</i> or file <i>&lt;extension&gt;</i>. A typical N:1 map is seen in C++ and ObjectiveC language; both languages have a map to <b>.h</b> as a file extension.</p> <p>A file extension is specified by preceding the extension with a period (e.g. <b>.c</b>). A file name pattern is specified by enclosing the pattern in parentheses (e.g. <b>([Mm]akefile)</b>). A prefixed plus ('<b>+</b>') sign is for adding, and minus ('<b>-</b>') is for removing. No prefix means replacing the map of <i>&lt;LANG&gt;</i>.</p> <p>Unlike <b>--langmap</b>, <i>&lt;extension&gt;</i> (or <i>&lt;pattern&gt;</i>) is not a list. <b>--map-&lt;LANG&gt;</b> takes one extension (or pattern). However, the option can be specified with different arguments multiple times in a command line.</p> </dd>
</dl><h3>Tags File Contents Options</h3>
<p>See &quot;TAG ENTRIES&quot; about fields, kinds, roles, and extras.</p> <dl> 
<dt><b><b>--excmd=(number|pattern|mix|combine)</b></b></dt> 
<dd>Determines the type of <b>EX</b> command used to locate tags in the source file. [Ignored in etags mode] <p>The valid values for type (either the entire word or the first letter is accepted) are:</p> </dd>
</dl> <dl> 
<dt><b><b>number</b></b></dt> 
<dd>Use only line numbers in the tag file for locating tags. This has four advantages:</dd>
</dl> <dl> 
<dt>1.</dt> 
<dd>Significantly reduces the size of the resulting tag file.</dd> 
<dt>2.</dt> 
<dd>Eliminates failures to find tags because the line defining the tag has changed, causing the pattern match to fail (note that some editors, such as <b>vim</b>, are able to recover in many such instances).</dd> 
<dt>3.</dt> 
<dd>Eliminates finding identical matching, but incorrect, source lines (see &quot;BUGS&quot;).</dd> 
<dt>4.</dt> 
<dd>Retains separate entries in the tag file for lines which are identical in content. In pattern mode, duplicate entries are dropped because the search patterns they generate are identical, making the duplicate entries useless.</dd>
</dl>
<p>However, this option has one significant drawback: changes to the source files can cause the line numbers recorded in the tag file to no longer correspond to the lines in the source file, causing jumps to some tags to miss the target definition by one or more lines. Basically, this option is best used when the source code to which it is applied is not subject to change. Selecting this option type causes the following options to be ignored: <b>-B</b>, <b>-F</b>.</p>
<p><b>number</b> type is ignored in Xref and JSON output formats. Use <b>--_xformat=&quot;...%n&quot;</b> for Xref output format, or <b>--fields=+n-P</b> for JSON output format.</p>
<dl> 
<dt><b><b>pattern</b></b></dt> 
<dd>Use only search patterns for all tags, rather than the line numbers usually used for macro definitions. This has the advantage of not referencing obsolete line numbers when lines have been added or removed since the tag file was generated.</dd> 
<dt><b><b>mixed</b></b></dt> 
<dd>In this mode, patterns are generally used with an exceptions. For Fortran, line numbers are used for common blocks because their corresponding source lines are generally identical, making pattern searches useless for finding all matches. <p>Exuberant Ctags has one more exception; for C, line numbers are used for macro definition tags. Universal Ctags doesn't have this exception for C.</p> <p>This was the default format generated by the original ctags and is, therefore, retained as the default for this option.</p> </dd> 
<dt><b><b>combine</b></b></dt> 
<dd>Concatenate the line number and pattern with a semicolon in between.</dd>
</dl>
<dl> 
<dt><b><b>-n</b></b></dt> 
<dd>Equivalent to <b>--excmd=number</b>.</dd> 
<dt><b><b>-N</b></b></dt> 
<dd>Equivalent to <b>--excmd=pattern</b>.</dd> 
<dt><b><b>--extras=[+|-][&lt;flags&gt;|*]</b></b></dt> 
<dd>Specifies whether to include extra tag entries for certain kinds of information. See also &quot;Extras&quot; subsection to know what are extras. <p>The parameter <i>&lt;flags&gt;</i> is a set of one-letter flags (and/or long-name flags), each representing one kind of extra tag entry to include in the tag file. If flags is preceded by either the '<b>+</b>' or '<b>-</b>' character, the effect of each flag is added to, or removed from, those currently enabled; otherwise the flags replace any current settings. All entries are included if '<b>*</b>' is given.</p> <p>This <b>--extras=</b> option is for controlling extras common in all languages (or language-independent extras). Universal Ctags also supports language-specific extras. (See &quot;Language-specific fields and extras&quot; about the concept). Use <b>--extras-&lt;LANG&gt;=</b> option for controlling them.</p> </dd> 
<dt><b><b>--extras-(&lt;LANG&gt;|all)=[+|-][&lt;flags&gt;|*]</b></b></dt> 
<dd>Specifies whether to include extra tag entries for certain kinds of information for language <i>&lt;LANG&gt;</i>. Universal Ctags introduces language-specific extras. See &quot;Language-specific fields and extras&quot; about the concept. This option is for controlling them. <p>Specifies <b>all</b> as <i>&lt;LANG&gt;</i> to apply the parameter <i>&lt;flags&gt;</i> to all languages; all extras are enabled with specifying '<b>*</b>' as the parameter flags. If specifying nothing as the parameter flags (<b>--extras-all=</b>), all extras are disabled. These two combinations are useful for testing.</p> <p>Check the output of the <b>--list-extras=&lt;LANG&gt;</b> option for the extras of specific language <i>&lt;LANG&gt;</i>.</p> </dd> 
<dt><b><b>--fields=[+|-][&lt;flags&gt;|*]</b></b></dt> 
<dd>Specifies which language-independent fields are to be included in the tag entries. Language-independent fields are extension fields which are common in all languages. See &quot;TAG FILE FORMAT&quot; section, and &quot;Extension fields&quot; subsection, for details of extension fields. <p>The parameter <i>&lt;flags&gt;</i> is a set of one-letter or long-name flags, each representing one type of extension field to include. Each flag or group of flags may be preceded by either '<b>+</b>' to add it to the default set, or '<b>-</b>' to exclude it. In the absence of any preceding '<b>+</b>' or '<b>-</b>' sign, only those fields explicitly listed in flags will be included in the output (i.e. overriding the default set). All fields are included if '<b>*</b>' is given.</p> <p>This option is ignored if the option <b>--format=1</b> (legacy tag file format) has been specified.</p> <p>Use <b>--fields-&lt;LANG&gt;=</b> option for controlling language-specific fields.</p> </dd> 
<dt><b><b>--fields-(&lt;LANG&gt;|all)=[+|-][&lt;flags&gt;|*]</b></b></dt> 
<dd>Specifies which language-specific fields are to be included in the tag entries. Universal Ctags supports language-specific fields. (See &quot;Language-specific fields and extras&quot; about the concept). <p>Specify <b>all</b> as <i>&lt;LANG&gt;</i> to apply the parameter <i>&lt;flags&gt;</i> to all languages; all fields are enabled with specifying '<b>*</b>' as the parameter flags. If specifying nothing as the parameter <i>&lt;flags&gt;</i> (i.e. <b>--fields-all=</b>), all fields are disabled. These two combinations are useful for testing.</p> <p>See the description of <b>--fields=[+|-][&lt;flags&gt;|*]</b> about <i>&lt;flags&gt;</i>.</p> <p>Use <b>--fields=</b> option for controlling language-independent fields.</p> </dd> 
<dt><b><b>--kinds-(&lt;LANG&gt;|all)=[+|-](&lt;kinds&gt;|*)</b></b></dt> 
<dd>Specifies a list of language-specific <i>&lt;kinds&gt;</i> of tags (or kinds) to include in the output file for a particular language, where <i>&lt;LANG&gt;</i> is case-insensitive and is one of the built-in language names (see the <b>--list-languages</b> option for a complete list). <p>The parameter <i>&lt;kinds&gt;</i> is a group of one-letter or long-name flags designating kinds of tags (particular to the language) to either include or exclude from the output. The specific sets of flags recognized for each language, their meanings and defaults may be list using the <b>--list-kinds-full</b> option.</p> <p>Each letter or group of letters may be preceded by either '<b>+</b>' to add it to, or '<b>-</b>' to remove it from, the default set. In the absence of any preceding '<b>+</b>' or '<b>-</b>' sign, only those kinds explicitly listed in kinds will be included in the output (i.e. overriding the default for the specified language).</p> <p>Specify '<b>*</b>' as the parameter to include all kinds implemented in <i>&lt;LANG&gt;</i> in the output. Furthermore if <b>all</b> is given as <i>&lt;LANG&gt;</i>, specification of the parameter <b>kinds</b> affects all languages defined in ctags. Giving <b>all</b> makes sense only when '<b>*</b>' or '<b>F</b>' is given as the parameter <b>kinds</b>.</p> <p>As an example for the C language, in order to add prototypes and external variable declarations to the default set of tag kinds, but exclude macros, use <b>--kinds-c=+px-d</b>; to include only tags for functions, use <b>--kinds-c=f</b>.</p> <p>Some kinds of C and C++ languages are synchronized; enabling (or disabling) a kind in one language enables the kind having the same one-letter and long-name in the other language. See also the description of <b>MASTER</b> column of <b>--list-kinds-full</b>.</p> </dd>
</dl><dl> 
<dt><b><b>--pattern-length-limit=&lt;N&gt;</b></b></dt> 
<dd>Truncate patterns of tag entries after <i>&lt;N&gt;</i> characters. Disable by setting to 0 (default is 96). <p>An input source file with long lines and multiple tag matches per line can generate an excessively large tags file with an unconstrained pattern length. For example, running ctags on a minified JavaScript source file often exhibits this behavior.</p> <p>The truncation avoids cutting in the middle of a UTF-8 code point spanning multiple bytes to prevent writing invalid byte sequences from valid input files. This handling allows for an extra 3 bytes above the configured limit in the worse case of a 4 byte code point starting right before the limit. Please also note that this handling is fairly naive and fast, and although it is resistant against any input, it requires a valid input to work properly; it is not guaranteed to work as the user expects when dealing with partially invalid UTF-8 input. This also partially affect non-UTF-8 input, if the byte sequence at the truncation length looks like a multibyte UTF-8 sequence. This should however be rare, and in the worse case will lead to including up to an extra 3 bytes above the limit.</p> </dd> 
<dt><b><b>--pseudo-tags=[+|-](&lt;pseudo-tag&gt;|*)</b></b></dt> 
<dd>Enable/disable emitting pseudo-tag named <i>&lt;pseudo-tag&gt;</i>. If '<b>*</b>' is given, enable/disable emitting all pseudo-tags.</dd> 
<dt><b><b>--put-field-prefix</b></b></dt> 
<dd>Put <b>UCTAGS</b> as prefix for the name of fields newly introduced in Universal Ctags. <p>Some fields are newly introduced in Universal Ctags and more will be introduced in the future. Other tags generators may also introduce their specific fields.</p> <p>In such a situation, there is a concern about conflicting field names; mixing tags files generated by multiple tags generators including Universal Ctags is difficult. This option provides a workaround for such station.</p> </dd>
</dl> 
<pre>$ ctags --fields='{line}{end}' -o - hello.c
main    hello.c /^main(int argc, char **argv)$/;&quot;       f       line:3  end:6
$ ctags --put-field-prefix --fields='{line}{end}' -o - hello.c
main    hello.c /^main(int argc, char **argv)$/;&quot;       f       line:3  UCTAGSend:6
</pre>
<p>In the above example, the prefix is put to <b>end</b> field which is newly introduced in Universal Ctags.</p>
<dl> 
<dt><b><b>--roles-(&lt;LANG&gt;|all).(&lt;kind&gt;|*)=[+|-][&lt;roles&gt;|*]</b></b></dt> 
<dd>Specifies a list of kind-specific roles of tags to include in the output file for a particular language. <i>&lt;kind&gt;</i> specifies the kind where the <i>&lt;roles&gt;</i> are defined. <i>&lt;LANG&gt;</i> specifies the language where the kind is defined. Each role in <i>&lt;roles&gt;</i> must be surrounded by braces (e.g. <b>{system}</b> for a role named &quot;system&quot;). <p>Like <b>--kinds-&lt;LANG&gt;</b> option, '<b>+</b>' is for adding the role to the list, and '<b>-</b>' is for removing from the list. '<b>*</b>' is for including all roles of the kind to the list. The option with no argument makes the list empty.</p> <p>Both a one-letter flag or a long name flag surrounded by braces are acceptable for specifying a kind (e.g. <b>--roles-C.h=+{system}{local}</b> or <b>--roles-C.{header}=+{system}{local}</b>). '<b>*</b>' can be used for <i>&lt;KIND&gt;</i> only for adding/removing all roles of all kinds in a language to/from the list (e.g. <b>--roles-C.*=*</b> or <b>--roles-C.*=</b>).</p> <p><b>all</b> can be used for <i>&lt;LANG&gt;</i> only for adding/removing all roles of all kinds in all languages to/from the list (e.g. <b>--roles-all.*=*</b> or <b>--roles-all.*=</b>).</p> </dd> 
<dt><b><b>--tag-relative=(yes|no|always|never)</b></b></dt> 
<dd>Specifies how the file paths recorded in the tag file. The default is <b>yes</b> when running in etags mode (see the <b>-e</b> option), <b>no</b> otherwise.</dd>
</dl> <dl> 
<dt><b><b>yes</b></b></dt> 
<dd>indicates that the file paths recorded in the tag file should be <i>relative to the directory containing the tag file</i> unless the files supplied on the command line are specified with absolute paths.</dd> 
<dt><b><b>no</b></b></dt> 
<dd>indicates that the file paths recorded in the tag file should be <i>relative to the current directory</i> unless the files supplied on the command line are specified with absolute paths.</dd> 
<dt><b><b>always</b></b></dt> 
<dd>indicates the recorded file paths should be relative even if source file names are passed in with absolute paths.</dd> 
<dt><b><b>never</b></b></dt> 
<dd>indicates the recorded file paths should be absolute even if source file names are passed in with relative paths.</dd>
</dl>
<dl> 
<dt><b><b>--use-slash-as-filename-separator[=(yes|no)]</b></b></dt> 
<dd>Uses slash ('<b>/</b>') character as filename separators instead of backslash ('<b>\</b>') character when printing <b>input:</b> field. The default is <b>yes</b> for the default &quot;u-ctags&quot; output format, and <b>no</b> for the other formats. <p><b>TAG_OUTPUT_FILESEP</b> pseudo tag is for representing the choice of filename separators with this option. See also ctags-client-tools(7).</p> <p>This option is available on MS Windows only.</p> </dd> 
<dt><b><b>-B</b></b></dt> 
<dd>Use backward searching patterns (e.g. <b>?pattern?</b>). [Ignored in etags mode]</dd> 
<dt><b><b>-F</b></b></dt> 
<dd>Use forward searching patterns (e.g. <b>/pattern/</b>) (default). [Ignored in etags mode]</dd>
</dl><h3>Option File Options</h3> <dl> 
<dt><b><b>--options=&lt;pathname&gt;</b></b></dt> 
<dd>Read additional options from file or directory. <p>ctags searches <i>&lt;pathname&gt;</i> in the optlib path list first. If ctags cannot find a file or directory in the list, ctags reads a file or directory at the specified <i>&lt;pathname&gt;</i>.</p> <p>If a file is specified, it should contain one option per line. If a directory is specified, files suffixed with <b>.ctags</b> under it are read in alphabetical order.</p> <p>As a special case, if <b>--options=NONE</b> is specified as the first option on the command line, preloading is disabled; the option will disable the automatic reading of any configuration options from a file (see &quot;FILES&quot;).</p> </dd> 
<dt><b><b>--options-maybe=&lt;pathname&gt;</b></b></dt> 
<dd>Same as <b>--options</b> but doesn't cause an error if file (or directory) specified with <i>&lt;pathname&gt;</i> doesn't exist.</dd> 
<dt><b><b>--optlib-dir=[+]&lt;directory&gt;</b></b></dt> 
<dd>Add an optlib <i>&lt;directory&gt;</i> to or reset the optlib path list. See &quot;Default optlib path list&quot; about the default elements for optlib path list.</dd>
</dl><h3>optlib Options</h3>
<p>See ctags-optlib(7) for details of each option.</p> <dl> 
<dt><b><b>--kinddef-&lt;LANG&gt;=&lt;letter&gt;,&lt;name&gt;,&lt;description&gt;</b></b></dt> 
<dd>Define a kind for <i>&lt;LANG&gt;</i>. Don't be confused this with <b>--kinds-&lt;LANG&gt;</b>.</dd> 
<dt><b><b>--langdef=&lt;name&gt;</b></b></dt> 
<dd>Defines a new user-defined language, <i>&lt;name&gt;</i>, to be parsed with regular expressions.</dd> 
<dt><b><b>--mline-regex-&lt;LANG&gt;=/&lt;line_pattern&gt;/&lt;name_pattern&gt;/&lt;kind-spec&gt;/[&lt;flags&gt;]</b></b></dt> 
<dd>Define multi-line regular expression for locating tags in specific language.</dd> 
<dt><b><b>--regex-&lt;LANG&gt;=/&lt;line_pattern&gt;/&lt;name_pattern&gt;/&lt;kind-spec&gt;/[&lt;flags&gt;]</b></b></dt> 
<dd>Define single-line regular expression for locating tags in specific language.</dd>
</dl><h3>Language Specific Options</h3> <dl> 
<dt><b><b>--if0[=(yes|no)]</b></b></dt> 
<dd>Indicates a preference as to whether code within an &quot;<b>#if 0</b>&quot; branch of a preprocessor conditional should be examined for non-macro tags (macro tags are always included). Because the intent of this construct is to disable code, the default value of this option is <b>no</b> (disabled). <p>Note that this indicates a preference only and does not guarantee skipping code within an &quot;<b>#if 0</b>&quot; branch, since the fall-back algorithm used to generate tags when preprocessor conditionals are too complex follows all branches of a conditional.</p> </dd> 
<dt><b><b>--line-directives[=(yes|no)]</b></b></dt> 
<dd>Specifies whether <b>#line</b> directives should be recognized. These are present in the output of a preprocessor and contain the line number, and possibly the file name, of the original source file(s) from which the preprocessor output file was generated. This option is off by default. <p>When enabled, this option will cause ctags to generate tag entries marked with the file names and line numbers of their locations original source file(s), instead of their actual locations in the preprocessor output. The actual file names placed into the tag file will have the same leading path components as the preprocessor output file, since it is assumed that the original source files are located relative to the preprocessor output file (unless, of course, the <b>#line</b> directive specifies an absolute path).</p> <p>Note: This option is generally only useful when used together with the <b>--excmd=number</b> (<b>-n</b>) option. Also, you may have to use either the <b>--langmap</b> or <b>--language-force</b> option if the extension of the preprocessor output file is not known to ctags.</p> </dd> 
<dt><b><b>-D &lt;macro&gt;=&lt;definition&gt;</b></b></dt> 
<dd>Defines a C preprocessor <i>&lt;macro&gt;</i>. This emulates the behavior of the corresponding gcc option. All types of macros are supported, including the ones with parameters and variable arguments. Stringification, token pasting and recursive macro expansion are also supported. This extends the function provided by <b>-I</b> option.</dd> 
<dt><b><b>-h (&lt;list&gt;|default)</b></b></dt> 
<dd>Specifies a <i>&lt;list&gt;</i> of file extensions, separated by periods, which are to be interpreted as include (or header) files. To indicate files having no extension, use a period not followed by a non-period character (e.g. '<b>.</b>', <b>..x</b>, <b>.x.</b>). <p>This option only affects how the scoping of particular kinds of tags are interpreted (i.e. whether or not they are considered as globally visible or visible only within the file in which they are defined); it does not map the extension to any particular language. Any tag which is located in a non-include file and cannot be seen (e.g. linked to) from another file is considered to have file-limited (e.g. static) scope. No kind of tag appearing in an include file will be considered to have file-limited scope.</p> <p>If the first character in the list is '<b>+</b>', then the extensions in the list will be appended to the current list; otherwise, the list will replace the current list. See, also, the <b>fileScope</b>/<b>F</b> flag of <b>--extras</b> option.</p> <p>The default list is <b>.h.H.hh.hpp.hxx.h++.inc.def</b>. To restore the default list, specify &quot;<b>-h</b> <b>default</b>&quot;.</p> <p>Note that if an extension supplied to this option is not already mapped to a particular language (see &quot;Determining file language&quot;, above), you will also need to use either the <b>--map-&lt;LANG&gt;</b>, <b>--langmap</b> or <b>--language-force</b> option.</p> </dd> 
<dt><b><b>-I &lt;identifier-list&gt;</b></b></dt> 
<dd>Specifies a <i>&lt;identifier-list&gt;</i> of identifiers which are to be specially handled while parsing C and C++ source files. This option is specifically provided to handle special cases arising through the use of preprocessor macros. When the identifiers listed are simple identifiers, these identifiers will be ignored during parsing of the source files. <p>If an identifier is suffixed with a '<b>+</b>' character (i.e. &quot;<b>-I FOO+</b>&quot;), ctags will also ignore any parenthesis-enclosed argument list which may immediately follow the identifier in the source files. See the example of &quot;<b>-I</b> <b>MODULE_VERSION+</b>&quot; below.</p> <p>If two identifiers are separated with the '<b>=</b>' character (i.e. <b>-I FOO=BAR</b>), the first identifiers is replaced by the second identifiers for parsing purposes. The list of identifiers may be supplied directly on the command line or read in from a separate file. See the example of &quot;<b>-I CLASS=class</b>&quot; below.</p> <p>If the first character of <i>&lt;identifier-list&gt;</i> is '<b>@</b>', '<b>.</b>' or a pathname separator ('<b>/</b>' or '<b>\</b>'), or the first two characters specify a drive letter (e.g. <b>C:</b>), the parameter <i>&lt;identifier-list&gt;</i> will be interpreted as a filename from which to read a list of identifiers, one per input line.</p> <p>Otherwise, <i>&lt;identifier-list&gt;</i> is a list of identifiers (or identifier pairs) to be specially handled, each delimited by either a comma or by white space (in which case the list should be quoted to keep the entire list as one command line argument).</p> <p>Multiple <b>-I</b> options may be supplied. To clear the list of ignore identifiers, supply a single dash ('<b>-</b>') for <i>&lt;identifier-list&gt;</i>.</p> <p>This feature is useful when preprocessor macros are used in such a way that they cause syntactic confusion due to their presence. Indeed, this is the best way of working around a number of problems caused by the presence of syntax-busting macros in source files (see &quot;CAVEATS&quot;). Some examples will illustrate this point.</p> </dd>
</dl> 
<pre>int foo ARGDECL4(void *, ptr, long int, nbytes)
</pre>
<p>In the above example, the macro <b>ARGDECL4</b> would be mistakenly interpreted to be the name of the function instead of the correct name of <b>foo</b>. Specifying &quot;<b>-I ARGDECL4</b>&quot; results in the correct behavior.</p> 
<pre>/* creates an RCS version string in module */
MODULE_VERSION(&quot;$Revision$&quot;)
</pre>
<p>In the above example the macro invocation looks too much like a function definition because it is not followed by a semicolon (indeed, it could even be followed by a global variable definition that would look much like a K&amp;R style function parameter declaration). In fact, this seeming function definition could possibly even cause the rest of the file to be skipped over while trying to complete the definition. Specifying &quot;<b>-I MODULE_VERSION+</b>&quot; would avoid such a problem.</p> 
<pre>CLASS Example {
        // your content here
};
</pre>
<p>The example above uses <b>CLASS</b> as a preprocessor macro which expands to something different for each platform. For instance <b>CLASS</b> may be defined as <b>class __declspec(dllexport)</b> on Win32 platforms and simply <b>class</b> on UNIX. Normally, the absence of the C++ keyword <b>class</b> would cause the source file to be incorrectly parsed. Correct behavior can be restored by specifying &quot;<b>-I CLASS=class</b>&quot;.</p>
<dl> 
<dt><b><b>--param-&lt;LANG&gt;.&lt;name&gt;=&lt;argument&gt;</b></b></dt> 
<dd>Set a <i>&lt;LANG&gt;</i> specific parameter, a parameter specific to the <i>&lt;LANG&gt;</i>. <p>Available parameters can be listed with <b>--list-params</b>.</p> </dd>
</dl><h3>Listing Options</h3> <dl> 
<dt><b><b>--list-aliases[=(&lt;language&gt;|all)]</b></b></dt> 
<dd>Lists the aliases for either the specified <i>&lt;language&gt;</i> or <b>all</b> languages, and then exits. <b>all</b> is used as default value if the option argument is omitted. The aliases are used when heuristically testing a language parser for a source file.</dd> 
<dt><b><b>--list-excludes</b></b></dt> 
<dd>Lists the current exclusion patterns used to exclude files.</dd> 
<dt><b><b>--list-extras[=(&lt;language&gt;|NONE|all)]</b></b></dt> 
<dd>Lists the extras recognized for either the specified <i>&lt;language&gt;</i> or <b>all</b> languages. If <b>NONE</b> is specified, it lists only extras common in all languages. See &quot;Extras&quot; subsection to know what are extras. <b>all</b> is used as default value if the option argument is omitted. <p>An extra can be enabled or disabled with <b>--extras=</b> for common extras in all languages, or <b>--extras-&lt;LANG&gt;=</b> for the specified language. These option takes one-letter flag or long-name flag as a parameter for specifying an extra.</p> <p>The meaning of columns in output are as follows:</p> </dd>
</dl> <dl> 
<dt><b>LETTER</b></dt> 
<dd>One-letter flag. '<b>-</b>' means the extra does not have one-letter flag.</dd> 
<dt><b>NAME</b></dt> 
<dd>Long-name flag. The long-name is used in <b>extras</b> field.</dd> 
<dt><b>ENABLED</b></dt> 
<dd>Whether the extra is enabled or not. It takes <b>yes</b> or <b>no</b>.</dd> 
<dt><b>LANGUAGE</b></dt> 
<dd>The name of language if the extra is owned by a parser. <b>NONE</b> means the extra is common in parsers.</dd> 
<dt><b>DESCRIPTION</b></dt> 
<dd>Human readable description for the extra.</dd>
</dl>
<dl> 
<dt><b><b>--list-features</b></b></dt> 
<dd>Lists the compiled features.</dd> 
<dt><b><b>--list-fields[=(&lt;language&gt;|NONE|all)]</b></b></dt> 
<dd>Lists the fields recognized for either the specified <i>&lt;language&gt;</i> or <b>all</b> languages. If <b>NONE</b> is specified, it lists only fields common in all languages. See &quot;Extension fields&quot; subsection to know what are fields. <b>all</b> is used as default value if the option argument is omitted. <p>The meaning of columns are as follows:</p> </dd>
</dl> <dl> 
<dt><b>LETTER</b></dt> 
<dd>One-letter flag. '<b>-</b>' means the field does not have one-letter flag.</dd> 
<dt><b>NAME</b></dt> 
<dd>Long-name of field.</dd> 
<dt><b>ENABLED</b></dt> 
<dd>Whether the field is enabled or not. It takes <b>yes</b> or <b>no</b>.</dd> 
<dt><b>LANGUAGE</b></dt> 
<dd>The name of language if the field is owned by a parser. <b>NONE</b> means that the field is a language-independent field which is common in all languages.</dd> 
<dt><b>JSTYPE</b></dt> 
<dd>JSON type used in printing the value of field when <b>--output-format=json</b> is specified. See ctags-client-tools(7).</dd> 
<dt><b>FIXED</b></dt> 
<dd>Whether this field can be disabled or not in tags output. <p>Some fields are printed always in tags output. They have <b>yes</b> as the value for this column.</p> <p>Unlike the tag output mode, JSON output mode allows disabling any fields.</p> </dd> 
<dt><b>OP</b></dt> 
<dd>How this field can be accessed from optscript code. This field is for Universal Ctags developers.</dd> 
<dt><b>DESCRIPTION</b></dt> 
<dd>Human readable description for the field.</dd>
</dl>
<dl> 
<dt><b><b>--list-kinds[=(&lt;language&gt;|all)]</b></b></dt> 
<dd>Subset of <b>--list-kinds-full</b>. This option is kept for backward-compatibility with Exuberant Ctags. <p>This option prints only LETTER, DESCRIPTION, and ENABLED fields of <b>--list-kinds-full</b> output. However, the presentation of ENABLED column is different from that of <b>--list-kinds-full</b> option; <b>[off]</b> follows after description if the kind is disabled, and nothing follows if enabled. The most of all kinds are enabled by default.</p> <p>The critical weakness of this option is that this option does not print the name of kind. Universal Ctags introduces <b>--list-kinds-full</b> because it considers that names are important.</p> <p>This option does not work with <b>--machinable</b> nor <b>--with-list-header</b>.</p> </dd> 
<dt><b><b>--list-kinds-full[=(&lt;language&gt;|all)]</b></b></dt> 
<dd>Lists the tag kinds recognized for either the specified <i>&lt;language&gt;</i> or <b>all</b> languages, and then exits. See &quot;Kinds&quot; subsection to learn what kinds are. <b>all</b> is used as default value if the option argument is omitted. <p>Each kind of tag recorded in the tag file is represented by a one-letter flag, or a long-name flag. They are also used to filter the tags placed into the output through use of the <b>--kinds-&lt;LANG&gt;</b> option.</p> <p>The meaning of columns are as follows:</p> </dd>
</dl> <dl> 
<dt><b>LANGUAGE</b></dt> 
<dd>The name of language having the kind.</dd> 
<dt><b>LETTER</b></dt> 
<dd>One-letter flag. This must be unique in a language.</dd> 
<dt><b>NAME</b></dt> 
<dd>The long-name flag of the kind. This can be used as the alternative to the one-letter flag described above. If enabling <b>K</b> field with <b>--fields=+K</b>, ctags uses long-names instead of one-letters in tags output. To enable/disable a kind with <b>--kinds-&lt;LANG&gt;</b> option, long-name surrounded by braces instead of one-letter. See &quot;Letters and names&quot; for details. This must be unique in a language.</dd> 
<dt><b>ENABLED</b></dt> 
<dd>Whether the kind is enabled or not. It takes <b>yes</b> or <b>no</b>.</dd> 
<dt><b>REFONLY</b></dt> 
<dd>Whether the kind is specialized for reference tagging or not. If the column is <b>yes</b>, the kind is for reference tagging, and it is never used for definition tagging. See also &quot;TAG ENTRIES&quot;.</dd> 
<dt><b>NROLES</b></dt> 
<dd>The number of roles this kind has. See also &quot;Roles&quot;.</dd> 
<dt><b>MASTER</b></dt> 
<dd>The master parser controlling enablement of the kind. A kind belongs to a language (owner) in Universal Ctags; enabling and disabling a kind in a language has no effect on a kind in another language even if both kinds has the same one-letter flag and/or the same long-name flag. In other words, the namespace of kinds are separated by language. <p>However, Exuberant Ctags does not separate the kinds of C and C++. Enabling/disabling kindX in C language enables/disables a kind in C++ language having the same long-name flag with kindX. To emulate this behavior in Universal Ctags, a concept named <i>master parser</i> is introduced. Enabling/disabling some kinds are synchronized under the control of a master language.</p> </dd>
</dl> 
<pre>$ ctags --kinds-C=+'{local}' --list-kinds-full \
  | grep -E '^(#|C\+\+ .* local)'
#LANGUAGE  LETTER NAME   ENABLED REFONLY NROLES MASTER DESCRIPTION
C++        l      local  yes     no      0      C      local variables
$ ctags --kinds-C=-'{local}' --list-kinds-full \
  | grep -E '^(#|C\+\+ .* local)'
#LANGUAGE  LETTER NAME   ENABLED REFONLY NROLES MASTER DESCRIPTION
C++        l      local  no      no      0      C      local variables
</pre>
<p>You see <b>ENABLED</b> field of <b>local</b> kind of C++ language is changed Though <b>local</b> kind of C language is enabled/disabled. If you swap the languages, you see the same result.</p>
<dl> 
<dt><b>DESCRIPTION</b></dt> 
<dd>Human readable description for the kind.</dd>
</dl>
<dl> 
<dt><b><b>--list-languages</b></b></dt> 
<dd>Lists the names of the languages understood by ctags, and then exits. These language names are case insensitive and may be used in many other options like <b>--language-force</b>, <b>--languages</b>, <b>--kinds-&lt;LANG&gt;</b>, <b>--regex-&lt;LANG&gt;</b>, and so on. <p>Each language listed is disabled if followed by <b>[disabled]</b>. To use the parser for such a language, specify the language as an argument of <b>--languages=+</b> option.</p> <p><b>--machinable</b> and <b>--with-list-header</b> options are ignored if they are specified with this option.</p> </dd> 
<dt><b><b>--list-map-extensions[=(&lt;language&gt;|all)]</b></b></dt> 
<dd>Lists the file extensions which associate a file name with a language for either the specified <i>&lt;language&gt;</i> or <b>all</b> languages, and then exits. <b>all</b> is used as default value if the option argument is omitted.</dd> 
<dt><b><b>--list-map-patterns[=(&lt;language&gt;|all)]</b></b></dt> 
<dd>Lists the file name patterns which associate a file name with a language for either the specified <i>&lt;language&gt;</i> or <b>all</b> languages, and then exits. <b>all</b> is used as default value if the option argument is omitted.</dd> 
<dt><b><b>--list-maps[=(&lt;language&gt;|all)]</b></b></dt> 
<dd>Lists file name patterns and the file extensions which associate a file name with a language for either the specified <i>&lt;language&gt;</i> or <b>all</b> languages, and then exits. <b>all</b> is used as default value if the option argument is omitted. <p>To list the file extensions or file name patterns individually, use <b>--list-map-extensions</b> or <b>--list-map-patterns</b> option. See the <b>--langmap</b> option, and &quot;Determining file language&quot;, above.</p> <p>This option does not work with <b>--machinable</b> nor <b>--with-list-header</b>.</p> </dd> 
<dt><b><b>--list-mline-regex-flags</b></b></dt> 
<dd>Output list of flags which can be used in a multiline regex parser definition. See ctags-optlib(7).</dd> 
<dt><b><b>--list-output-formats</b></b></dt> 
<dd>Lists the output formats that can be used in <b>--output-format</b> option. <p><b>NULLTAG</b> column represetns whether the format supports <i>null tags</i> or not. See <b>nulltag</b>/<b>z</b> in &quot;Extras&quot; about the null tags.</p> <p>(since verison 6.2.0)</p> </dd> 
<dt><b><b>--list-params[=(&lt;language&gt;|all)]</b></b></dt> 
<dd>Lists the parameters for either the specified <i>&lt;language&gt;</i> or <b>all</b> languages, and then exits. <b>all</b> is used as default value if the option argument is omitted.</dd> 
<dt><b><b>--list-pseudo-tags</b></b></dt> 
<dd>Output list of pseudo-tags.</dd> 
<dt><b><b>--list-regex-flags</b></b></dt> 
<dd>Lists the flags that can be used in <b>--regex-&lt;LANG&gt;</b> option. See ctags-optlib(7).</dd> 
<dt><b><b>--list-roles[=(&lt;language&gt;|all)[.(&lt;kind-specs&gt;|*)]]</b></b></dt> 
<dd>List the roles for either the specified <i>&lt;language&gt;</i> or <b>all</b> languages. <b>all</b> is used as default value if the option argument is omitted. <p>If the parameter <i>&lt;kindspecs&gt;</i> is given after the parameter <i>&lt;language&gt;</i> or <b>all</b> with concatenating with '<b>.</b>', list only roles defined in the kinds. Both one-letter flags and long name flags surrounded by braces are acceptable as the parameter <i>&lt;kindspecs&gt;</i>.</p> <p>The meaning of columns are as follows:</p> </dd>
</dl> <dl> 
<dt><b>LANGUAGE</b></dt> 
<dd>The name of language having the role.</dd> 
<dt><b>KIND(L/N)</b></dt> 
<dd>The one-letter flag and the long-name flag of kind having the role.</dd> 
<dt><b>NAME</b></dt> 
<dd>The long-name flag of the role.</dd> 
<dt><b>ENABLED</b></dt> 
<dd>Whether the kind is enabled or not. It takes <b>yes</b> or <b>no</b>.</dd> 
<dt><b>DESCRIPTION</b></dt> 
<dd>Human readable description for the role.</dd>
</dl>
<dl> 
<dt><b><b>--list-subparsers[=(&lt;baselang&gt;|all)]</b></b></dt> 
<dd>Lists the subparsers for a base language for either the specified <i>&lt;baselang&gt;</i> or <b>all</b> languages, and then exits. <b>all</b> is used as default value if the option argument is omitted.</dd> 
<dt><b><b>--machinable[=(yes|no)]</b></b></dt> 
<dd>Use tab character as separators for <b>--list-</b> option output. It may be suitable for scripting. See &quot;List options&quot; for considered use cases. Disabled by default.</dd> 
<dt><b><b>--with-list-header[=(yes|no)]</b></b></dt> 
<dd>Print headers describing columns in <b>--list-</b> option output. See also &quot;List options&quot;.</dd>
</dl><h3>Miscellaneous Options</h3> <dl> 
<dt><b><b>--help</b></b></dt> 
<dd>Prints to standard output a detailed usage description, and then exits.</dd> 
<dt><b><b>-?</b></b></dt> 
<dd>Equivalent to <b>--help</b>.</dd> 
<dt><b><b>--help-full</b></b></dt> 
<dd>Prints to standard output a detailed usage description including experimental features, and then exits. Visit &lt;https://docs.ctags.io/&gt; for information about the latest exciting experimental features.</dd> 
<dt><b><b>--license</b></b></dt> 
<dd>Prints a summary of the software license to standard output, and then exits.</dd> 
<dt><b><b>--print-language</b></b></dt> 
<dd>Just prints the language parsers for specified source files, and then exits.</dd> 
<dt><b><b>--quiet[=(yes|no)]</b></b></dt> 
<dd>Write fewer messages (default is <b>no</b>).</dd> 
<dt><b><b>--totals[=(yes|no|extra)]</b></b></dt> 
<dd>Prints statistics about the source files read and the tag file written during the current invocation of ctags. This option is <b>no</b> by default. <p>The <b>extra</b> value prints parser specific statistics for parsers gathering such information.</p> </dd> 
<dt><b><b>--verbose[=(yes|no)]</b></b></dt> 
<dd>Enable verbose mode. This prints out information on option processing and a brief message describing what action is being taken for each file considered by ctags. Normally, ctags does not read command line arguments until after options are read from the configuration files (see &quot;FILES&quot;, below). However, if this option is the first argument on the command line, it will take effect before any options are read from these sources. The default is <b>no</b>.</dd> 
<dt><b><b>-V</b></b></dt> 
<dd>Equivalent to <b>--verbose</b>.</dd> 
<dt><b><b>--version[=&lt;language&gt;|NONE]</b></b></dt> 
<dd>Prints a version identifier for ctags to standard output, and then exits. This is guaranteed to always contain the string &quot;Universal Ctags&quot;. See also the description for <b>TAG_PROGRAM_VERSION</b> and <b>TAG_OUTPUT_VERSION</b> in ctags-client-tools(7). <p>If <b>NONE</b> is given, prints the version identifier in a simplified way.</p> <p>If <i>&lt;language&gt;</i> is given, print the version identifier for the parser for <i>&lt;language&gt;</i>. See also the description for <b>TAG_PARSER_VERSION</b> in ctags-client-tools(7).</p> </dd>
</dl><h3>Obsoleted Options</h3>
<p>These options are kept for backward-compatibility with Exuberant Ctags.</p> <dl> 
<dt><b><b>-w</b></b></dt> 
<dd>This option is silently ignored for backward-compatibility with the ctags of SVR4 Unix.</dd> 
<dt><b><b>--file-scope[=(yes|no)]</b></b></dt> 
<dd>This options is removed. Use <b>--extras=[+|-]F</b> or <b>--extras=[+|-]{fileScope}</b> instead.</dd> 
<dt><b><b>--extra=[+|-][&lt;flags&gt;|*]</b></b></dt> 
<dd>Equivalent to <b>--extras=[+|-][&lt;flags&gt;|*]</b>, which was introduced to make the option naming convention align to the other options like <b>--kinds-&lt;LANG&gt;=</b> and <b>--fields=</b>.</dd> 
<dt><b><b>--&lt;LANG&gt;-kinds=[+|-](&lt;kinds&gt;|*)</b></b></dt> 
<dd>This option is obsolete. Use <b>--kinds-&lt;LANG&gt;=...</b> instead.</dd>
</dl><h2>OPERATIONAL DETAILS</h2>
<p>As ctags considers each source file name in turn, it tries to determine the language of the file by applying tests described in &quot;Determining file language&quot;.</p>
<p>If a language was identified, the file is opened and then the appropriate language parser is called to operate on the currently open file. The parser parses through the file and adds an entry to the tag file for each language object it is written to handle. See &quot;TAG FILE FORMAT&quot;, below, for details on these entries.</p> <h3>Notes for C/C++ Parser</h3>
<p>This implementation of ctags imposes no formatting requirements on C code as do legacy implementations. Older implementations of ctags tended to rely upon certain formatting assumptions in order to help it resolve coding dilemmas caused by preprocessor conditionals.</p>
<p>In general, ctags tries to be smart about conditional preprocessor directives. If a preprocessor conditional is encountered within a statement which defines a tag, ctags follows only the first branch of that conditional (except in the special case of <b>#if 0</b>, in which case it follows only the last branch). The reason for this is that failing to pursue only one branch can result in ambiguous syntax, as in the following example:</p> 
<pre>#ifdef TWO_ALTERNATIVES
struct {
#else
union {
#endif
        short a;
        long b;
}
</pre>
<p>Both branches cannot be followed, or braces become unbalanced and ctags would be unable to make sense of the syntax.</p>
<p>If the application of this heuristic fails to properly parse a file, generally due to complicated and inconsistent pairing within the conditionals, ctags will retry the file using a different heuristic which does not selectively follow conditional preprocessor branches, but instead falls back to relying upon a closing brace ('<b>}</b>') in column 1 as indicating the end of a block once any brace imbalance results from following a <b>#if</b> conditional branch.</p>
<p>ctags will also try to specially handle arguments lists enclosed in double sets of parentheses in order to accept the following conditional construct:</p> 
<pre>extern void foo __ARGS((int one, char two));
</pre>
<p>Any name immediately preceding the '<b>((</b>' will be automatically ignored and the previous name will be used.</p>
<p>C++ operator definitions are specially handled. In order for consistency with all types of operators (overloaded and conversion), the operator name in the tag file will always be preceded by the string &quot;operator &quot; (i.e. even if the actual operator definition was written as &quot;operator&lt;&lt;&quot;).</p>
<p>After creating or appending to the tag file, it is sorted by the tag name, removing identical tag lines.</p> <h3>Determining file language</h3> <h3>File name mapping</h3>
<p>Unless the <b>--language-force</b> option is specified, the language of each source file is automatically selected based upon a <i>mapping</i> of file names to languages. The mappings in effect for each language may be displayed using the <b>--list-maps</b> option and may be changed using the <b>--langmap</b> or <b>--map-&lt;LANG&gt;</b> options.</p>
<p>If the name of a file is not mapped to a language, ctags tries to heuristically guess the language for the file by inspecting its content.</p>
<p>All files that have no file name mapping and no guessed parser are ignored. This permits running ctags on all files in either a single directory (e.g. &quot;<b>ctags *</b>&quot;), or on all files in an entire source directory tree (e.g. &quot;<b>ctags -R</b>&quot;), since only those files whose names are mapped to languages will be scanned.</p>
<p>An extension may be mapped to multiple parsers. For example, <b>.h</b> are mapped to C++, C and ObjectiveC. These mappings can cause issues. ctags tries to select the proper parser for the source file by applying heuristics to its content, however it is not perfect. In case of issues one can use <b>--language-force=&lt;language&gt;</b>, <b>--langmap=&lt;map&gt;[,&lt;map&gt;[...]]</b>, or the <b>--map-&lt;LANG&gt;=[+|-]&lt;extension&gt;|&lt;pattern&gt;</b> options. (Some of the heuristics are applied whether <b>--guess-language-eagerly</b> is given or not.)</p> <h3>Heuristically guessing</h3>
<p>If ctags cannot select a parser from the mapping of file names, various heuristic tests are conducted to determine the language:</p> <dl> 
<dt><b>template file name testing</b></dt> 
<dd>If the file name has an <b>.in</b> extension, ctags applies the mapping to the file name without the extension. For example, <b>config.h</b> is tested for a file named <b>config.h.in</b>.</dd> 
<dt><b>&quot;interpreter&quot; testing</b></dt> 
<dd>The first line of the file is checked to see if the file is a <b>#!</b> script for a recognized language. ctags looks for a parser having the same name. <p>If ctags finds no such parser, ctags looks for the name in alias lists. For example, consider if the first line is <b>#!/bin/sh</b>. Though ctags has a &quot;shell&quot; parser, it doesn't have a &quot;sh&quot; parser. However, <b>sh</b> is listed as an alias for <b>shell</b>, therefore ctags selects the &quot;shell&quot; parser for the file.</p> <p>An exception is <b>env</b>. If <b>env</b> is specified (for example &quot;<b>#!/usr/bin/env python</b>&quot;), ctags reads more lines to find real interpreter specification.</p> <p>To display the list of aliases, use <b>--list-aliases</b> option. To add an item to the list or to remove an item from the list, use the <b>--alias-&lt;LANG&gt;=+&lt;pattern&gt;</b> or <b>--alias-&lt;LANG&gt;=-&lt;pattern&gt;</b> option respectively.</p> </dd> 
<dt><b>&quot;zsh autoload tag&quot; testing</b></dt> 
<dd>If the first line starts with <b>#compdef</b> or <b>#autoload</b>, ctags regards the line as &quot;zsh&quot;.</dd> 
<dt><b>&quot;emacs mode at the first line&quot; testing</b></dt> 
<dd>The Emacs editor has multiple editing modes specialized for programming languages. Emacs can recognize a marker called modeline in a file and utilize the marker for the mode selection. This heuristic test does the same as what Emacs does. <p>ctags treats <b>MODE</b> as a name of interpreter and applies the same rule of &quot;interpreter&quot; testing if the first line has one of the following patterns:</p> </dd>
</dl> 
<pre>-*- mode: MODE -*-
</pre>
<p>or</p> 
<pre>-*- MODE -*-
</pre>
<dl> 
<dt><b>&quot;emacs mode at the EOF&quot; testing</b></dt> 
<dd>Emacs editor recognizes another marker at the end of file as a mode specifier. This heuristic test does the same as what Emacs does. <p>ctags treats <b>MODE</b> as a name of an interpreter and applies the same rule of &quot;interpreter&quot; heuristic testing, if the lines at the tail of the file have the following pattern:</p> </dd>
</dl> 
<pre>Local Variables:
...
mode: MODE
...
End:
</pre>
<p>3000 characters are sought from the end of file to find the pattern.</p>
<dl> 
<dt><b>&quot;vim modeline&quot; testing</b></dt> 
<dd>Like the modeline of the Emacs editor, Vim editor has the same concept. ctags treats <b>TYPE</b> as a name of interpreter and applies the same rule of &quot;interpreter&quot; heuristic testing if the first or last 5 lines of the file have one of the following patterns:</dd>
</dl> 
<pre>filetype=TYPE
</pre>
<p>or</p> 
<pre>ft=TYPE
</pre>
<dl> 
<dt><b>&quot;PHP marker&quot; testing</b></dt> 
<dd>If the first line is started with <b>&lt;?php</b>, ctags regards the line as &quot;php&quot;.</dd>
</dl><p>Looking into the file contents is a more expensive operation than file name matching. So ctags runs the testings in limited conditions. &quot;interpreter&quot; testing is enabled only when a file is an executable or the <b>--guess-language-eagerly</b> (<b>-G</b> in short) option is given. The other heuristic tests are enabled only when <b>-G</b> option is given.</p>
<p>The <b>--print-language</b> option can be used just to print the results of parser selections for given files instead of generating a tags file.</p>
<p>Examples:</p> 
<pre>$ ctags --print-language config.h.in input.m input.unknown
config.h.in: C++
input.m: MatLab
input.unknown: NONE
</pre>
<p><b>NONE</b> means that ctags does not select any parser for the file.</p> <h2>TAG FILE FORMAT</h2>
<p>This section describes the tag file format briefly. See tags(5) and ctags-client-tools(7) for more details.</p>
<p>When not running in etags mode, each entry in the tag file consists of a separate line, each looking like this, called <i>regular tags</i>, in the most general case:</p> 
<pre>&lt;tag_name&gt;&lt;TAB&gt;&lt;file_name&gt;&lt;TAB&gt;&lt;ex_cmd&gt;;&quot;&lt;TAB&gt;&lt;extension_fields&gt;
</pre>
<p>The fields and separators of these lines are specified as follows:</p> <dl> 
<dt>1.</dt> 
<dd><b>&lt;tag_name&gt;</b>: tag name</dd> 
<dt>2.</dt> 
<dd><b>&lt;TAB&gt;</b>: single tab character</dd> 
<dt>3.</dt> 
<dd><b>&lt;file_name&gt;</b>: name of the file in which the object associated with the tag is located</dd> 
<dt>4.</dt> 
<dd><b>&lt;TAB&gt;</b>: single tab character</dd> 
<dt>5.</dt> 
<dd><b>&lt;ex_cmd&gt;</b>: EX command used to locate the tag within the file; generally a search pattern (either <b>/pattern/</b> or <b>?pattern?</b>) or line number (see <b>--excmd=&lt;type&gt;</b> option).</dd> 
<dt>6.</dt> 
<dd><b>;&quot;&lt;TAB&gt;&lt;extension_fields&gt;</b>: a set of extension fields. See &quot;Extension fields&quot; for more details. <p>Tag file format 2 (see <b>--format</b>) extends the EX command to include the extension fields embedded in an EX comment immediately appended to the EX command, which leaves it backward-compatible with original <b><a href="/docs/linux/man/1-vi/">vi</a>(1)</b> implementations.</p> </dd>
</dl>
<p>A few special tags, called <i>pseudo tags</i>, are written into the tag file for internal purposes.</p> 
<pre>!_TAG_FILE_FORMAT       2       /extended format; --format=1 will not append ;&quot; to lines/
!_TAG_FILE_SORTED       1       /0=unsorted, 1=sorted, 2=foldcase/
...
</pre>
<p><b>--pseudo-tags=[+|-](&lt;pseudo-tag&gt;|*)</b> option enables or disables emitting pseudo-tags.</p>
<p>See the output of &quot;<b>ctags --list-pseudo-tags</b>&quot; for the list of the kinds. See also tags(5) and ctags-client-tools(7) for more details of the pseudo tags.</p>
<p>These tags are composed in such a way that they always sort to the top of the file. Therefore, the first two characters of these tags are used a magic number to detect a tag file for purposes of determining whether a valid tag file is being overwritten rather than a source file.</p>
<p>Note that the name of each source file will be recorded in the tag file exactly as it appears on the command line. Therefore, if the path you specified on the command line was relative to the current directory, then it will be recorded in that same manner in the tag file. See, however, the <b>--tag-relative=(yes|no|always|never)</b> option for how this behavior can be modified.</p> <h2>TAG ENTRIES</h2>
<p>A tag is an index for a language object. The concept of a tag and related items in Exuberant Ctags are refined and extended in Universal Ctags.</p>
<p>A tag is categorized into <i>definition tags</i> or <i>reference tags</i>. In general, Exuberant Ctags only tags <i>definitions</i> of language objects: places where newly named language objects <i>are introduced</i>. Universal Ctags, on the other hand, can also tag <i>references</i> of language objects: places where named language objects <i>are used</i>. However, support for generating reference tags is new and limited to specific areas of specific languages in the current version.</p> <h3>Extension fields</h3>
<p>A tag can record various information, called <i>extension fields</i>.</p>
<p>Extension fields are tab-separated key-value pairs appended to the end of the EX command as a comment, as described above. These key value pairs appear in the general form <b>key:value</b>.</p>
<p>In addition, information on the scope of the tag definition may be available, with the key portion equal to some language-dependent construct name and its value the name declared for that construct in the program. This scope entry indicates the scope in which the tag was found. For example, a tag generated for a C structure member would have a scope looking like <b>struct:myStruct</b>.</p>
<p><b>--fields=[+|-][&lt;flags&gt;|*]</b> and <b>--fields-(&lt;LANG&gt;|all)=[+|-][&lt;flags&gt;|*]</b> options specifies which available extension fields are to be included in the tag entries.</p>
<p>See the output of &quot;<b>ctags --list-fields</b>&quot; for the list of extension fields. The essential fields are <b>name</b>, <b>input</b>, <b>pattern</b>, and <b>line</b>. The meaning of major fields is as follows (long-name flag/one-letter flag):</p> <dl> 
<dt><b><b>access</b>/<b>a</b></b></dt> 
<dd>Indicates the visibility of this class member, where value is specific to the language.</dd> 
<dt><b><b>end</b>/<b>e</b></b></dt> 
<dd>Indicates the line number of the end lines of the language object.</dd> 
<dt><b><b>extras</b>/<b>E</b></b></dt> 
<dd>Extra tag type information. See &quot;Extras&quot; for details.</dd> 
<dt><b><b>file</b>/<b>f</b></b></dt> 
<dd>Indicates that the tag has file-limited visibility. This key has no corresponding value. Enabled by default.</dd> 
<dt><b><b>implementation</b>/<b>m</b></b></dt> 
<dd>When present, this indicates a limited implementation (abstract vs. concrete) of a routine or class, where value is specific to the language (<b>virtual</b> or <b>pure virtual</b> for C++; <b>abstract</b> for Java).</dd> 
<dt><b><b>inherits</b>/<b>i</b></b></dt> 
<dd>When present, value is a comma-separated list of classes from which this class is derived (i.e. inherits from).</dd> 
<dt><b><b>input</b>/<b>F</b></b></dt> 
<dd>The name of source file where <b>name</b> is defined or referenced.</dd> 
<dt><b><b>k</b></b></dt> 
<dd>Kind &lt;Kinds&gt; of tag as one-letter. Enabled by default. This field has no long-name. See also <b>kind</b>/<b>z</b> flag.</dd> 
<dt><b><b>K</b></b></dt> 
<dd>Kind &lt;Kinds&gt; of tag as long-name. This field has no long-name. See also <b>kind</b>/<b>z</b> flag.</dd> 
<dt><b><b>kind</b>/<b>z</b></b></dt> 
<dd>Include the <b>kind:</b> key in kind field &lt;Kinds&gt;. See also <b>k</b> and <b>K</b> flags.</dd> 
<dt><b><b>language</b>/<b>l</b></b></dt> 
<dd>Language of source file containing tag</dd> 
<dt><b><b>line</b>/<b>n</b></b></dt> 
<dd>The line number where <b>name</b> is defined or referenced in <b>input</b>.</dd> 
<dt><b><b>name</b>/<b>N</b></b></dt> 
<dd>The name of language objects.</dd> 
<dt><b><b>nth</b>/<b>o</b></b></dt> 
<dd>The order in the parent scope. (i.e. 4th parameter in the function).</dd> 
<dt><b><b>pattern</b>/<b>P</b></b></dt> 
<dd>Can be used to search the <b>name</b> in <b>input</b></dd> 
<dt><b><b>roles</b>/<b>r</b></b></dt> 
<dd>Roles assigned to the tag. See &quot;Roles&quot; for more details.</dd> 
<dt><b><b>s</b></b></dt> 
<dd>Scope of tag definition. Enabled by default. This field has no long-name. See also <b>scope</b>/<b>Z</b> flag.</dd> 
<dt><b><b>scope</b>/<b>Z</b></b></dt> 
<dd>Prepend the <b>scope:</b> key to scope (<b>s</b>) field. See also <b>s</b> flag.</dd> 
<dt><b><b>scopeKind</b>/<b>p</b></b></dt> 
<dd>Kind of scope as long-name</dd> 
<dt><b><b>signature</b>/<b>S</b></b></dt> 
<dd>When present, value is a language-dependent representation of the signature of a routine (e.g. prototype or parameter list). A routine signature in its complete form specifies the return type of a routine and its formal argument list. This extension field is presently supported only for C-based languages and does not include the return type.</dd> 
<dt><b><b>typeref</b>/<b>t</b></b></dt> 
<dd>Type and name of a variable, typedef, or return type of callable like function as <b>typeref:</b> field. Enabled by default.</dd>
</dl><h3>Kinds</h3>
<p><b>kind</b> is a field which represents the <i>kind</i> of language object specified by a tag. Kinds used and defined are very different between parsers. For example, C language defines <b>macro</b>, <b>function</b>, <b>variable</b>, <b>typedef</b>, etc.</p>
<p><b>--kinds-(&lt;LANG&gt;|all)=[+|-](&lt;kinds&gt;|*)</b> option specifies a list of language-specific kinds of tags (or kinds) to include in the output file for a particular language.</p>
<p>See the output of &quot;<b>ctags --list-kinds-full</b>&quot; for the complete list of the kinds.</p>
<p>Its value is either one of the corresponding one-letter flags or a long-name flag. It is permitted (and is, in fact, the default) for the key portion of this field to be omitted. The optional behaviors are controlled with the <b>--fields</b> option as follows.</p> 
<pre>$ ctags -o - kinds.c
foo     kinds.c /^int foo() {$/;&quot;       f       typeref:typename:int
$ ctags --fields=+k -o - kinds.c
foo     kinds.c /^int foo() {$/;&quot;       f       typeref:typename:int
$ ctags --fields=+K -o - kinds.c
foo     kinds.c /^int foo() {$/;&quot;       function        typeref:typename:int
$ ctags --fields=+z -o - kinds.c
foo     kinds.c /^int foo() {$/;&quot;       kind:f  typeref:typename:int
$ ctags --fields=+zK -o - kinds.c
foo     kinds.c /^int foo() {$/;&quot;       kind:function   typeref:typename:int
</pre>
<h3>Roles</h3>
<p><i>Role</i> is a newly introduced concept in Universal Ctags. Role is a concept associated with reference tags, and is not implemented widely yet.</p>
<p>As described previously in &quot;Kinds&quot;, the <b>kind</b> field represents the type of language object specified with a tag, such as a function vs. a variable. Specific kinds are defined for reference tags, such as the C++ kind <b>header</b> for header file, or Java kind <b>package</b> for package statements. For such reference kinds, a <b>roles</b> field can be added to distinguish the role of the reference kind. In other words, the <b>kind</b> field identifies the <i>what</i> of the language object, whereas the <b>roles</b> field identifies the <i>how</i> of a referenced language object. Roles are only used with specific kinds.</p>
<p>For a definition tag, this field takes <b>def</b> as a value.</p>
<p>For example, <b>Baz</b> is tagged as a reference tag with kind <b>package</b> and with role <b>imported</b> with the following code.</p> 
<pre>package Bar;
import Baz;
class Foo {
                // ...
}
</pre>

<pre>$ ctags --fields=+KEr -uo - roles.java
Bar     roles.java     /^package Bar;$/;&quot;      package roles:def
Foo     roles.java     /^class Foo {$/;&quot;       class   roles:def
$ ctags --fields=+EKr --extras=+r -uo - roles.java
Bar     roles.java     /^package Bar;$/;&quot;      package roles:def
Baz     roles.java     /^import Baz;$/;&quot;       package roles:imported  extras:reference
Foo     roles.java     /^class Foo {$/;&quot;       class   roles:def
</pre>
<p><b>--roles-(&lt;LANG&gt;|all).(&lt;kind&gt;|all)=[+|-][&lt;roles&gt;|*]</b> option specifies a list of kind-specific roles of tags to include in the output file for a particular language.</p>
<p>Inquire the output of &quot;<b>ctags --list-roles</b>&quot; for the list of roles.</p> <h3>Extras</h3>
<p>Generally, ctags tags only language objects appearing in source files, as is. In other words, a value for a <b>name:</b> field should be found on the source file associated with the <b>name:</b>. An <b>extra</b> type tag (<i>extra</i>) is for tagging a language object with a processed name, or for tagging something not associated with a language object. A typical extra tag is <b>qualified</b>, which tags a language object with a class-qualified or scope-qualified name.</p>
<p><b>--extras-(&lt;LANG&gt;|all)=[+|-][&lt;flags&gt;|*]</b> option specifies whether to include extra tag entries for certain kinds of information.</p>
<p>Inquire the output of <b>ctags --list-extras</b> for the list of extras. The meaning of major extras is as follows (long-name flag/one-letter flag):</p> <dl> 
<dt><b><b>anonymous</b>/none</b></dt> 
<dd>Include an entry for the language object that has no name like lambda function. This extra has no one-letter flag and is enabled by default. <p>The extra tag is useful as a placeholder to fill scope fields for language objects defined in a language object with no name.</p> </dd>
</dl> 
<pre>struct {
        double x, y;
} p = { .x = 0.0, .y = 0.0 };
</pre>
<p>'<b>x</b>' and '<b>y</b>' are the members of a structure. When filling the scope fields for them, ctags has trouble because the struct where '<b>x</b>' and '<b>y</b>' belong to has no name. For overcoming the trouble, ctags generates an anonymous extra tag for the struct and fills the scope fields with the name of the extra tag.</p> 
<pre>$ ctags --fields=-f -uo - input.c
__anon9f26d2460108      input.c /^struct {$/;&quot;  s
x       input.c /^      double x, y;$/;&quot;        m       struct:__anon9f26d2460108
y       input.c /^      double x, y;$/;&quot;        m       struct:__anon9f26d2460108
p       input.c /^} p = { .x = 0.0, .y = 0.0 };$/;&quot;     v       typeref:struct:__anon9f26d2460108
</pre>
<p>The above tag output has <b>__anon9f26d2460108</b> as an anonymous extra tag. The typeref field of '<b>p</b>' also receives the benefit of it.</p>
<dl> 
<dt><b><b>fileScope</b>/<b>F</b></b></dt> 
<dd>Indicates whether tags scoped only for a single file (i.e. tags which cannot be seen outside of the file in which they are defined, such as language objects with <b>static</b> modifier of C language) should be included in the output. See also the <b>-h</b> option. <p>This extra tag is enabled by default. Add <b>--extras=-F</b> option not to output tags scoped only for a single-file. This is the replacement for <b>--file-scope</b> option of Exuberant Ctags.</p> </dd>
</dl> 
<pre>static int f() {
        return 0;
}
int g() {
        return 0;
}
</pre>
 
<pre>$ ctags -uo - filescope.c
f       filescope.c     /^static int f() {$/;&quot;  f       typeref:typename:int    file:
g       filescope.c     /^int g() {$/;&quot; f       typeref:typename:int
$ ctags --extras=-F -uo - filescope.c
g       filescope.c     /^int g() {$/;&quot; f       typeref:typename:int
</pre>
<dl> 
<dt><b><b>inputFile</b>/<b>f</b></b></dt> 
<dd>Include an entry for the base file name of every source file (e.g. <b>example.c</b>), which addresses the first line of the file. This flag is the replacement for <b>--file-tags</b> hidden option of Exuberant Ctags. <p>If the <b>end:</b> field is enabled, the end line number of the file can be attached to the tag. (However, ctags omits the <b>end:</b> field if no newline is in the file like an empty file.)</p> <p>By default, ctags doesn't create the <b>inputFile</b>/<b>f</b> extra tag for the source file when ctags doesn't find a parser for it. Enabling <b>Unknown</b> parser with <b>--languages=+Unknown</b> forces ctags to create the extra tags for any source files.</p> <p>The etags mode enables the <b>Unknown</b> parser implicitly.</p> </dd> 
<dt><b><b>nulltag</b>/<b>z</b></b></dt> 
<dd>Include tags (<i>null tags</i>) having empty strings as their names. Generally speaking, trying to make a null tag is a sign of a parser bug or broken input. ctags warns such trying or throws the null tag away. To suppress the warnings, use <b>--quiet</b> option. <p>On the other hand, null tags are valid in some languages. Consider <b>{&quot;&quot;: val}</b> in a JavaScript sourece code. The empty string is valid as a key. If a parser intentionally makes a null tag (a valid null tag), ctags doesn't warn but discard it by default.</p> <p>The discards are due because some output formats may not consider null tags.</p> <p>With <b>nulltag</b>/<b>z</b> extra, you can force ctags to emit the nulltags. This extra is effective only if the output format supports null tags. <b>--list-output-formats</b> option tells you which output formats support null tags.</p> <p>(since version 6.2.0)</p> </dd> 
<dt><b><b>pseudo</b>/<b>p</b></b></dt> 
<dd>Include pseudo-tags. Enabled by default unless the tag file is written to standard output. See ctags-client-tools(7) about the detail of pseudo-tags.</dd> 
<dt><b><b>qualified</b>/<b>q</b></b></dt> 
<dd>Include an extra class-qualified or namespace-qualified tag entry for each tag which is a member of a class or a namespace. <p>This may allow easier location of a specific tags when multiple occurrences of a tag name occur in the tag file. Note, however, that this could potentially more than double the size of the tag file.</p> <p>The actual form of the qualified tag depends upon the language from which the tag was derived (using a form that is most natural for how qualified calls are specified in the language). For C++ and Perl, it is in the form <b>class::member</b>; for Eiffel and Java, it is in the form <b>class.member</b>.</p> <p>Note: Using backslash characters as separators forming qualified name in PHP. However, in tags output of Universal Ctags, a backslash character in a name is escaped with a backslash character. See tags(5) about the escaping.</p> <p>The following example demonstrates the <b>qualified</b> extra tag.</p> </dd>
</dl> 
<pre>class point {
        double x;
};
</pre>
<p>For the above source file, ctags tags <b>point</b> and <b>x</b> by default. If the <b>qualified</b> extra is enabled from the command line (<b>--extras=+q</b>), then <b>point.x</b> is also tagged even though the string &quot;<b>point.x</b>&quot; is not in the source code.</p> 
<pre>$ ctags --fields=+K -uo - qualified.java
point   qualified.java  /^class point {$/;&quot;     class
x       qualified.java  /^      double x;$/;&quot;   field   class:point
$ ctags --fields=+K --extras=+q -uo - qualified.java
point   qualified.java  /^class point {$/;&quot;     class
x       qualified.java  /^      double x;$/;&quot;   field   class:point
point.x qualified.java  /^      double x;$/;&quot;   field   class:point
</pre>
<dl> 
<dt><b><b>reference</b>/<b>r</b></b></dt> 
<dd>Include reference tags. See &quot;TAG ENTRIES&quot; about reference tags. <p>The following example demonstrates the <b>reference</b> extra tag.</p> </dd>
</dl> 
<pre>#include &lt;stdio.h&gt;
#include &quot;utils.h&quot;
#define X
#undef X
</pre>
<p>The <b>roles:system</b> or <b>roles:local</b> fields will be added depending on whether the include file name begins with '<b>&lt;</b>' or not.</p>
<p>&quot;<b>#define X</b>&quot; emits a definition tag. On the other hand &quot;<b>#undef X</b>&quot; emits a reference tag.</p> 
<pre>$ ctags --fields=+EKr -uo - inc.c
X       inc.c   /^#define X$/;&quot; macro   file:   roles:def       extras:fileScope
$ ctags --fields=+EKr --extras=+r -uo - inc.c
stdio.h inc.c   /^#include &lt;stdio.h&gt;/;&quot; header  roles:system    extras:reference
utils.h inc.c   /^#include &quot;utils.h&quot;/;&quot; header  roles:local     extras:reference
X       inc.c   /^#define X$/;&quot; macro   file:   roles:def       extras:fileScope
X       inc.c   /^#undef X$/;&quot;  macro   file:   roles:undef     extras:fileScope,reference
</pre>
<h3>Language-specific fields and extras</h3>
<p>Exuberant Ctags has the concept of <i>fields</i> and <i>extras</i>. They are common between parsers of different languages. Universal Ctags extends this concept by providing language-specific fields and extras.</p> <h2>HOW TO USE WITH VI</h2>
<p><b><a href="/docs/linux/man/1-vi/">vi</a>(1)</b> will, by default, expect a tag file by the name <b>tags</b> in the current directory. Once the tag file is built, the following commands exercise the tag indexing feature:</p> <dl> 
<dt><b><b>vi -t tag</b></b></dt> 
<dd>Start vi and position the cursor at the file and line where <b>tag</b> is defined.</dd> 
<dt><b><b>:ta tag</b></b></dt> 
<dd>Find a tag.</dd> 
<dt><b><b>Ctrl-]</b></b></dt> 
<dd>Find the tag under the cursor.</dd> 
<dt><b><b>Ctrl-T</b></b></dt> 
<dd>Return to previous location before jump to tag (not widely implemented).</dd>
</dl><h2>HOW TO USE WITH GNU EMACS</h2>
<p><b><a href="/docs/linux/man/1-emacs/">emacs</a>(1)</b> will, by default, expect a tag file by the name <b>TAGS</b> in the current directory. Once the tag file is built, the following commands exercise the tag indexing feature:</p> <dl> 
<dt><b><b>M-x visit-tags-table &lt;RET&gt; FILE &lt;RET&gt;</b></b></dt> 
<dd>Select the tag file, <b>FILE</b>, to use.</dd> 
<dt><b><b>M-. [TAG] &lt;RET&gt;</b></b></dt> 
<dd>Find the first definition of TAG. The default tag is the identifier under the cursor.</dd> 
<dt><b><b>M-*</b></b></dt> 
<dd>Pop back to where you previously invoked <b>M-.</b>.</dd> 
<dt><b><b>C-u M-.</b></b></dt> 
<dd>Find the next definition for the last tag.</dd>
</dl><p>For more commands, see the Tags topic in the Emacs info document.</p> <h2>HOW TO USE WITH NEDIT</h2>
<p>NEdit version 5.1 and later can handle the new extended tag file format (see <b>--format</b>).</p> <ul> <li>To make NEdit use the tag file, select &quot;File-&gt;Load Tags File&quot;.</li> <li>To jump to the definition for a tag, highlight the word, then press <b>Ctrl-D</b>.</li>
</ul><p>NEdit 5.1 can read multiple tag files from different directories. Setting the X resource <b>nedit.tagFile</b> to the name of a tag file instructs NEdit to automatically load that tag file at startup time.</p> <h2>CAVEATS</h2>
<p>Because ctags is neither a preprocessor nor a compiler, use of preprocessor macros can fool ctags into either missing tags or improperly generating inappropriate tags. Although ctags has been designed to handle certain common cases, this is the single biggest cause of reported problems. In particular, the use of preprocessor constructs which alter the textual syntax of C can fool ctags. You can work around many such problems by using the <b>-I</b> option.</p>
<p>Note that since ctags generates patterns for locating tags (see the <b>--excmd</b> option), it is entirely possible that the wrong line may be found by your editor if there exists another source line which is identical to the line containing the tag. The following example demonstrates this condition:</p> 
<pre>int variable;
/* ... */
void foo(variable)
int variable;
{
        /* ... */
}
</pre>
<p>Depending upon which editor you use and where in the code you happen to be, it is possible that the search pattern may locate the local parameter declaration before it finds the actual global variable definition, since the lines (and therefore their search patterns) are identical.</p>
<p>This can be avoided by use of the <b>--excmd=n</b> option.</p> <h2>INCOMPATIBLE CHANGES</h2>
<p>See ctags-incompatibilities(7) about incompatibilities between Universal Ctags and Exuberant Ctags.</p>
<p>This section describes major incompatibilities within versions of Universal Ctags.</p> <dl> 
<dt><b>Unifying the kind Letter for <b>unknown</b> kinds</b></dt> 
<dd>Some parsers used different kind letters for <b>unknown</b> kinds. EmacsLisp used <b>u</b>. Go used <b>u</b>. Julian used <b>x</b>. Lisp used <b>u</b>. Lua used <b>X</b>. and Python used <b>x</b>. They were unified to <b>Y</b> in the during development of version 5.9.x.</dd>
</dl><h2>BUGS</h2>
<p>ctags has more options than <b><a href="/docs/linux/man/1-ls/">ls</a>(1)</b>.</p>
<p>ctags assumes the input file is written in the correct grammar. Otherwise output of ctags is undefined. In other words it has garbage in, garbage out (GIGO) feature.</p>
<p>When parsing a C++ member function definition (e.g. <b>className::function</b>), ctags cannot determine whether the scope specifier is a class name or a namespace specifier and always lists it as a class name in the scope portion of the extension fields. Also, if a C++ function is defined outside of the class declaration (the usual case), the access specification (i.e. public, protected, or private) and implementation information (e.g. virtual, pure virtual) contained in the function declaration are not known when the tag is generated for the function definition. It will, however be available for prototypes (e.g. <b>--kinds-c++=+p</b>).</p>
<p>No qualified tags are generated for language objects inherited into a class.</p> <h2>ENVIRONMENT VARIABLES</h2> <dl> 
<dt><b><b>TMPDIR</b></b></dt> 
<dd>On Unix-like hosts where <b><a href="/docs/linux/man/3-mkstemp/">mkstemp</a>(3)</b> is available, the value of this variable specifies the directory in which to place temporary files. This can be useful if the size of a temporary file becomes too large to fit on the partition holding the default temporary directory defined at compilation time. <p>ctags creates temporary files only if either (1) an emacs-style tag file is being generated, (2) the tag file is being sent to standard output, or (3) the program was compiled to use an internal sort algorithm to sort the tag files instead of the <b><a href="/docs/linux/man/1-sort/">sort</a>(1)</b> utility of the operating system. If the <b><a href="/docs/linux/man/1-sort/">sort</a>(1)</b> utility of the operating system is being used, it will generally observe this variable also.</p> <p>Note that if ctags is setuid, the value of <b>TMPDIR</b> will be ignored.</p> </dd>
</dl><h2>FILES</h2> <h3>Output files</h3> <dl> 
<dt><b><b>tags</b></b></dt> 
<dd>The default tag file created by ctags.</dd> 
<dt><b><b>TAGS</b></b></dt> 
<dd>The default tag file created by etags.</dd>
</dl><h3>Preloading option files</h3>
<p><b>$XDG_CONFIG_HOME/ctags/*.ctags</b>, or <b>$HOME/.config/ctags/*.ctags</b> if <b>$XDG_CONFIG_HOME</b> is not defined</p>
<p><b>$HOME/.ctags.d/*.ctags</b></p>
<p><b>$HOMEDRIVE$HOMEPATH/ctags.d/*.ctags</b> (on MS Windows only)</p>
<p><b>.ctags.d/*.ctags</b></p>
<p><b>ctags.d/*.ctags</b></p> <p>If any of these configuration files exist, each will be expected to contain a set of default options which are read in the order listed when ctags starts, but before any command line options are read. This makes it possible to set up personal or project-level defaults.</p><p>It is possible to compile ctags to read an additional configuration file before any of those shown above, which will be indicated if the output produced by the <b>--version</b> option lists the <b>custom-conf</b> feature.</p>
<p>Options appearing on the command line will override options specified in these files. Only options will be read from these files.</p>
<p>Note that the option files are read in line-oriented mode in which spaces are significant (since shell quoting is not possible) but spaces at the beginning of a line are ignored. Each line of the file is read as one command line parameter (as if it were quoted with single quotes). Therefore, use new lines to indicate separate command-line arguments.</p>
<p>A line starting with '<b>#</b>' is treated as a comment.</p>
<p><b>*.ctags</b> files in a directory are loaded in alphabetical order.</p>
<h3>Default optlib path list</h3>
<p><b>$XDG_CONFIG_HOME/ctags</b>, or <b>$HOME/.config/ctags</b> if <b>$XDG_CONFIG_HOME</b> is not defined</p>
<p><b>$HOME/.ctags.d</b></p>
<p><b>$HOMEDRIVE$HOMEPATH/ctags.d</b> (on MS Windows only)</p> <p>These directories are parts of the optlib path list by default. See &quot;Option File Options&quot; about the optlib path list.</p><p>If you have a set of options that you want to enable conditionally, make a directory in the path in the optlib path list, and put the options to the files having .ctags as extensions under the directory. <b>--options=&lt;the-directory-name&gt;</b> is for enabling the options.</p>
<p>For example, consider you have some options you want to enable only when tagging the Linux kernel source tree. In that case, make <b>$HOME/.ctags.d/linux</b> directory, put the options to <b>$HOME/.ctags.d/linux/my.ctags</b>. If you have many options, you can split them into multiple files like <b>$HOME/.ctags.d/linux/device-driver.ctags</b> and <b>$HOME/.ctags.d/linux/network-stack.ctags</b>. Either way, you can enable the options in the .ctags file(s) under the directory by adding <b>--options=linux</b> to your ctags command line.</p>
<h2>SEE ALSO</h2>
<p>See ctags-optlib(7) for defining (or extending) a parser in a configuration file.</p>
<p>See tags(5) for the format of tag files.</p>
<p>See ctags-incompatibilities(7) about known incompatible changes with Exuberant Ctags.</p>
<p>See ctags-client-tools(7) if you are interested in writing a tool for processing tags files.</p>
<p>See ctags-lang-python(7) about python input specific notes.</p>
<p>See <a href="/docs/linux/man/1-readtags/">readtags</a>(1) about a client tool for binary searching a name in a sorted tags file.</p>
<p>The official Universal Ctags web site at: &lt;https://ctags.io/&gt;</p>
<p>Also <b><a href="/docs/linux/man/1-ex/">ex</a>(1)</b>, <b><a href="/docs/linux/man/1-vi/">vi</a>(1)</b>, <b>elvis(1)</b>, or, better yet, <b><a href="/docs/linux/man/1-vim/">vim</a>(1)</b>, the official editor of ctags. For more information on <b><a href="/docs/linux/man/1-vim/">vim</a>(1)</b>, see the Vim web site at: &lt;https://www.vim.org/&gt;</p>
<p>About the file format for <b>TAGS</b>, see emacs git &lt;https://git.savannah.gnu.org/cgit/emacs.git/tree/etc/ETAGS.EBNF&gt;.</p> <h2>AUTHOR</h2>
<p>Universal Ctags project &lt;https://ctags.io/&gt;</p>
<p>Darren Hiebert &lt;&lt;dhiebert@users.sourceforge.net&gt;&gt; &lt;http://DarrenHiebert.com/&gt;</p> <h2>MOTIVATION</h2>
<p>&quot;Think ye at all times of rendering some service to every member of the human race.&quot;</p>
<p>&quot;All effort and exertion put forth by man from the fullness of his heart is worship, if it is prompted by the highest motives and the will to do service to humanity.&quot;</p>
<p>-- From the Baha'i Writings</p> <h2>CREDITS</h2>
<p>This version of ctags (Universal Ctags) derived from the repository, known as fishman-ctags, started by Reza Jelveh.</p>
<p>The fishman-ctags was derived from Exuberant Ctags.</p>
<p>Some parsers are taken from <b>tagmanager</b> of the Geany (&lt;https://www.geany.org/&gt;) project.</p>
<p>Exuberant Ctags was originally derived from and inspired by the ctags program by Steve Kirkendall &lt;&lt;kirkenda@cs.pdx.edu&gt;&gt; that comes with the Elvis vi clone (though virtually none of the original code remains).</p>
<p>Credit is also due Bram Moolenaar &lt;&lt;Bram@vim.org&gt;&gt;, the author of vim, who has devoted so much of his time and energy both to developing the editor as a service to others, and to helping the orphans of Uganda.</p>
<p>The section entitled &quot;HOW TO USE WITH GNU EMACS&quot; was shamelessly stolen from the info page for GNU etags.</p>
