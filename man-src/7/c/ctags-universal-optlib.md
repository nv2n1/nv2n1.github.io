---
title: "ctags-universal-optlib(7)"
name: "ctags-universal-optlib"
section: "7"
letter: "c"
url: "/docs/linux/man/7-ctags-universal-optlib/"
description: "ctags-optlib – Universal Ctags parser definition language"
---

<p>ctags-optlib - Universal Ctags parser definition language</p> <h2>SYNOPSIS</h2>
<pre><code>ctags [options] [file(s)]
etags [options] [file(s)]</code></pre><h2>DESCRIPTION</h2>
<p><i>Exuberant Ctags</i>, the ancestor of <i>Universal Ctags</i>, has provided the way to define a new parser from command line. Universal Ctags extends and refines this feature. <i>optlib parser</i> is the name for such parser in Universal Ctags. &quot;opt&quot; intends a parser is defined with combination of command line options. &quot;lib&quot; intends an optlib parser can be more than ad-hoc personal configuration.</p>
<p>This man page is for people who want to define an optlib parser. The readers should read <a href="/docs/linux/man/1-ctags/">ctags</a>(1) of Universal Ctags first.</p>
<p>Following options are for defining (or customizing) a parser:</p> <ul> <li><b>--langdef=&lt;name&gt;</b></li> <li><b>--map-&lt;LANG&gt;=[+|-]&lt;extension&gt;|&lt;pattern&gt;</b></li> <li><b>--kinddef-&lt;LANG&gt;=&lt;letter&gt;,&lt;name&gt;,&lt;description&gt;</b></li> <li><b>--regex-&lt;LANG&gt;=/&lt;line_pattern&gt;/&lt;name_pattern&gt;/&lt;kind-spec&gt;/[&lt;flags&gt;]</b></li> <li><b>--mline-regex-&lt;LANG&gt;=/&lt;line_pattern&gt;/&lt;name_pattern&gt;/&lt;kind-spec&gt;/{mgroup=&lt;N&gt;}[&lt;flags&gt;]</b></li>
</ul><p>Following options are for controlling loading parser definition:</p> <ul> <li><b>--options=&lt;pathname&gt;</b></li> <li><b>--options-maybe=&lt;pathname&gt;</b></li> <li><b>--optlib-dir=[+]&lt;directory&gt;</b></li>
</ul><p>The design of options and notations for defining a parser in Exuberant Ctags may focus on reducing the number of typing by user. Reducing the number of typing is important for users who want to define (or customize) a parser quickly.</p>
<p>On the other hand, the design in Universal Ctags focuses on maintainability. The notation of Universal Ctags is redundant than that of Exuberant Ctags; the newly introduced kind should be declared explicitly, (long) names are approved than one-letter flags specifying kinds, and naming rules are stricter.</p>
<p>This man page explains only stable options and flags. Universal Ctags also introduces experimental options and flags which have names starting with <b>_</b>. For documentation on these options and flags, visit Universal Ctags web site at &lt;https://ctags.io/&gt;.</p> <h3>Storing a parser definition to a file</h3>
<p>Though it is possible to define a parser from command line, you don't want to type the same command line each time when you need the parser. You can store options for defining a parser into a file.</p>
<p>ctags loads files (preload files) listed in &quot;FILES&quot; section of <a href="/docs/linux/man/1-ctags/">ctags</a>(1) at program starting up. You can put your parser definition needed usually to the files.</p>
<p><b>--options=&lt;pathname&gt;</b>, <b>--options-maybe=&lt;pathname&gt;</b>, and <b>--optlib-dir=[+]&lt;directory&gt;</b> are for loading optlib files you need occasionally. See &quot;Option File Options&quot; section of <a href="/docs/linux/man/1-ctags/">ctags</a>(1) for these options.</p>
<p>As explained in &quot;FILES&quot; section of <a href="/docs/linux/man/1-ctags/">ctags</a>(1), options for defining a parser listed line by line in an optlib file. Prefixed white spaces are ignored. A line starting with '#' is treated as a comment. Escaping shell meta character is not needed.</p>
<p>Use <b>.ctags</b> as file extension for optlib file. You can define multiple parsers in an optlib file but it is better to make a file for each parser definition.</p>
<p><b>--_echo=&lt;msg&gt;</b> and <b>--_force-quit=&lt;num&gt;</b> options are for debugging optlib parser.</p> <h3>Overview for defining a parser</h3> <dl> 
<dt>1.</dt> 
<dd>Design the parser <p>You need know both the target language and the ctags' concepts (definition, reference, kind, role, field, extra). About the concepts, <a href="/docs/linux/man/1-ctags/">ctags</a>(1) of Universal Ctags may help you.</p> </dd> 
<dt>2.</dt> 
<dd>Give a name to the parser <p>Use <b>--langdef=&lt;name&gt;</b> option. <i>&lt;name&gt;</i> is referred as <i>&lt;LANG&gt;</i> in the later steps.</p> </dd> 
<dt>3.</dt> 
<dd>Give a file pattern or file extension for activating the parser <p>Use <b>--map-&lt;LANG&gt;=[+|-]&lt;extension&gt;|&lt;pattern&gt;</b>.</p> </dd> 
<dt>4.</dt> 
<dd>Define kinds <p>Use <b>--kinddef-&lt;LANG&gt;=&lt;letter&gt;,&lt;name&gt;,&lt;description&gt;</b> option. Universal Ctags introduces this option. Exuberant Ctags doesn't have. In Exuberant Ctags, a kind is defined as a side effect of specifying <b>--regex-&lt;LANG&gt;=</b> option. So user doesn't have a chance to recognize how important the definition of kind.</p> </dd> 
<dt>5.</dt> 
<dd>Define patterns <p>Use <b>--regex-&lt;LANG&gt;=/&lt;line_pattern&gt;/&lt;name_pattern&gt;/&lt;kind-spec&gt;/[&lt;flags&gt;]</b> option for a single-line regular expression. You can also use <b>--mline-regex-&lt;LANG&gt;=/&lt;line_pattern&gt;/&lt;name_pattern&gt;/&lt;kind-spec&gt;/{mgroup=&lt;N&gt;}[&lt;flags&gt;]</b> option for a multi-line regular expression.</p> <p>As <i>&lt;kind-spec&gt;</i>, you can use the one-letter flag defined with <b>--kinddef-&lt;LANG&gt;=&lt;letter&gt;,&lt;name&gt;,&lt;description&gt;</b> option.</p> </dd>
</dl><h2>OPTIONS</h2> <dl> 
<dt><b><b>--langdef=&lt;name&gt;</b></b></dt> 
<dd>Defines a new user-defined language, <i>&lt;name&gt;</i>, to be parsed with regular expressions. Once defined, <i>&lt;name&gt;</i> may be used in other options taking language names. <p><i>&lt;name&gt;</i> must consist of alphanumeric characters, '<b>#</b>', or '<b>+</b>' ('[a-zA-Z0-9#+]+'). The graph characters other than '<b>#</b>' and '<b>+</b>' are disallowed (or reserved). Some of them (<b>[-=:{.]</b>) are disallowed because they can make the command line parser of ctags confused. The rest of them are just reserved for future extending ctags.</p> <p><b>all</b> is an exception. <b>all</b> as <i>&lt;name&gt;</i> is not acceptable. It is a reserved word. See the description of <b>--kinds-(&lt;LANG&gt;|all)=[+|-](&lt;kinds&gt;|*)</b> option in <a href="/docs/linux/man/1-ctags/">ctags</a>(1) about how the reserved word is used.</p> <p><b>NONE</b> is another exception. <b>NONE</b> as <i>&lt;name&gt;</i> is not acceptable.</p> <p>The names of built-in parsers are capitalized. When ctags evaluates an option in a command line, and chooses a parser, ctags uses the names of parsers in a case-insensitive way. Therefore, giving a name started from a lowercase character doesn't help you to avoid the parser name confliction. However, in a tags file, ctags prints parser names in a case-sensitive way; it prints a parser name as specified in <b>--langdef=&lt;name&gt;</b> option. Therefore, we recommend you to give a name started from a lowercase character to your private optlib parser. With this convention, people can know where a tag entry in a tag file comes from a built-in parser or a private optlib parser.</p> </dd> 
<dt><b><b>--kinddef-&lt;LANG&gt;=&lt;letter&gt;,&lt;name&gt;,&lt;description&gt;</b></b></dt> 
<dd>Define a kind for <i>&lt;LANG&gt;</i>. Be not confused this with <b>--kinds-&lt;LANG&gt;</b>. <p><i>&lt;letter&gt;</i> must be an alphabetical character ('[a-zA-EG-Z]') other than &quot;F&quot;. &quot;F&quot; has been reserved for representing a file since Exuberant Ctags.</p> <p><i>&lt;name&gt;</i> must start with an alphabetic character, and the rest must be alphanumeric ('[a-zA-Z][a-zA-Z0-9]*'). Do not use &quot;file&quot; as <i>&lt;name&gt;</i>. It has been reserved for representing a file since Exuberant Ctags.</p> <p>Note that using a number character in a <i>&lt;name&gt;</i> violates the version 2 of tags file format though ctags accepts it. For more detail, see tags(5).</p> <p><i>&lt;description&gt;</i> comes from any printable ASCII characters. The exception is <b>{</b> and <b>\</b>. <b>{</b> is reserved for adding flags this option in the future. So put <b>\</b> before <b>{</b> to include <b>{</b> to a description. To include <b>\</b> itself to a description, put <b>\</b> before <b>\</b>.</p> <p>Both <i>&lt;letter&gt;</i>, <i>&lt;name&gt;</i> and their combination must be unique in a <i>&lt;LANG&gt;</i>.</p> <p>This option is newly introduced in Universal Ctags. This option reduces the typing defining a regex pattern with <b>--regex-&lt;LANG&gt;=</b>, and keeps the consistency of kind definitions in a language.</p> <p>The <i>&lt;letter&gt;</i> can be used as an argument for <b>--kinds-&lt;LANG&gt;</b> option to enable or disable the kind. Unless <b>K</b> field is enabled, the <i>&lt;letter&gt;</i> is used as value in the &quot;kind&quot; extension field in tags output.</p> <p>The <i>&lt;name&gt;</i> surrounded by braces can be used as an argument for <b>--kind-&lt;LANG&gt;</b> option. If <b>K</b> field is enabled, the <i>&lt;name&gt;</i> is used as value in the &quot;kind&quot; extension field in tags output.</p> <p>The <i>&lt;description&gt;</i> and <i>&lt;letter&gt;</i> are listed in <b>--list-kinds</b> output. All three elements of the kind-spec are listed in <b>--list-kinds-full</b> output. Don't use braces in the <i>&lt;description&gt;</i>. They will be used meta characters in the future.</p> </dd> 
<dt><b><b>--regex-&lt;LANG&gt;=/&lt;line_pattern&gt;/&lt;name_pattern&gt;/&lt;kind-spec&gt;/[&lt;flags&gt;]</b></b></dt> 
<dd>Define a single-line regular expression. <p>The <i>/&lt;line_pattern&gt;/&lt;name_pattern&gt;/</i> pair defines a regular expression replacement pattern, similar in style to <b>sed</b> substitution commands, <b>s/regexp/replacement/</b>, with which to generate tags from source files mapped to the named language, <i>&lt;LANG&gt;</i>, (case-insensitive; either a built-in or user-defined language).</p> <p>The regular expression, <i>&lt;line_pattern&gt;</i>, defines an extended regular expression (roughly that used by <a href="/docs/linux/man/1-egrep/">egrep</a>(1)), which is used to locate a single source line containing a tag and may specify tab characters using <b>\t</b>.</p> <p>When a matching line is found, a tag will be generated for the name defined by <i>&lt;name_pattern&gt;</i>, which generally will contain the special back-references <b>\1</b> through <b>\9</b> to refer to matching sub-expression groups within <i>&lt;line_pattern&gt;</i>.</p> <p>The '<b>/</b>' separator characters shown in the parameter to the option can actually be replaced by any character. Note that whichever separator character is used will have to be escaped with a backslash ('<b>\</b>') character wherever it is used in the parameter as something other than a separator. The regular expression defined by this option is added to the current list of regular expressions for the specified language unless the parameter is omitted, in which case the current list is cleared.</p> <p>Unless modified by <i>&lt;flags&gt;</i>, <i>&lt;line_pattern&gt;</i> is interpreted as a POSIX extended regular expression. The <i>&lt;name_pattern&gt;</i> should expand for all matching lines to a non-empty string of characters, or a warning message will be reported unless <b>{placeholder}</b> regex flag is specified.</p> <p>A kind specifier (<i>&lt;kind-spec&gt;</i>) for tags matching regexp may follow <i>&lt;name_pattern&gt;</i>, which will determine what kind of tag is reported in the <b>kind</b> extension field (see tags(5)).</p> <p><i>&lt;kind-spec&gt;</i> has two forms: <i>one-letter form</i> and <i>full form</i>.</p> <p>The one-letter form in the form of <b>&lt;letter&gt;</b>. It just refers a kind <i>&lt;letter&gt;</i> defined with <b>--kinddef-&lt;LANG&gt;</b>. This form is recommended in Universal Ctags.</p> <p>The full form of <i>&lt;kind-spec&gt;</i> is in the form of <b>&lt;letter&gt;,&lt;name&gt;,&lt;description&gt;</b>. Either the kind <i>&lt;name&gt;</i> and/or the <i>&lt;description&gt;</i> can be omitted. See the description of <b>--kinddef-&lt;LANG&gt;=&lt;letter&gt;,&lt;name&gt;,&lt;description&gt;</b> option about the elements.</p> <p>The full form is supported only for keeping the compatibility with Exuberant Ctags which does not have <b>--kinddef-&lt;LANG&gt;</b> option. Supporting the form will be removed from Universal Ctags in the future.</p> <p>About <i>&lt;flags&gt;</i>, see &quot;FLAGS FOR <b>--regex-&lt;LANG&gt;</b> OPTION&quot;.</p> <p>For more information on the regular expressions used by ctags, see either the regex(5,7) man page, or the GNU info documentation for regex (e.g. &quot;<b>info regex</b>&quot;).</p> </dd> 
<dt><b><b>--list-regex-flags</b></b></dt> 
<dd>Lists the flags that can be used in <b>--regex-&lt;LANG&gt;</b> option.</dd> 
<dt><b><b>--list-mline-regex-flags</b></b></dt> 
<dd>Lists the flags that can be used in <b>--mline-regex-&lt;LANG&gt;</b> option.</dd> 
<dt><b><b>--mline-regex-&lt;LANG&gt;=/&lt;line_pattern&gt;/&lt;name_pattern&gt;/&lt;kind-spec&gt;/{mgroup=&lt;N&gt;}[&lt;flags&gt;]</b></b></dt> 
<dd>Define a multi-line regular expression. <p>This option is similar to <b>--regex-&lt;LANG&gt;</b> option except the pattern is applied to the whole file’s contents, not line by line.</p> <p>See &quot;FLAGS FOR --mline-regex-&lt;LANG&gt; OPTION&quot; about <b>{mgroup=&lt;N&gt;}</b>. <b>{mgroup=&lt;N&gt;}</b> flag is a must.</p> </dd> 
<dt><b><b>--_echo=&lt;message&gt;</b></b></dt> 
<dd>Print <i>&lt;message&gt;</i> to the standard error stream. This is helpful to understand (and debug) optlib loading feature of Universal Ctags.</dd> 
<dt><b><b>--_force-quit[=&lt;num&gt;]</b></b></dt> 
<dd>Exits immediately when this option is processed. If <i>&lt;num&gt;</i> is used as exit status. The default is 0. This is helpful to debug optlib loading feature of Universal Ctags.</dd>
</dl><h3>FLAGS FOR <b>--regex-&lt;LANG&gt;</b> OPTION</h3>
<p>You can specify more than one flag, <b>&lt;letter&gt;|{&lt;name&gt;}</b>, at the end of <b>--regex-&lt;LANG&gt;</b> to control how Universal Ctags uses the pattern.</p>
<p>Exuberant Ctags uses a <i>&lt;letter&gt;</i> to represent a flag. In Universal Ctags, a <i>&lt;name&gt;</i> surrounded by braces (name form) can be used in addition to <i>&lt;letter&gt;</i>. The name form makes a user reading an optlib file easier.</p>
<p>The most of all flags newly added in Universal Ctags don't have the one-letter representation. All of them have only the name representation. <b>--list-regex-flags</b> lists all the flags.</p> <dl> 
<dt><b><b>basic</b> (one-letter form <b>b</b>)</b></dt> 
<dd>The pattern is interpreted as a POSIX basic regular expression.</dd> 
<dt><b><b>exclusive</b> (one-letter form <b>x</b>)</b></dt> 
<dd>Skip testing the other patterns if a line is matched to this pattern. This is useful to avoid using CPU to parse line comments.</dd> 
<dt><b><b>extend</b> (one-letter form <b>e</b>)</b></dt> 
<dd>The pattern is interpreted as a POSIX extended regular expression (default).</dd> 
<dt><b><b>pcre2</b> (one-letter form <b>p</b>, experimental)</b></dt> 
<dd>The pattern is interpreted as a PCRE2 regular expression explained in <a href="/docs/linux/man/3-pcre2syntax/">pcre2syntax</a>(3). This flag is available only if the ctags is built with <b>pcre2</b> library. See the output of <b>--list-features</b> option to know whether your ctags is built-with <b>pcre2</b> or not.</dd> 
<dt><b><b>icase</b> (one-letter form <b>i</b>)</b></dt> 
<dd>The regular expression is to be applied in a case-insensitive manner.</dd> 
<dt><b><b>placeholder</b></b></dt> 
<dd>Don't emit a tag captured with a regex pattern. The replacement can be an empty string. See the following description of <b>scope=...</b> flag about how this is useful.</dd> 
<dt><b><b>postrun</b></b></dt> 
<dd>Match the pattern at the end of all the parsing processes, including:</dd>
</dl> <ul> <li>running the built-in code for <b>&lt;LANG&gt;</b>,</li> <li>applying <b>--mline-regex-&lt;LANG&gt;</b> patterns,</li> <li>applying <b>--_mtable-regex-&lt;LANG&gt;</b> patterns, and</li> <li>applying non-<b>postrun</b> <b>--regex-&lt;LANG&gt;=</b> patterns.</li>
</ul>
<p>This flag is helpful when combined with <b>scope=intervaltab</b>.</p>
<p>The built-in code processes source files line-by-line delivered by the main part of ctags. The main part applies non-<b>postrun</b> <b>--regex-&lt;LANG&gt;=</b> patterns to a line just after delivering the line to the code of built-in code. Thus, non-<b>postrun</b> <b>--regex-&lt;LANG&gt;=</b> patterns cannot refer to the tags information finally extracted by the built-in code.</p>
<p>This is where the <b>postrun</b> comes into play. The main part never applies <b>postrun</b> <b>--regex-&lt;LANG&gt;=</b> patterns when delivering lines to the code of built-in code. Instead, it applies the <b>postrun</b> patterns in batch after delivering all lines to the built-in code. The <b>postrun</b> patterns can refer to the tags information extracted by the built-in code.</p>
<p><b>--mline-regex-&lt;LANG&gt;</b> and <b>--_mtable-regex-&lt;LANG&gt;</b> have no <b>{postrun}</b> flag because the main part always applies the patterns specified with the options after running the built-in code for <b>&lt;LANG&gt;</b>.</p>
<p>See also the description of <b>scope=intervaltab</b> flag.</p>
<dl> 
<dt><b><b>scope=intervaltab</b></b></dt> 
<dd>Use the interval table maintained by the main part of ctags to fill in the <b>scope:</b> field. This flag is useful for extending a built-in parser with the <b>--regex-&lt;LANG&gt;=</b> option with <b>postrun</b> flag. <p>The interval table holds tag entries having both <b>line:</b> and <b>end:</b> fields. These tag entries are stored in a table keyed by their <b>line:</b> and <b>end:</b> field pairs. Therefore, the table can answer queries like, &quot;Is there a tag entry that includes this line?&quot; or &quot;Which tag entry contains this line?&quot;</p> <p>The source line, where <b>postrun</b> <b>--regex-&lt;LANG&gt;</b> pattern finds a language object, can be a key for such queries. The tag entry returned by the table is set in the <b>scope:</b> field of the newly created tag entry for the language object.</p> <p><b>postrun</b> flag is needed for running the built-in parser that stores tag entries before applying patterns specified with <b>--regex-&lt;LANG&gt;</b>.</p> <p>See also the example in &quot;Using the interval table&quot;.</p> </dd> 
<dt><b><b>scope=(ref|push|pop|clear|set|replace)</b></b></dt> 
<dd>Specify what to do with the internal scope stack. <p>A parser programmed with <b>--regex-&lt;LANG&gt;</b> has a stack (scope stack) internally. You can use it for tracking scope information. The <b>scope=...</b> flag is for manipulating and utilizing the scope stack.</p> <p>If <b>{scope=push}</b> is specified, a tag captured with <b>--regex-&lt;LANG&gt;</b> is pushed to the stack. <b>{scope=push}</b> implies <b>{scope=ref}</b>.</p> <p>You can fill the scope field (<b>scope:</b>) of captured tag with <b>{scope=ref}</b>. If <b>{scope=ref}</b> flag is given, ctags attaches the tag at the top to the tag captured with <b>--regex-&lt;LANG&gt;</b> as the value for the <b>scope:</b> field.</p> <p>ctags pops the tag at the top of the stack when <b>--regex-&lt;LANG&gt;</b> with <b>{scope=pop}</b> is matched to the input line.</p> <p>Specifying <b>{scope=clear}</b> removes all the tags in the scope. Specifying <b>{scope=set}</b> removes all the tags in the scope, and then pushes the captured tag as <b>{scope=push}</b> does.</p> <p><b>{scope=replace}</b> does the three things sequentially. First it does the same as <b>{scope=pop}</b>, then fills the <b>scope:</b> field of the tag captured with <b>--regex-&lt;LANG&gt;</b>, and pushes the tag to the scope stack as if <b>{scope=push}</b> was given finally. You cannot specify another scope action together with <b>{scope=replace}</b>.</p> <p>You don't want to specify <b>{scope=pop}{scope=push}</b> as an alternative to <b>{scope=replace}</b>; <b>{scope=pop}{scope=push}</b> fills the <b>scope:</b> field of the tag captured with <b>--regex-&lt;LANG&gt;</b> first, then pops the tag at the top of the stack, and pushes the captured tag to the scope stack finally. The timing when filling the end field is different between <b>{scope=replace}</b> and <b>{scope=pop}{scope=push}</b>.</p> <p>In some cases, you may want to use <b>--regex-&lt;LANG&gt;</b> only for its side effects: using it only to manipulate the stack but not for capturing a tag. In such a case, make <i>&lt;name_pattern&gt;</i> component of <b>--regex-&lt;LANG&gt;</b> option empty while specifying <b>{placeholder}</b> as a regex flag. For example, a non-named tag can be put on the stack by giving a regex flag &quot;<b>{scope=push}{placeholder}</b>&quot;.</p> <p>You may wonder what happens if a regex pattern with <b>{scope=ref}</b> flag matches an input line but the stack is empty, or a non-named tag is at the top. If the regex pattern contains a <b>{scope=ref}</b> flag and the stack is empty, the <b>{scope=ref}</b> flag is ignored and nothing is attached to the <b>scope:</b> field.</p> <p>If the top of the stack contains an unnamed tag, ctags searches deeper into the stack to find the top-most named tag. If it reaches the bottom of the stack without finding a named tag, the <b>{scope=ref}</b> flag is ignored and nothing is attached to the <b>scope:</b> field.</p> <p>When a named tag on the stack is popped or cleared as the side effect of a pattern matching, ctags attaches the line number of the match to the <b>end:</b> field of the named tag.</p> <p>ctags clears all of the tags on the stack when it reaches the end of the input source file. The line number of the end is attached to the <b>end:</b> field of the cleared tags.</p> </dd> 
<dt><b><b>warning=&lt;message&gt;</b></b></dt> 
<dd>print the given <i>&lt;message&gt;</i> at WARNING level</dd> 
<dt><b><b>fatal=&lt;message&gt;</b></b></dt> 
<dd>print the given <i>&lt;message&gt;</i> and exit</dd>
</dl><h3>FLAGS FOR <b>--mline-regex-&lt;LANG&gt;</b> OPTION</h3> <dl> 
<dt><b><b>mgroup=&lt;N&gt;</b></b></dt> 
<dd>decide the location of the tag extracted with <b>--mline-regex-&lt;LANG&gt;</b> option. <p><i>&lt;N&gt;</i> is the number of a capture group in the pattern, which is used to record the line number location of the tag. <b>mgroup=&lt;N&gt;</b> flag is not an optional. You <b>must</b> add an <b>mgroup=&lt;N&gt;</b> flag, even if the <i>&lt;N&gt;</i> is <b>0</b> (meaning the start position of the whole regex pattern).</p> </dd> 
<dt><b><b>scope=intervaltab</b></b></dt> 
<dd>See the description for the flag in &quot;FLAGS FOR --regex-&lt;LANG&gt; OPTION&quot;. <p>Unlike <b>--regex-&lt;LANG&gt;</b> option, you don't have to specify <b>postrun</b> flag.</p> </dd>
</dl><h2>EXAMPLES</h2> <h3>Perl Pod</h3>
<p>This is the definition (pod.ctags) used in ctags for parsing Pod (&lt;https://perldoc.perl.org/perlpod.html&gt;) file.</p> 
<pre>--langdef=pod
--map-pod=+.pod
--kinddef-pod=c,chapter,chapters
--kinddef-pod=s,section,sections
--kinddef-pod=S,subsection,subsections
--kinddef-pod=t,subsubsection,subsubsections
--regex-pod=/^=head1[ \t]+(.+)/\1/c/
--regex-pod=/^=head2[ \t]+(.+)/\1/s/
--regex-pod=/^=head3[ \t]+(.+)/\1/S/
--regex-pod=/^=head4[ \t]+(.+)/\1/t/
</pre>
<h3>Using scope regex flags</h3>
<p>Let's think about writing a parser for a very small subset of the Ruby language.</p>
<p>input source file (<b>input.srb</b>):</p> 
<pre>class Example
  def methodA
        puts &quot;in class_method&quot;
  end
  def methodB
        puts &quot;in class_method&quot;
  end
end
</pre>
<p>The parser for the input should capture <b>Example</b> with <b>class</b> kind, <b>methodA</b>, and <b>methodB</b> with <b>method</b> kind. <b>methodA</b> and <b>methodB</b> should have <b>Example</b> as their scope. <b>end:</b> fields of each tag should have proper values.</p>
<p>optlib file (<b>sub-ruby.ctags</b>):</p> 
<pre>--langdef=subRuby
--map-subRuby=.srb
--kinddef-subRuby=c,class,classes
--kinddef-subRuby=m,method,methods
--regex-subRuby=/^class[ \t]+([a-zA-Z][a-zA-Z0-9]+)/\1/c/{scope=push}
--regex-subRuby=/^end///{scope=pop}{placeholder}
--regex-subRuby=/^[ \t]+def[ \t]+([a-zA-Z][a-zA-Z0-9_]+)/\1/m/{scope=push}
--regex-subRuby=/^[ \t]+end///{scope=pop}{placeholder}
</pre>
<p>command line and output:</p> 
<pre>$ ctags --quiet --fields=+eK \
--options=./sub-ruby.ctags -o - input.srb
Example input.srb       /^class Example$/;&quot;     class   end:8
methodA input.srb       /^  def methodA$/;&quot;     method  class:Example   end:4
methodB input.srb       /^  def methodB$/;&quot;     method  class:Example   end:7
</pre>
<h3>Using the interval table</h3>
<p>Let's try to extract kernel threads defined in Linux kernel.</p>
<p><b>kthread_run</b> is the function for creating and starting a kernel thread. For example, <b>kswapd</b> kernel thread is created with the function like (quoted from linux/mm/vmscan.c):</p> 
<pre>void kswapd_run(int nid)
{
                /* ... */
                pgdat-&gt;kswapd = kthread_run(kswapd, pgdat, &quot;kswapd%d&quot;, nid);
                /* ... */
</pre>
<p><b>kthread-v1.ctags</b> illustrates the way to extract the name of kernel threads appeared at the third argument of <b>kthread_run</b>.</p>
<p><b>kthread-v1.ctags</b>:</p> 
<pre>--kinddef-C=K,kernelThread,the name of kernel thread in Linux kernel
--regex-C=/kthread_run\([^&quot;]+&quot;([^&quot;]+)&quot;/\1/K/
</pre>
<p>With <b>kthread-v1.ctags</b>, ctags emits the following tags:</p> 
<pre>$ ctags --options=linux/kthread-v1.ctags  -o - vmscan.c
...
kswapd%d        vmscan.c        /^... = kthread_run(kswapd, pgdat, &quot;kswapd%d&quot;...$/;&quot;    K
...
</pre>
<p>Using the interval table, you can attach the name of the function where the kernel thread is defined.</p>
<p><b>kthread-v2.ctags</b>:</p> 
<pre>--kinddef-C=K,kernelThread,the name of kernel thread in Linux kernel
--regex-C=/kthread_run\([^&quot;]+&quot;([^&quot;]+)&quot;/\1/K/{postrun}{scope=intervaltab}
</pre>
<p>With <b>kthread-v2.ctags</b>, ctags emits the following tags:</p> 
<pre>$ ctags --options=linux/kthread-v2.ctags  -o - vmscan.c
...
kswapd%d        vmscan.c        /^... = kthread_run(kswapd, pgdat, &quot;kswapd%d&quot;...$/;&quot;    K       function:kswapd_run
...
</pre>
<p>With the new .ctags file, <b>function:kswapd_run</b> is attach to the tag entry as its scope field.</p> <h2>SEE ALSO</h2>
<p>The official Universal Ctags web site at:</p>
<p>&lt;https://ctags.io/&gt;</p>
<p>ctags(1), tags(5), <a href="/docs/linux/man/3-regex/">regex</a>(3), <a href="/docs/linux/man/7-regex/">regex</a>(7), <a href="/docs/linux/man/1-egrep/">egrep</a>(1), <a href="/docs/linux/man/3-pcre2syntax/">pcre2syntax</a>(3)</p> <h2>AUTHOR</h2>
<p>Universal Ctags project &lt;https://ctags.io/&gt; (This man page partially derived from <a href="/docs/linux/man/1-ctags/">ctags</a>(1) of Executable-ctags)</p>
<p>Darren Hiebert &lt;&lt;dhiebert@users.sourceforge.net&gt;&gt; &lt;http://DarrenHiebert.com/&gt;</p>
