---
title: "yodl(1)"
name: "yodl"
section: "1"
letter: "y"
url: "/docs/linux/man/1-yodl/"
description: "yodl – main Yodl converter"
---

<p>yodl – main Yodl converter</p> <h2>SYNOPSIS</h2>
<pre><code>yodl [OPTION]... [FILE]...</code></pre><h2>DESCRIPTION</h2>
<p>Yodl is a package that implements a pre-document language and tools to process it. The idea of Yodl is that you write up a document in a pre-language, then use the tools (e.g. <b>yodl2html</b>(1)) to convert it to some final document language. Current converters are for HTML, man, LaTeX, text and an experimental xml converter. Main document types are &quot;article&quot;, &quot;report&quot;, &quot;book&quot; &quot;manpage&quot; and &quot;letter&quot;. The Yodl document language is designed to be easy to use and extensible.</p> <h2>OPTIONS</h2>
<dl> 
<dt>o</dt> 
<dd>`-D, --define=NAME[=VALUE]’: Defines <i>name</i> as a symbol. This option is acts like `DEFINESYMBOL(NAME)()’. If `=VALUE’ is added, `NAME’ is initialized to `VALUE’ (identically to `DEFINESYMBOL(NAME)(VALUE)’).</dd> 
<dt>o</dt> 
<dd>`-d, --definemacro=NAME=EXPANSION’: Defines `NAME’ as macro expanding to `EXPANSION’</dd> 
<dt>o</dt> 
<dd>`-h, --help’: usage information is written to the standard error stream, describing all of Yodl’s options.</dd> 
<dt>o</dt> 
<dd>`-i, --index[=file]’: `file’ is the name of the index file. By default `&lt;outputbase&gt;.idx’ is used. No default when output is written to stdout. The index file is processed by Yodl’s post-processor, `yodlpost’.</dd> 
<dt>o</dt> 
<dd>`-I, --include=DIR’: This defines the system-wide include directory where YODL searches for its input files. E.g. a statement to include a given file, like: <pre>INCLUDEFILE(latex)</pre> Yodl now searches for the file `latex’ in the current directory, and when that fails, in the system-wide include directory. The system-wide include directory is typically the place where the maintainer of a system stores macro-files for Yodl. This searching process applies to files that are included inside a document but also applies to filenames on the command line when invoking the YODL program.</dd> 
 
<dd>The name of the included file (`latex’ in the above example) is the bare name, YODL supplies a default extension (`.yo’), if necessary.</dd> 
 
<dd>The `-I’ option overrules Yodl’s built-in name for the system-wide include directory. The built-in name is defined when compiling Yodl, and is, e.g., `/usr/share/yodl’. Furthermore, the definition may contain $HOME, which is replaced by the user’s home directory if the `home’ or `HOME’ environment variable is defined. It may also contain $STD_INCLUDE, which is replaced by the compilation defined standard include path. The standard includepath may be overruled by either (in that order) the command line switch `-I’ or the `YODL_INCLUDE_PATH’ environment variable. By default, the current directory is added to the standard include path. Hewver, when `-I’ or `YODL_INCLUDE_PATH’ is used, the current directory must be mentioned explicitly. The individual directories need not be terminated by a /-character. In distributed `.deb’ archives, the standard directory is defined as `/usr/share/yodl’ (prefixed by the current working directory).</dd> 
<dt>o</dt> 
<dd>`-k, --keep-ws’: Since YODL version 2.00 blanks at the begin and end of lines are ignored, even without a trailing \, when the `white space level’ is non-zero. Earlier versions kept these blanks. The legacy handling of white space at end of lines can by obtained using the `-k’ flag. Note that white space are always kept when using verbatim copying, and when the white-space level is zero.</dd> 
<dt>o</dt> 
<dd>`-m, --messages=SET’: Set the so-called `message level’ to a combination of the SET `acdeinw’. The letters of this set have the following meanings:</dd> 
<dt>o</dt> 
<dd>`a’: alert. When an alert-error occurs, Yodl terminates. Here Yodl requests something of the system (like a `get_cwd()’), but the system fails.</dd> 
<dt>o</dt> 
<dd>`c’: critical. When a critical error occurs, Yodl terminates. The message itself can be suppressed, but exiting can’t. A critical condition is, e.g., the omission of an open parenthesis at a location where a parenthesized argument should appear, or a non-existing file in an `INCLUDEFILE’ specification (as this file should be parsed). A non-existing file with a `NOEXPANDINCLUDE’ specification is a plain (non-critical) error.</dd> 
<dt>o</dt> 
<dd>`d’: debug. Probably too much info, like getting information about each character that was read by Yodl.</dd> 
<dt>o</dt> 
<dd>`e’: error. An error (like doubly defined symbols). Once an error has been encountered the remainder of the input is still parsed (up to a maximum number of errors), but no output is generated.</dd> 
<dt>o</dt> 
<dd>`i’: info. Not as detailed as `debug’, but still very much info, like information about media switches.</dd> 
<dt>o</dt> 
<dd>`n’: notice. Information about, e.g., calls to the builtin function calls.</dd> 
<dt>o</dt> 
<dd>`w’: warning. Something you should know about, but probably not affecting Yodl’s proper functioning Non-configurable is the handling of an <i>emergency</i> message. These messages can’t be suppressed, but shouldn’t happen, as they point to some internal error. It would be appreciated to receive information about these messages if they ever occur.</dd> 
<dt>o</dt> 
<dd>`-n, --max-nested-files=NR’: This option causes Yodl to abort when the number of nested input files exceeds `NR’, which is 20 by default. Exceeding this number usually means a circular definition somewhere in the document. This is the case when, a file `a.yo’ includes `b.yo’, while `b.yo’ includes `a.yo’ etc.. It does not prevent recursive macro- or subst-replacements. For that the `-r’ (`--max-replacements’) option is available.</dd> 
<dt>o</dt> 
<dd>`-o, --output=FILE’: This option causes Yodl to write its output to `FILE’. By default, the output goes to the standard output stream. E.g., you can use YODL to read a file `input’ and to write to `output’ with the following two commands: <pre>        yodl input &gt; output
        yodl -ooutput input
    </pre> The difference being that in the latter case an index file is generated, but not in the former case. Notice that writing an index file can be forced when the `--index’ option is specified.</dd> 
<dt>o</dt> 
<dd>`-p, --preload=CMD’: This option `pre-loads’ the string `cmd’. It acts as though `cmd’ was the first command in the first input file that is processed by YODL.</dd> 
 
<dd>More than one `--preload=CMD’ options may be present on the command line. Each of the commands is then processed in turn, before reading any file.</dd> 
<dt>o</dt> 
<dd>`-r, --max-replacements=NR’: This option causes Yodl to abort when the number of macro calls or subst-replacements exceeds `NR * 10,000’. By default, `NR’ equals 1. Setting `--max-replacements=0’ implies that no macro- or subst-replacement checks are performed.</dd> 
<dt>o</dt> 
<dd>`-t, --trace’: This option enables tracing: while parsing, Yodl writes its output to the standard error stream. As is the case with the `-k’ option, this option is defined for debugging purposes only.</dd> 
<dt>o</dt> 
<dd>`-V, --version’. This option shows YODL’s actual version.</dd> 
<dt>o</dt> 
<dd>`-v, --verbose’: This option increases Yodl’s `verbosity level’ and may occur more than once. By default yodl shows alerting, critical, emergency and error messages. Each `--verbose’ option adds a next message level. In order, warning, notice, info and debug messages are added to this set. It is also possible to suppress messages. The `VERBOSITY’ builtin can be used for that.</dd> 
<dt>o</dt> 
<dd>`-W, --warranty’. This option shows a warranty disclaimer and a copyright notice.</dd> 
<dt>o</dt> 
<dd>`-w, --warn’: The presence of this option caused Yodl to warn when, e.g., symbols are redefined.  </dd>
</dl> <h2>FILES</h2>
<p>The <b>yodl</b> program requires no files, but `normal’ usage of the Yodl package requires macro files, by default installed in `tmp/wip/macros’. The files in this directory are included by the converters <b>yodl2txt</b>(1) etc..</p> <h2>SEE ALSO</h2>
<p><b>yodlbuiltins</b>(7), <b>yodlconverters</b>(1), <b>yodlletter</b>(7), <b>yodlmacros</b>(7), <b>yodlmanpage</b>(7), <b>yodlpost</b>(1), <b>yodlstriproff</b>(1), <b>yodltables</b>(7), <b>yodlverbinsert</b>(1).</p> <h2>BUGS</h2>
<p>-</p> <h2>AUTHOR</h2>
<p>Frank B. Brokken (f.b.brokken@rug.nl),</p>
