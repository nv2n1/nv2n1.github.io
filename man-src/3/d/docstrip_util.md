---
title: "docstrip_util(3)"
name: "docstrip_util"
section: "3"
letter: "d"
url: "/docs/linux/man/3-docstrip_util/"
description: "docstrip_util – Docstrip-related utilities"
---

<p>docstrip_util – Docstrip-related utilities</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require docstrip ?1.3?</p><p>package require docstrip::util ?1.3.3?</p><p>pkgProvide name version terminals</p><p>pkgIndex ?terminal ...?</p><p>fileoptions ?option value ...?</p><p>docstrip::util::index_from_catalogue dir pattern ?option value ...?</p><p>docstrip::util::modules_from_catalogue target source ?option value ...?</p><p>docstrip::util::classical_preamble metaprefix message target ?source terminals ...?</p><p>docstrip::util::classical_postamble metaprefix message target ?source terminals ...?</p><p>docstrip::util::packages_provided text ?setup-script?</p><p>docstrip::util::ddt2man text</p><p>docstrip::util::guards subcmd text</p><p>docstrip::util::patch source-var terminals fromtext diff ?option value ...?</p><p>docstrip::util::thefile filename ?option value ...?</p><p>docstrip::util::import_unidiff diff-text ?warning-var?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>docstrip::util</b> package is meant for collecting various utility procedures that are mainly useful at installation or development time. It is separate from the base package to avoid overhead when the latter is used to <b>source</b> code.</p> <h2>PACKAGE INDEXING COMMANDS</h2>
<p>Like raw &quot;<i>.tcl</i>&quot; files, code lines in docstrip source files can be searched for package declarations and corresponding indices constructed. A complication is however that one cannot tell from the code blocks themselves which will fit together to make a working package; normally that information would be found in an accompanying &quot;<i>.ins</i>&quot; file, but parsing one of those is not an easy task. Therefore <b>docstrip::util</b> introduces an alternative encoding of such information, in the form of a declarative Tcl script: the <i>catalogue</i> (of the contents in a source file).</p>
<p>The special commands which are available inside a catalogue are:</p>
<dl> 
<dt><b>pkgProvide</b> <i>name</i> <i>version</i> <i>terminals</i></dt> 
<dd>Declares that the code for a package with name <i>name</i> and version <i>version</i> is made up from those modules in the source file which are selected by the <i>terminals</i> list of guard expression terminals. This code should preferably not contain a <b>package</b> <b>provide</b> command for the package, as one will be provided by the package loading mechanisms.</dd> 
<dt><b>pkgIndex</b> ?<i>terminal</i> ...?</dt> 
<dd>Declares that the code for a package is made up from those modules in the source file which are selected by the listed guard expression <i>terminal</i>s. The name and version of this package is determined from <b>package</b> <b>provide</b> command(s) found in that code (hence there must be such a command in there).</dd> 
<dt><b>fileoptions</b> ?<i>option</i> <i>value</i> ...?</dt> 
<dd>Declares the <b>fconfigure</b> options that should be in force when reading the source; this can usually be ignored for pure ASCII files, but if the file needs to be interpreted according to some other <b>-encoding</b> then this is how to specify it. The command should normally appear first in the catalogue, as it takes effect only for commands following it.</dd>
</dl>
<p>Other Tcl commands are supported too — a catalogue is parsed by being evaluated in a safe interpreter — but they are rarely needed. To allow for future extensions, unknown commands in the catalogue are silently ignored.</p>
<p>To simplify distribution of catalogues together with their source files, the catalogue is stored <i>in the source file itself</i> as a module selected by the terminal '<b>docstrip.tcl::catalogue</b>'. This supports both the style of collecting all catalogue lines in one place and the style of putting each catalogue line in close proximity of the code that it declares.</p>
<p>Putting catalogue entries next to the code they declare may look as follows</p> <pre>%    First there's the catalogue entry
%    \begin{tcl}
%&lt;docstrip.tcl::catalogue&gt;pkgProvide foo::bar 1.0 {foobar load}
%    \end{tcl}
%    second a metacomment used to include a copyright message
%    \begin{macrocode}
%&lt;*foobar&gt;
%% This file is placed in the public domain.
%    \end{macrocode}
%    third the package implementation
%    \begin{tcl}
namespace eval foo::bar {
   # ... some clever piece of Tcl code elided ...
%    \end{tcl}
%    which at some point may have variant code to make use of a
%    |load|able extension
%    \begin{tcl}
%&lt;*load&gt;
   load [file rootname [info script]][info sharedlibextension]
%&lt;/load&gt;
%&lt;*!load&gt;
   # ... even more clever scripted counterpart of the extension
   # also elided ...
%&lt;/!load&gt;
}
%&lt;/foobar&gt;
%    \end{tcl}
%    and that's it!
</pre><p>The corresponding set-up with <b>pkgIndex</b> would be</p><pre>%    First there's the catalogue entry
%    \begin{tcl}
%&lt;docstrip.tcl::catalogue&gt;pkgIndex foobar load
%    \end{tcl}
%    second a metacomment used to include a copyright message
%    \begin{tcl}
%&lt;*foobar&gt;
%% This file is placed in the public domain.
%    \end{tcl}
%    third the package implementation
%    \begin{tcl}
package provide foo::bar 1.0
namespace eval foo::bar {
   # ... some clever piece of Tcl code elided ...
%    \end{tcl}
%    which at some point may have variant code to make use of a
%    |load|able extension
%    \begin{tcl}
%&lt;*load&gt;
   load [file rootname [info script]][info sharedlibextension]
%&lt;/load&gt;
%&lt;*!load&gt;
   # ... even more clever scripted counterpart of the extension
   # also elided ...
%&lt;/!load&gt;
}
%&lt;/foobar&gt;
%    \end{tcl}
%    and that's it!
</pre> <dl> 
<dt><b>docstrip::util::index_from_catalogue</b> <i>dir</i> <i>pattern</i> ?<i>option</i> <i>value</i> ...?</dt> 
<dd>This command is a sibling of the standard <b>pkg_mkIndex</b> command, in that it adds package entries to &quot;<i>pkgIndex.tcl</i>&quot; files. The difference is that it indexes <b>docstrip</b>-style source files rather than raw &quot;<i>.tcl</i>&quot; or loadable library files. Only packages listed in the catalogue of a file are considered. <p>The <i>dir</i> argument is the directory in which to look for files (and whose &quot;<i>pkgIndex.tcl</i>&quot; file should be amended). The <i>pattern</i> argument is a <b>glob</b> pattern of files to look into; a typical value would be <b>*.dtx</b> or <b>*.{dtx,ddt}</b>. Remaining arguments are option-value pairs, where the supported options are:</p> </dd>
</dl> <dl> 
<dt><b>-recursein</b> <i>dirpattern</i></dt> 
<dd>If this option is given, then the <b>index_from_catalogue</b> operation will be repeated in each subdirectory whose name matches the <i>dirpattern</i>. <b>-recursein</b> <b>*</b> will cause the entire subtree rooted at <i>dir</i> to be indexed.</dd> 
<dt><b>-sourceconf</b> <i>dictionary</i></dt> 
<dd>Specify <b>fileoptions</b> to use when reading the catalogues of files (and also for reading the packages if the catalogue does not contain a <b>fileoptions</b> command). Defaults to being empty. Primarily useful if your system encoding is very different from that of the source file (e.g., one is a two-byte encoding and the other is a one-byte encoding). <b>ascii</b> and <b>utf-8</b> are not very different in that sense.</dd> 
<dt><b>-options</b> <i>terminals</i></dt> 
<dd>The <i>terminals</i> is a list of terminals in addition to <b>docstrip.tcl::catalogue</b> that should be held as true when extracting the catalogue. Defaults to being empty. This makes it possible to make use of &quot;variant sections&quot; in the catalogue itself, e.g. gaurd some entries with an extra &quot;experimental&quot; and thus prevent them from appearing in the index unless that is generated with &quot;experimental&quot; among the <b>-options</b>.</dd> 
<dt><b>-report</b> <i>boolean</i></dt> 
<dd>If the <i>boolean</i> is true then the return value will be a textual, probably multiline, report on what was done. Defaults to false, in which case there is no particular return value.</dd> 
<dt><b>-reportcmd</b> <i>commandPrefix</i></dt> 
<dd>Every item in the report is handed as an extra argument to the command prefix. Since <b>index_from_catalogue</b> would typically be used at a rather high level in installation scripts and the like, the <i>commandPrefix</i> defaults to &quot;<b>puts</b> <b>stdout</b>&quot;. Use <b>list</b> to effectively disable this feature. The return values from the prefix are ignored.</dd>
<dd>The <b>package ifneeded</b> scripts that are generated contain one <b>package require docstrip</b> command and one <b>docstrip::sourcefrom</b> command. If the catalogue entry was of the <b>pkgProvide</b> kind then the <b>package ifneeded</b> script also contains the <b>package provide</b> command. <p>Note that <b>index_from_catalogue</b> never removes anything from an existing &quot;<i>pkgIndex.tcl</i>&quot; file. Hence you may need to delete it (or have <b>pkg_mkIndex</b> recreate it from scratch) before running <b>index_from_catalogue</b> to update some piece of information, such as a package version number.</p>  </dd></dl>
<dl> 
<dt><b>docstrip::util::modules_from_catalogue</b> <i>target</i> <i>source</i> ?<i>option</i> <i>value</i> ...?</dt> 
<dd>This command is an alternative to <b>index_from_catalogue</b> which creates Tcl Module (&quot;<i>.tm</i>&quot;) files rather than &quot;<i>pkgIndex.tcl</i>&quot; entries. Since this action is more similar to what <b>docstrip</b> classically does, it has features for putting pre- and postambles on the generated files. <p>The <i>source</i> argument is the name of the source file to generate &quot;<i>.tm</i>&quot; files from. The <i>target</i> argument is the directory which should count as a module path, i.e., this is what the relative paths derived from package names are joined to. The supported options are:</p> </dd>
</dl> <dl> 
<dt><b>-preamble</b> <i>message</i></dt> 
<dd>A message to put in the preamble (initial block of comments) of generated files. Defaults to a space. May be several lines, which are then separated by newlines. Traditionally used for copyright notices or the like, but metacomment lines provide an alternative to that.</dd> 
<dt><b>-postamble</b> <i>message</i></dt> 
<dd>Like <b>-preamble</b>, but the message is put at the end of the file instead of the beginning. Defaults to being empty.</dd> 
<dt><b>-sourceconf</b> <i>dictionary</i></dt> 
<dd>Specify <b>fileoptions</b> to use when reading the catalogue of the <i>source</i> (and also for reading the packages if the catalogue does not contain a <b>fileoptions</b> command). Defaults to being empty. Primarily useful if your system encoding is very different from that of the source file (e.g., one is a two-byte encoding and the other is a one-byte encoding). <b>ascii</b> and <b>utf-8</b> are not very different in that sense.</dd> 
<dt><b>-options</b> <i>terminals</i></dt> 
<dd>The <i>terminals</i> is a list of terminals in addition to <b>docstrip.tcl::catalogue</b> that should be held as true when extracting the catalogue. Defaults to being empty. This makes it possible to make use of &quot;variant sections&quot; in the catalogue itself, e.g. gaurd some entries with an extra &quot;experimental&quot; guard and thus prevent them from contributing packages unless those are generated with &quot;experimental&quot; among the <b>-options</b>.</dd> 
<dt><b>-formatpreamble</b> <i>commandPrefix</i></dt> 
<dd>Command prefix used to actually format the preamble. Takes four additional arguments <i>message</i>, <i>targetFilename</i>, <i>sourceFilename</i>, and <i>terminalList</i> and returns a fully formatted preamble. Defaults to using <b>classical_preamble</b> with a <i>metaprefix</i> of '##'.</dd> 
<dt><b>-formatpostamble</b> <i>commandPrefix</i></dt> 
<dd>Command prefix used to actually format the postamble. Takes four additional arguments <i>message</i>, <i>targetFilename</i>, <i>sourceFilename</i>, and <i>terminalList</i> and returns a fully formatted postamble. Defaults to using <b>classical_postamble</b> with a <i>metaprefix</i> of '##'.</dd> 
<dt><b>-report</b> <i>boolean</i></dt> 
<dd>If the <i>boolean</i> is true (which is the default) then the return value will be a textual, probably multiline, report on what was done. If it is false then there is no particular return value.</dd> 
<dt><b>-reportcmd</b> <i>commandPrefix</i></dt> 
<dd>Every item in the report is handed as an extra argument to this command prefix. Defaults to <b>list</b>, which effectively disables this feature. The return values from the prefix are ignored. Use for example &quot;<b>puts</b> <b>stdout</b>&quot; to get report items written immediately to the terminal.</dd>
<dd>An existing file of the same name as one to be created will be overwritten.</dd></dl>
<dl> 
<dt><b>docstrip::util::classical_preamble</b> <i>metaprefix</i> <i>message</i> <i>target</i> ?<i>source</i> <i>terminals</i> ...?</dt> 
<dd>This command returns a preamble in the classical <b>docstrip</b> style</dd>
</dl> <pre>##
## This is `TARGET',
## generated by the docstrip::util package.
##
## The original source files were:
##
## SOURCE (with options: `foo,bar')
##
## Some message line 1
## line2
## line3
</pre> <dl> 
 
<dd>if called as</dd>
</dl> <pre>docstrip::util::classical_preamble {##}\
  &quot;\nSome message line 1\nline2\nline3&quot; TARGET SOURCE {foo bar}
</pre> <dl> 
 
<dd>The command supports preambles for files generated from multiple sources, even though <b>modules_from_catalogue</b> at present does not need that.</dd>
</dl>
<dl> 
<dt><b>docstrip::util::classical_postamble</b> <i>metaprefix</i> <i>message</i> <i>target</i> ?<i>source</i> <i>terminals</i> ...?</dt> 
<dd>This command returns a postamble in the classical <b>docstrip</b> style</dd>
</dl> <pre>## Some message line 1
## line2
## line3
##
## End of file `TARGET'.
</pre> <dl> 
 
<dd>if called as</dd>
</dl> <pre>docstrip::util::classical_postamble {##}\
  &quot;Some message line 1\nline2\nline3&quot; TARGET SOURCE {foo bar}
</pre> <dl> 
 
<dd>In other words, the <i>source</i> and <i>terminals</i> arguments are ignored, but supported for symmetry with <b>classical_preamble</b>.</dd>
</dl>
<dl> 
<dt><b>docstrip::util::packages_provided</b> <i>text</i> ?<i>setup-script</i>?</dt> 
<dd>This command returns a list where every even index element is the name of a package <b>provide</b>d by <i>text</i> when that is evaluated as a Tcl script, and the following odd index element is the corresponding version. It is used to do package indexing of extracted pieces of code, in the manner of <b>pkg_mkIndex</b>. <p>One difference to <b>pkg_mkIndex</b> is that the <i>text</i> gets evaluated in a safe interpreter. <b>package require</b> commands are silently ignored, as are unknown commands (which includes <b>source</b> and <b>load</b>). Other errors cause processing of the <i>text</i> to stop, in which case only those package declarations that had been encountered before the error will be included in the return value.</p> <p>The <i>setup-script</i> argument can be used to customise the evaluation environment, if the code in <i>text</i> has some very special needs. The <i>setup-script</i> is evaluated in the local context of the <b>packages_provided</b> procedure just before the <i>text</i> is processed. At that time, the name of the slave command for the safe interpreter that will do this processing is kept in the local variable <b>c</b>. To for example copy the contents of the <b>::env</b> array to the safe interpreter, one might use a <i>setup-script</i> of</p> </dd>
</dl> <pre>  $c eval [list array set env [array get ::env]]</pre> <h2>SOURCE PROCESSING COMMANDS</h2>
<p>Unlike the previous group of commands, which would use <b>docstrip::extract</b> to extract some code lines and then process those further, the following commands operate on text consisting of all types of lines.</p>
<dl> 
<dt><b>docstrip::util::ddt2man</b> <i>text</i></dt> 
<dd>The <b>ddt2man</b> command reformats <i>text</i> from the general <b>docstrip</b> format to <b>doctools</b> &quot;<i>.man</i>&quot; format (Tcl Markup Language for Manpages). The different line types are treated as follows:</dd>
</dl> <dl> 
<dt>comment and metacomment lines</dt> 
<dd>The '%' and '%%' prefixes are removed, the rest of the text is kept as it is.</dd> 
<dt>empty lines</dt> 
<dd>These are kept as they are. (Effectively this means that they will count as comment lines after a comment line and as code lines after a code line.)</dd> 
<dt>code lines</dt> 
<dd><b>example_begin</b> and <b>example_end</b> commands are placed at the beginning and end of every block of consecutive code lines. Brackets in a code line are converted to <b>lb</b> and <b>rb</b> commands.</dd> 
<dt>verbatim guards</dt> 
<dd>These are processed as usual, so they do not show up in the result but every line in a verbatim block is treated as a code line.</dd> 
<dt>other guards</dt> 
<dd>These are treated as code lines, except that the actual guard is <b>emph</b>asised.</dd>
<dd>At the time of writing, no project has employed <b>doctools</b> markup in master source files, so experience of what works well is not available. A source file could however look as follows</dd></dl> <pre>% [manpage_begin gcd n 1.0]
% [keywords divisor]
% [keywords math]
% [moddesc {Greatest Common Divisor}]
% [require gcd [opt 1.0]]
% [description]
%
% [list_begin definitions]
% [call [cmd gcd] [arg a] [arg b]]
%   The [cmd gcd] procedure takes two arguments [arg a] and [arg b] which
%   must be integers and returns their greatest common divisor.
proc gcd {a b} {
%   The first step is to take the absolute values of the arguments.
%   This relieves us of having to worry about how signs will be treated
%   by the remainder operation.
   set a [expr {abs($a)}]
   set b [expr {abs($b)}]
%   The next line does all of Euclid's algorithm! We can make do
%   without a temporary variable, since $a is substituted before the
%   [lb]set a $b[rb] and thus continues to hold a reference to the
%   &quot;old&quot; value of [var a].
   while {$b&gt;0} { set b [expr { $a % [set a $b] }] }
%   In Tcl 8.3 we might want to use [cmd set] instead of [cmd return]
%   to get the slight advantage of byte-compilation.
%&lt;tcl83&gt;  set a
%&lt;!tcl83&gt;   return $a
}
% [list_end]
%
% [manpage_end]
</pre> <dl> 
 
<dd>If the above text is fed through <b>docstrip::util::ddt2man</b> then the result will be a syntactically correct <b>doctools</b> manpage, even though its purpose is a bit different. <p>It is suggested that master source code files with <b>doctools</b> markup are given the suffix &quot;<i>.ddt</i>&quot;, hence the &quot;ddt&quot; in <b>ddt2man</b>.</p> </dd>
</dl>
<dl> 
<dt><b>docstrip::util::guards</b> <i>subcmd</i> <i>text</i></dt> 
<dd>The <b>guards</b> command returns information (mostly of a statistical nature) about the ordinary docstrip guards that occur in the <i>text</i>. The <i>subcmd</i> selects what is returned.</dd>
</dl> <dl> 
<dt><b>counts</b></dt> 
<dd>List the guard expression terminals with counts. The format of the return value is a dictionary which maps the terminal name to the number of occurencies of it in the file.</dd> 
<dt><b>exprcount</b></dt> 
<dd>List the guard expressions with counts. The format of the return value is a dictionary which maps the expression to the number of occurencies of it in the file.</dd> 
<dt><b>exprerr</b></dt> 
<dd>List the syntactically incorrect guard expressions (e.g. parentheses do not match, or a terminal is missing). The return value is a list, with the elements in no particular order.</dd> 
<dt><b>expressions</b></dt> 
<dd>List the guard expressions. The return value is a list, with the elements in no particular order.</dd> 
<dt><b>exprmods</b></dt> 
<dd>List the guard expressions with modifiers. The format of the return value is a dictionary where each index is a guard expression and each entry is a string with one character for every guard line that has this expression. The characters in the entry specify what modifier was used in that line: +, -, *, /, or (for guard without modifier:) space. This is the most primitive form of the information gathered by <b>guards</b>.</dd> 
<dt><b>names</b></dt> 
<dd>List the guard expression terminals. The return value is a list, with the elements in no particular order.</dd> 
<dt><b>rotten</b></dt> 
<dd>List the malformed guard lines (this does not include lines where only the expression is malformed, though). The format of the return value is a dictionary which maps line numbers to their contents.</dd>
</dl> <dl> 
<dt><b>docstrip::util::patch</b> <i>source-var</i> <i>terminals</i> <i>fromtext</i> <i>diff</i> ?<i>option</i> <i>value</i> ...?</dt> 
<dd>This command tries to apply a <b>diff</b> file (for example a contributed patch) that was computed for a generated file to the <b>docstrip</b> source. This can be useful if someone has edited a generated file, thus mistaking it for being the source. This command makes no presumptions which are specific for the case that the generated file is a Tcl script. <p><b>patch</b> requires that the source file to patch is kept as a list of lines in a variable, and the name of that variable in the calling context is what goes into the <i>source-var</i> argument. The <i>terminals</i> is the list of terminals used to extract the file that has been patched. The <i>diff</i> is the actual diff to apply (in a format as explained below) and the <i>fromtext</i> is the contents of the file which served as &quot;from&quot; when the diff was computed. Options can be used to further control the process.</p> <p>The process works by &quot;lifting&quot; the hunks in the <i>diff</i> from generated to source file, and then applying them to the elements of the <i>source-var</i>. In order to do this lifting, it is necessary to determine how lines in the <i>fromtext</i> correspond to elements of the <i>source-var</i>, and that is where the <i>terminals</i> come in; the source is first <b>extract</b>ed under the given <i>terminals</i>, and the result of that is then matched against the <i>fromtext</i>. This produces a map which translates line numbers stated in the <i>diff</i> to element numbers in <i>source-var</i>, which is what is needed to lift the hunks.</p> <p>The reason that both the <i>terminals</i> and the <i>fromtext</i> must be given is twofold. First, it is very difficult to keep track of how many lines of preamble are supplied some other way than by copying lines from source files. Second, a generated file might contain material from several source files. Both make it impossible to predict what line number an extracted file would have in the generated file, so instead the algorithm for computing the line number map looks for a block of lines in the <i>fromtext</i> which matches what can be extracted from the source. This matching is affected by the following options:</p> </dd>
</dl> <dl> 
<dt><b>-matching</b> <i>mode</i></dt> 
<dd>How equal must two lines be in order to match? The supported <i>mode</i>s are:</dd>
</dl> <dl> 
<dt><b>exact</b></dt> 
<dd>Lines must be equal as strings. This is the default.</dd> 
<dt><b>anyspace</b></dt> 
<dd>All sequences of whitespace characters are converted to single spaces before comparing.</dd> 
<dt><b>nonspace</b></dt> 
<dd>Only non-whitespace characters are considered when comparing.</dd> 
<dt><b>none</b></dt> 
<dd>Any two lines are considered to be equal.</dd>
</dl> <dl> 
<dt><b>-metaprefix</b> <i>string</i></dt> 
<dd>The <b>-metaprefix</b> value to use when extracting. Defaults to &quot;%%&quot;, but for Tcl code it is more likely that &quot;#&quot; or &quot;##&quot; had been used for the generated file.</dd> 
<dt><b>-trimlines</b> <i>boolean</i></dt> 
<dd>The <b>-trimlines</b> value to use when extracting. Defaults to true.</dd>
<dd>The return value is in the form of a unified diff, containing only those hunks which were not applied or were only partially applied; a comment in the header of each hunk specifies which case is at hand. It is normally necessary to manually review both the return value from <b>patch</b> and the patched text itself, as this command cannot adjust comment lines to match new content. <p>An example use would look like</p> </dd></dl> <pre>set sourceL [split [docstrip::util::thefile from.dtx] \n]
set terminals {foo bar baz}
set fromtext [docstrip::util::thefile from.tcl]
set difftext [exec diff --unified from.tcl to.tcl]
set leftover [docstrip::util::patch sourceL $terminals $fromtext\
  [docstrip::util::import_unidiff $difftext] -metaprefix {#}]
set F [open to.dtx w]; puts $F [join $sourceL \n]; close $F
return $leftover
</pre> <dl> 
 
<dd>Here, &quot;<i>from.dtx</i>&quot; was used as source for &quot;<i>from.tcl</i>&quot;, which someone modified into &quot;<i>to.tcl</i>&quot;. We're trying to construct a &quot;<i>to.dtx</i>&quot; which can be used as source for &quot;<i>to.tcl</i>&quot;.</dd>
</dl>
<dl> 
<dt><b>docstrip::util::thefile</b> <i>filename</i> ?<i>option</i> <i>value</i> ...?</dt> 
<dd>The <b>thefile</b> command opens the file <i>filename</i>, reads it to end, closes it, and returns the contents (dropping a final newline if there is one). The option-value pairs are passed on to <b>fconfigure</b> to configure the open file channel before anything is read from it.</dd> 
<dt><b>docstrip::util::import_unidiff</b> <i>diff-text</i> ?<i>warning-var</i>?</dt> 
<dd>This command parses a unified (<b>diff</b> flags <b>-U</b> and <b>--unified</b>) format diff into the list-of-hunks format expected by <b>docstrip::util::patch</b>. The <i>diff-text</i> argument is the text to parse and the <i>warning-var</i> is, if specified, the name in the calling context of a variable to which any warnings about parsing problems will be <b>append</b>ed. <p>The return value is a list of <i>hunks</i>. Each hunk is a list of five elements &quot;<i>start1</i> <i>end1</i> <i>start2</i> <i>end2</i> <i>lines</i>&quot;. <i>start1</i> and <i>end1</i> are line numbers in the &quot;from&quot; file of the first and last respectively lines of the hunk. <i>start2</i> and <i>end2</i> are the corresponding line numbers in the &quot;to&quot; file. Line numbers start at 1. The <i>lines</i> is a list with two elements for each line in the hunk; the first specifies the type of a line and the second is the actual line contents. The type is <b>-</b> for lines only in the &quot;from&quot; file, <b>+</b> for lines that are only in the &quot;to&quot; file, and <b>0</b> for lines that are in both.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>docstrip, doctools, doctools_fmt</p> <h2>KEYWORDS</h2>
<p>\.ddt, .dtx, LaTeX, Tcl module, catalogue, diff, docstrip, doctools, documentation, literate programming, module, package indexing, patch, source</p> <h2>CATEGORY</h2>
<p>Documentation tools</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2003–2010 Lars Hellström &lt;Lars dot Hellstrom at residenset dot net&gt;
</pre>
