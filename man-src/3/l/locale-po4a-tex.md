---
title: "Locale::Po4a::TeX(3)"
name: "locale-po4a-tex"
section: "3"
letter: "l"
url: "/docs/linux/man/3-locale-po4a-tex/"
description: "Locale::Po4a::TeX – convert TeX documents and derivatives from/to PO files"
---

<p>Locale::Po4a::TeX – convert TeX documents and derivatives from/to PO files</p> <h2>DESCRIPTION</h2>
<p>The po4a (PO for anything) project goal is to ease translations (and more interestingly, the maintenance of translations) using gettext tools on areas where they were not expected like documentation.</p>
<p>Locale::Po4a::TeX is a module to help the translation of TeX documents into other [human] languages. It can also be used as a base to build modules for TeX-based documents.</p>
<p>Users should probably use the LaTeX module, which inherits from the TeX module and contains the definitions of common LaTeX commands.</p> <h2>TRANSLATING WITH PO4A::TEX</h2>
<p>This module can be used directly to handle generic TeX documents. This will split your document in smaller blocks (paragraphs, verbatim blocks, or even smaller like titles or indexes).</p>
<p>There are some options (described in the next section) that can customize this behavior. If this doesn't fit to your document format you're encouraged to write your own derivative module from this, to describe your format's details. See the section <b>WRITING DERIVATE MODULES</b> below, for the process description.</p>
<p>This module can also be customized by lines starting with &quot;% po4a:&quot; in the TeX file. This process is described in the <b>INLINE CUSTOMIZATION</b> section.</p> <h2>OPTIONS ACCEPTED BY THIS MODULE</h2>
<p>These are this module's particular options:</p>
<dl> 
<dt><b>debug</b></dt> 
<dd>Activate debugging for some internal mechanisms of this module. Use the source to see which parts can be debugged.</dd> 
<dt><b>no_wrap</b></dt> 
<dd>Comma-separated list of environments which should not be re-wrapped. <p>Note that there is a difference between verbatim and no_wrap environments. There is no command and comments analysis in verbatim blocks.</p> <p>If this environment was not already registered, po4a will consider that this environment does not take any parameters.</p> </dd> 
<dt><b>exclude_include</b></dt> 
<dd>Colon-separated list of files that should not be included by \input and \include.</dd> 
<dt><b>definitions</b></dt> 
<dd>The name of a file containing definitions for po4a, as defined in the <b>INLINE CUSTOMIZATION</b> section. You can use this option if it is not possible to put the definitions in the document being translated.</dd> 
<dt><b>verbatim</b></dt> 
<dd>Comma-separated list of environments which should be taken as verbatim. <p>If this environment was not already registered, po4a will consider that this environment does not take any parameters.</p> </dd>
</dl>
<p>Use these options to override the default behavior of the defined commands.</p> <h2>INLINE CUSTOMIZATION</h2>
<p>The TeX module can be customized with lines starting by <b>% po4a:</b>. These lines are interpreted as commands to the parser. The following commands are recognized:</p>
<dl> 
<dt><b>% po4a: command</b> <i>command1</i> <b>alias</b> <i>command2</i></dt> 
<dd>Indicates that the arguments of the <i>command1</i> command should be treated as the arguments of the <i>command2</i> command.</dd> 
<dt><b>% po4a: command</b> <i>command1</i> <i>parameters</i></dt> 
<dd>This describes in detail the parameters of the <i>command1</i> command. This information will be used to check the number of arguments and their types. <p>You can precede the <i>command1</i> command by</p> </dd>
</dl> <dl> 
<dt>an asterisk (<b>*</b>)</dt> 
<dd>po4a will extract this command from paragraphs (if it is located at the beginning or the end of a paragraph). The translators will then have to translate the parameters that are marked as translatable.</dd> 
<dt>a plus (<b>+</b>)</dt> 
<dd>As for an asterisk, the command will be extracted if it appear at an extremity of a block, but the parameters won't be translated separately. The translator will have to translate the command concatenated to all its parameters. This keeps more context, and is useful for commands with small words in parameter, which can have multiple meanings (and translations). <p>Note: In this case you don't have to specify which parameters are translatable, but po4a must know the type and number of parameters.</p> </dd> 
<dt>a minus (<b>-</b>)</dt> 
<dd>In this case, the command won't be extracted from any block. But if it appears alone on a block, then only the parameters marked as translatable will be presented to the translator. This is useful for font commands. These commands should generally not be separated from their paragraph (to keep the context), but there is no reason to annoy the translator with them if a whole string is enclosed in such a command.</dd>
</dl> <p>The <i>parameters</i> argument is a set of [] (to indicate an optional argument) or {} (to indicate a mandatory argument). You can place an underscore (_) between these brackets to indicate that the parameter must be translated. For example: <br/> % po4a: command *chapter [_]{_}</p>
<p>This indicates that the chapter command has two parameters: an optional (short title) and a mandatory one, which must both be translated. If you want to specify that the href command has two mandatory parameters, that you don't want to translate the URL (first parameter), and that you don't want this command to be separated from its paragraph (which allow the translator to move the link in the sentence), you can use: <br/> % po4a: command -href {}{_}</p>
<p>In this case, the information indicating which arguments must be translated is only used if a paragraph is only composed of this href command.</p> <dl> 
<dt><b>% po4a: environment</b> <i>env</i> <i>parameters</i></dt> 
<dd>This defines the parameters accepted by the <i>env</i> environment and specifies the ones to be translated. This information is later used to check the number of arguments of the \begin command. The syntax of the <i>parameters</i> argument is the same as described for the others commands. The first parameter of the \begin command is the name of the environment. This parameter must not be specified in the list of parameters. Here are some examples: <br/> % po4a: environment multicols {} <br/> % po4a: environment equation <p>As for the commands, <i>env</i> can be preceded by a plus (+) to indicate that the \begin command must be translated with all its arguments.</p> </dd> 
<dt><b>% po4a: separator</b> <i>env</i> <b>&quot;</b><i>regex</i><b>&quot;</b></dt> 
<dd>Indicates that an environment should be split according to the given regular expression. <p>The regular expression is delimited by quotes. It should not create any back-reference. You should use (?:) if you need a group. It may also need some escapes.</p> <p>For example, the LaTeX module uses the &quot;(?:&amp;|\\\\)&quot; regular expression to translate separately each cell of a table (lines are separated by '\\' and cells by '&amp;').</p> <p>The notion of environment is expanded to the type displayed in the PO file. This can be used to split on &quot;\\\\&quot; in the first mandatory argument of the title command. In this case, the environment is title{#1}.</p> </dd> 
<dt><b>% po4a: verbatim environment</b> <i>env</i></dt> 
<dd>Indicate that <i>env</i> is a verbatim environment. Comments and commands will be ignored in this environment. <p>If this environment was not already registered, po4a will consider that this environment does not take any parameters.</p> </dd>
</dl> <h2>WRITING DERIVATE MODULES</h2>
<dl> 
<dt><b>pre_trans</b></dt> 
 
<dt><b>post_trans</b></dt> 
 
<dt><b>add_comment</b></dt> 
<dd>Add a string as a comment to be added around the next translated element. This is mostly useful to the texinfo module, as comments are automatically handled in TeX.</dd> 
<dt><b>translate</b></dt> 
<dd>Wrapper around Transtractor's translate, with pre- and post-processing filters. <p>Comments of a paragraph are inserted as a PO comment for the first translated string of this paragraph.</p> </dd> 
<dt><b>get_leading_command</b>($buffer)</dt> 
<dd>This function returns:</dd>
</dl> <dl> 
<dt>A command name</dt> 
<dd>If no command is found at the beginning of the given buffer, this string will be empty. Only commands that can be separated are considered. The %separated_command hash contains the list of these commands.</dd> 
<dt>A variant</dt> 
<dd>This indicates if a variant is used. For example, an asterisk (*) can be added at the end of sections command to specify that they should not be numbered. In this case, this field will contain &quot;*&quot;. If there is no variant, the field is an empty string.</dd> 
<dt>An array of tuples (type of argument, argument)</dt> 
<dd>The type of argument can be either '{' (for mandatory arguments) or '[' (for optional arguments).</dd> 
<dt>The remaining buffer</dt> 
<dd>The rest of the buffer after the removal of this leading command and its arguments. If no command is found, the original buffer is not touched and returned in this field.</dd>
</dl> 
<dl> 
<dt><b>get_trailing_command</b>($buffer)</dt> 
<dd>The same as <b>get_leading_command</b>, but for commands at the end of a buffer.</dd> 
<dt><b>translate_buffer</b></dt> 
<dd>Recursively translate a buffer by separating leading and trailing commands (those which should be translated separately) from the buffer. <p>If a function is defined in %translate_buffer_env for the current environment, this function will be used to translate the buffer instead of <b>translate_buffer()</b>.</p> </dd> 
<dt><b>read</b></dt> 
<dd>Overloads Transtractor's <b>read()</b>.</dd> 
<dt><b>read_file</b></dt> 
<dd>Recursively read a file, appending included files which are not listed in the @exclude_include array. Included files are searched using the <b>kpsewhich</b> command from the Kpathsea library. <p>Except from the file inclusion part, it is a cut and paste from Transtractor's read.</p> </dd> 
<dt><b>parse_definition_file</b></dt> 
<dd>Subroutine for parsing a file with po4a directives (definitions for new commands).</dd> 
<dt><b>parse_definition_line</b></dt> 
<dd>Parse a definition line of the form &quot;% po4a: &quot;. <p>See the <b>INLINE CUSTOMIZATION</b> section for more details.</p> </dd> 
<dt><b>is_closed</b></dt> 
 
<dt><b>parse</b></dt> 
 
<dt><b>docheader</b></dt> 

</dl> <h2>INTERNAL FUNCTIONS used to write derivative parsers</h2>
<p>Command and environment functions take the following arguments (in addition to the $self object):</p>
<dl> 
<dt>A command name</dt> 
 
<dt>A variant</dt> 
 
<dt>An array of (type, argument) tuples</dt> 
 
<dt>The current environment</dt> 

</dl>
<p>The first 3 arguments are extracted by get_leading_command or get_trailing_command.</p>
<p>Command and environment functions return the translation of the command with its arguments and a new environment.</p>
<p>Environment functions are called when a \begin command is found. They are called with the \begin command and its arguments.</p>
<p>The TeX module only proposes one command function and one environment function: generic_command and generic_environment.</p>
<p>generic_command uses the information specified by register_generic_command or by adding definition to the TeX file: <br/> % po4a: command <i>command1</i> <i>parameters</i></p>
<p>generic_environment uses the information specified by register_generic_environment or by adding definition to the TeX file: <br/> % po4a: environment <i>env</i> <i>parameters</i></p>
<p>Both functions will only translate the parameters that were specified as translatable (with a '_'). generic_environment will append the name of the environment to the environment stack and generic_command will append the name of the command followed by an identifier of the parameter (like {#7} or [#2]).</p> <h2>STATUS OF THIS MODULE</h2>
<p>This module needs more tests.</p>
<p>It was tested on a book and with the Python documentation.</p> <h2>TODO LIST</h2>
<dl> 
<dt>Automatic detection of new commands</dt> 
<dd>The TeX module could parse the newcommand arguments and try to guess the number of arguments, their type and whether or not they should be translated.</dd> 
<dt>Translation of the environment separator</dt> 
<dd>When \item is used as an environment separator, the item argument is attached to the following string.</dd> 
<dt>Some commands should be added to the environment stack</dt> 
<dd>These commands should be specified by couples. This can be used to specify commands beginning or ending a verbatim environment.</dd> 
<dt>Others</dt> 
<dd>Various other points are tagged TODO in the source.</dd>
</dl> <h2>KNOWN BUGS</h2>
<p>Various points are tagged FIXME in the source.</p> <h2>SEE ALSO</h2>
<p><b>Locale::Po4a::LaTeX</b>(3pm), <b>Locale::Po4a::TransTractor</b>(3pm), <b><a href="/docs/linux/man/7-po4a/">po4a</a></b>(7)</p> <h2>AUTHORS</h2>
<pre> Nicolas François &lt;nicolas.francois@centraliens.net&gt;
</pre> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright © 2004, 2005 Nicolas FRANÇOIS &lt;nicolas.francois@centraliens.net&gt;.</p>
<p>This program is free software; you may redistribute it and/or modify it under the terms of GPL v2.0 or later (see the COPYING file).</p>
