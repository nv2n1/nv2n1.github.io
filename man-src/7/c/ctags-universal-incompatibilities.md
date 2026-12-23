---
title: "ctags-universal-incompatibilities(7)"
name: "ctags-universal-incompatibilities"
section: "7"
letter: "c"
url: "/docs/linux/man/7-ctags-universal-incompatibilities/"
description: "ctags-incompatibilities – Incompatibilities between Universal Ctags and Exuberant Ctags"
---

<p>ctags-incompatibilities - Incompatibilities between Universal Ctags and Exuberant Ctags</p> <h2>SYNOPSIS</h2>
<pre><code>ctags [options] [file(s)]
etags [options] [file(s)]</code></pre><h2>DESCRIPTION</h2>
<p>This page describes major incompatible changes introduced to Universal Ctags forked from Exuberant Ctags.</p> <h3>Option files loading at starting up time (preload files)</h3>
<p>Universal Ctags doesn't load <b>~/.ctags</b> at starting up time. File paths for preload files are changed. See &quot;FILES&quot; section of <a href="/docs/linux/man/1-ctags/">ctags</a>(1).</p> <h3>Environment variables for arranging command lines</h3>
<p>Universal Ctags doesn't read <b>CTAGS</b> and/or <b>ETAGS</b> environment variables.</p> <h3>Behavior when <b>--excmd=mixed</b> is given</h3>
<p>Exuberant Ctags uses line numbers as addresses for C preprocessor macro definition tags. Universal Ctags uses patterns for the tags.</p> <h3>Incompatibilities in command line interface</h3> <h3>Ordering in a command line</h3>
<p>The command line format of Universal Ctags is &quot;<b>ctags [options]</b> <b>[source_file(s)]</b>&quot; following the standard POSIX convention.</p>
<p>Exuberant Ctags accepts a option following a source file.</p> 
<pre>$ ctags -o - foo.c --list-kinds=Sh
f  functions
</pre>
<p>Universal Ctags warns and ignores the option <b>--list-kinds=Sh</b> as follows.</p> 
<pre>$ ctags -o - foo.c --list-kinds=Sh
ctags: Warning: cannot open input file &quot;--list-kinds=Sh&quot; : No such file or directory
a       foo.c   /^void a () {}$/;&quot;      f       typeref:typename:void
b       foo.c   /^void b () {}$/;&quot;      f       typeref:typename:void
</pre>
<h3>The order of application of patterns and extensions in <b>--langmap</b></h3>
<p>When applying mappings for a name of given source file, Exuberant Ctags tests file name patterns <i>AFTER</i> file extensions (<i>e-map-order</i>). Universal Ctags does this differently; it tests file name patterns <i>BEFORE</i> file extensions (<i>u-map-order</i>).</p>
<p>This incompatible change is introduced to deal with the following situation:</p> <ul> <li><b>build.xml</b> as a source file,</li> <li>The Ant parser declares it handles a file name pattern <b>build.xml</b>, and</li> <li>The XML parser declares it handles a file extension <b>.xml</b>.</li>
</ul>
<p>Which parser should be used for parsing <b>build.xml</b>? The assumption of Universal Ctags is the user may want to use the Ant parser; the file name pattern it declares is more specific than the file extension that the XML parser declares. However, e-map-order chooses the XML parser.</p>
<p>So Universal Ctags uses the u-map-order even though it introduces an incompatibility.</p>
<p><b>--list-map-extensions=&lt;language&gt;</b> and <b>--list-map-patterns=&lt;language&gt;</b> options are helpful to verify and the file extensions and the file name patterns of given <i>&lt;language&gt;</i>.</p> <h3>Remove <b>--file-tags</b> and <b>--file-scope</b> options</h3>
<p>Even in Exuberant Ctags, <b>--file-tags</b> is not documented in its man page. Instead of specifying <b>--file-tags</b> or <b>--file-tags=yes</b>, use <b>--extras=+f</b> or <b>--extras=+{inputFile}</b>.</p>
<p>Instead of specifying <b>--file-tags=no</b>, use <b>--extras=-f</b> or <b>--extras=-{inputFile}</b>.</p>
<p>Universal Ctags introduces <b>F/fileScope</b> extra as the replacement for <b>--file-scope</b> option.</p>
<p>Instead of specifying <b>--file-tags</b> or <b>--file-tags=yes</b>, use <b>--extras=+F</b> or <b>--extras=+{fileScope}</b>.</p>
<p>Instead of specifying <b>--file-tags=no</b>, use <b>--extras=-F</b> or <b>--extras=-{fileScope}</b>.</p> <h3>Incompatibilities in language and kind definitions</h3> <h3>Language name defined with <b>--langdef=name</b> option</h3>
<p>The characters you can use are more restricted than Exuberant Ctags. For more details, see the description of <b>--langdef=name</b> in ctags-optlib(7).</p> <h3>Obsoleting <b>--&lt;LANG&gt;-kinds</b> option</h3>
<p>Some options have <i>&lt;LANG&gt;</i> as parameterized parts in their name like <b>--foo-&lt;LANG&gt;=...</b> or <b>--&lt;LANG&gt;-foo=...</b>. The most of all such options in Exuberant Ctags have the former form, <b>--foo-&lt;LANG&gt;=...</b>. The exception is <b>--&lt;LANG&gt;-kinds</b>.</p>
<p>Universal Ctags uses the former form for all <i>&lt;LANG&gt;</i> parameterized option. Use <b>--kinds-&lt;LANG&gt;</b> instead of <b>--&lt;LANG&gt;-kinds</b> in Universal Ctags. <b>--&lt;LANG&gt;-kinds</b> still works but it will be removed in the future.</p>
<p>The former form may be friendly to shell completion engines.</p> <h3>Disallowing to define a kind with <b>file</b> as name</h3>
<p>The kind name <b>file</b> is reserved. Using it as part of kind spec in <b>--regex-&lt;LANG&gt;</b> option is now disallowed.</p> <h3>Disallowing to define a kind with '<b>F</b>' as letter</h3>
<p>The kind letter '<b>F</b>' is reserved. Using it as part of a kind spec in <b>--regex-&lt;LANG&gt;</b> option is now disallowed.</p> <h3>Disallowing to use other than alphabetical character as kind letter</h3>
<p>Exuberant Ctags accepts a character other than alphabetical character as kind letter in <b>--regex-&lt;LANG&gt;=...</b> option. Universal Ctags accepts only an alphabetical character.</p> <h3>Acceptable characters as parts of a kind name</h3>
<p>Exuberant Ctags accepts any character as a part of a kind name defined with <b>--regex-&lt;LANG&gt;=/regex/replacement/kind-spec/</b>.</p>
<p>Universal Ctags accepts only an alphabetical character as the initial letter of a kind name. Universal Ctags accepts only an alphabetical character or numerical character as the rest letters.</p>
<p>An example:</p> 
<pre>--regex-Foo=/abstract +class +([a-z]+)/\1/a,abstract class/i
</pre>
<p>Universal Ctags rejects this because the kind name, <b>abstract class</b>, includes a whitespace character.</p>
<p>This requirement is for making the output of Universal Ctags follow the tags file format.</p> <h3>A combination of a kind letter and a kind name</h3>
<p>In Universal Ctags, the combination of a kind letter and a kind name must be unique in a language.</p>
<p>You cannot define more than one kind reusing a kind letter with different kind names. You cannot define more than one kind reusing a kind name with different kind letters.</p>
<p>An example:</p> 
<pre>--regex-Foo=/abstract +class +([a-z]+)/\1/a,abstractClass/i
--regex-Foo=/attribute +([a-z]+)/\1/a,attribute/i
</pre>
<p>Universal Ctags rejects this because the kind letter, '<b>a</b>', used twice for defining a kind <b>abstractClass</b> and <b>attribute</b>.</p> <h3>Incompatibilities in tags file format</h3> <h3>Using numerical character in the name part of tag tagfield</h3>
<p>The version 2 tags file format, the default output format of Exuberant Ctags, accepts only alphabetical characters in the name part of tag tagfield.</p>
<p>Universal Ctags introduces an exception to this specification; it may use numerical characters in addition to alphabetical characters as the letters other than initial letter of the name part.</p>
<p>The kinds <b>heading1</b>, <b>heading2</b>, and <b>heading3</b> in the HTML parser are the examples.</p> <h3>Truncating the pattern for long input lines</h3>
<p>To prevent generating overly large tags files, a pattern field is truncated, by default, when its size exceeds 96 bytes. A different limit can be specified with <b>--pattern-length-limit=N</b>. Specifying 0 as <i>N</i> results no truncation as Exuberant Ctags does not.</p> <h3>Kind letters and names</h3>
<p>A kind letter '<b>F</b>' and a kind name <b>file</b> are reserved in the main part. A parser cannot have a kind conflicting with these reserved ones. Some incompatible changes are introduced to follow the above rule.</p> <ul> <li>Cobol's <b>file</b> kind is renamed to <b>fileDesc</b> because the kind name <b>file</b> is reserved.</li> <li>Ruby's '<b>F</b>' (singletonMethod) is changed to '<b>S</b>'.</li> <li>SQL's '<b>F</b>' (field) is changed to '<b>E</b>'.</li>
</ul><h2>SEE ALSO</h2>
<p>ctags(1), ctags-optlib(7), and tags(5).</p>
