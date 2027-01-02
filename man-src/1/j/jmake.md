---
title: "jmake(1)"
name: "jmake"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jmake/"
description: "jmake – a generic makefile builder"
---

<p>jmake – a generic makefile builder</p> <h2>SYNOPSIS</h2>
<pre><code>jmake [ cpp options ]</code></pre><h2>DESCRIPTION</h2>
<p><i>Jmake</i> builds a makefile out of a rather high level description held in a <i>Jmakefile</i> file. The generated file is a <i>Makefile.SH</i> rather than a simple makefile, which means it is ready to be used in conjonction with <i>metaconfig.</i> In particular, parameters such as &quot;where to install executables&quot; will be automatically determined by <i>Configure</i> and only the needed parameters will be taken into account.</p>
<p>To use <i>jmake</i> you have to write a <i>Jmakefile</i> first, which describes the way things are to be built. Your <i>Jmakefile</i> will be included inside a generic template through the C pre-processor. This means you may use the usual C /**/ comments, but not the shell # comments. The C comments will not appear in the generated <i>Makefile.SH</i> but lines starting with ;# will finally appear as shell comments. If you have to write the string /* in the generated <i>Makefile.SH</i> then you have to escape it (otherwise <i>jmake</i> will think of it as the start of a C comment). Simply put a # in front of the *, as in /#*.</p>
<p>You have a set of macros at your disposal, and all these macros are listed in the Index file, along with the piece of code they will expand to. Usually, a <i>Jmakefile</i> is fairly small and thus easier to maintain than a huge <i>Makefile.</i> Some internal powerful commands allow you to write portable makefiles easily, without having to spend many efforts, because someone else already did the job for you :-).</p>
<p>When you want to generate your makefile, you usually do not run <i>jmake</i> but use the <i>jmkmf</i> script which is a wrapper and will invoke <i>jmake</i> with the correct options.</p>
<p>All the knowledge of <i>jmake</i> is held in two files: the template <i>Jmake.tmpl</i> and the macro definition file <i>Jmake.rules.</i> The first file includes the second, along with the <i>Jmakefile.</i> It is sometimes necessary to know how things works to be able to correctly use all the features provided. For instance, you may have to write your own rules for a specific project. Although you cannot overwrite the predefined rules, you can extent the <i>Jmake.rules</i> file or simply add your macros in your <i>Jmakefile.</i> You may also use <i>#include</i> statements when you want to share these macros and do not want to duplicate the code.</p>
<p>The syntax in Jmake.rules is not elegant at all, but:</p>

<dl> 
<dt>-</dt> 
<dd>It is easy to parse (like sendmail.cf or troff files).</dd> 
<dt>-</dt> 
<dd>The rules are not supposed to change very often.</dd> 
<dt>-</dt> 
<dd>It is simple enough to be mastered in five minutes. :-) <p>Here is a small description:</p>  </dd> 
<dt>1)</dt> 
<dd>To deal with various <i>cpp</i> implementations:  </dd>
</dl> <ul> <li>Final @!\ means: end of line, next line starts at the left margin.</li> <li>Final @@\ means: end of line, next line is to be indented by one tab.  </li>
</ul>
<p>There should always be one of @!\ or @@\ at the end of each line. The only exception is for macros that are to be used as part of a rule body (e.g. <i>RemoveTargetProgram</i>). In that case, the first line (which holds the <i>#define</i>) should end with a single backslash.</p> 
<dl> 
<dt>2)</dt> 
<dd>Symbol definitions:  </dd>
</dl> <ul> <li>&gt;SYMBOL: defines the symbol.</li> <li>?SYMBOL:&lt;text&gt;: keeps &lt;text&gt; iff SYMBOL is defined.</li> <li>%SYMBOL:&lt;text&gt;: keeps &lt;text&gt; iff SYMBOL is not defined.  </li>
</ul>
<p>The ?SYM can be nested (logical AND), as in:</p>
<p> <br/> ?SYMBOL:%TOKEN:text <br/>
</p>
<p>which will keep text if SYMBOL is defined and TOKEN undefined. To implement a logical OR, see below.</p> 
<dl> 
<dt>3)</dt> 
<dd>Makefile target tests:  </dd>
</dl> <ul> <li>?<i>target</i>?:&lt;text&gt;: keeps &lt;test&gt; iff <i>target</i> is defined.</li> <li>%<i>target</i>%:&lt;text&gt;: keeps &lt;test&gt; iff <i>target</i> is not defined. <p>A makefile <i>target</i> is defined as a standalone target, for instance the <b>depend.local</b> target, which would be defined as:</p>  <pre>depend.local:

    </pre> Also note that it is only valid for targets defined <i>so far</i> in the generated makefile. It is not a predicate that can be used to test for targets that will eventually be defined later on in the generation.</li>
</ul> 
<dl> 
<dt>4)</dt> 
<dd>Commands:  </dd>
</dl>
<p>Commands can be passed to <i>jmake</i>. They start with a leading '|'. Available commands are:</p>
<ul> <li>|suffix &lt;sx&gt;: adds &lt;sx&gt; to the .SUFFIXES: list in the makefile.  </li> <li>|rule:&lt;text&gt;: adds &lt;text&gt; to the building rule section.  </li> <li>|rule: &lt;text&gt;: same as before, with a leading tab.  </li> <li>|skip: skips text until a line starting with '-skip' is found.  </li> <li>|subst: begins section where lines will be subject to variable substitution, until '-subst' is found. This means that when the Makefile.SH is run, all instances of $var within the <i>subst</i> section will be substituted by the shell.  </li> <li>|shell: emits section until matching '-shell' as-is in the generated Makefile.SH. This can be useful to prepare <i>|case</i> sections. It is not allowed to nest <i>shell</i> sections.  </li> <li>|case: this command must be followed by a shell variable name (without its leading '$' sign) and a case-style pattern, for instance the string &quot;var in f*&quot;. It will generate the corresponding &quot;case&quot; test in the Makefile.SH on the &quot;$var&quot; value and only if this test is true will the section until the matching '-case' be generated in the Makefile when Makefile.SH is run. It is possible to nest <i>case</i> sections freely.  </li> <li>|expand &lt;pattern&gt;: expand lines until '-expand' with &lt;pattern&gt;. A complete example is shown below.  </li> <li>|once &lt;symbol&gt;: text up to '-once' appears only the first time.  </li>
</ul>
<p>The '|' commands cannot be nested, unless otherwise noted. In particular, due to the simple implementation of <i>|skip</i>, it is impossible to put <i>|skip</i> inside a skipped part. However, a <i>|once</i> section may have <i>|skip</i> sections. It is allowed to nest <i>|case</i> sections at will.</p>

<p>Here is a way to implement a logical OR:</p>

<pre>/* Implements SYMBOL or not TOKEN */
?SYMBOL:text		/* Keeps text if SYMBOL */
%SYMBOL:|skip
	%TOKEN:text		/* Keeps text if not TOKEN */
-skip</pre><p>Actually, this is ugly, because the text has to appear twice. Fortunately, I did not use that construct. :-)</p>
<p>Indeed, as you have surely already guessed, the best way to implement a logical OR is to use De Morgan's Law:</p>

<pre>not (p or q) &lt;=&gt; not p and not q
/* Implements SYMBOL or not TOKEN (attempt #2) */
%SYMBOL:?TOKEN:|skip
text					/* If SYMBOL or not TOKEN */
-skip

</pre><p>Who said they didn't care about logic? ;-)</p>
<p>Expansion is done with the <i>expand</i> command. It has been provided to avoid some cumbersome writings in makefiles when you have to repeat some silly lines that only differ in file names, for instance. Let's look at an example first:</p>

<pre>|expand a!foo bar! b!yes no!
!a::
	echo !a, !b
-expand</pre>
<p>Then two rules will be printed, and the values of (a,b) for the first will be (foo, yes), for the second (bar, no). Substitution is controled by the '!' character. If the word to be substituted is part of another one, detach with the ^^ construct as in: !b^^c. It is possible to use Makefile macros in the &lt;pattern&gt;, and they will be expanded by jmake. If this is not what you want, escape the first '$' sign (this is a Makefile escape, i.e. you must double the '$', not precede it with a backslash). A // stands for the null substitution value.</p>
<p>The ^^^ construct behaves like ^^, i.e. it is stripped out, but it also removes any following white space after the ^^^. If you prepend something to a macro argument, and that macro argument was written with spaces before it, then this will let you concatenate something right before that argument's final value.</p>

<p>Here is another example which shows how the macro Expand can be used. It is defined in <i>Jmake.rules</i> as:</p>

<pre>#define Expand(rule, pattern) @!\
|expand pattern @!\
rule @!\
-expand

</pre><p>So we can write in the <i>Jmakefile</i>:</p>
<pre>|skip
A = foo bar
-skip
#define Rule @!\
$(DIR)/!a^^.o: !a^^.o @@\
	$(CC) -c !a^^.c @@\
	$(MV) !a^^.o $(DIR)
Expand(Rule, a!$(A)!)

</pre><p>which will generate in <i>Makefile.SH</i>:</p>
<pre>$(DIR)/foo.o: foo.o
	$(CC) -c foo.c
	$(MV) foo.o $(DIR)
$(DIR)/bar.o: bar.o
	$(CC) -c bar.c
	$(MV) bar.o $$(DIR)

</pre>

<p>The 'A' declaration has been surrounded by <i>skip</i>, so that it does not appear in the generated Makefile.SH, but it will be taken into account by <i>jmake</i> for the substitution in the pattern.</p>

<p>The number of expansions is determined by the number of possible values for the <b>first</b> parameter. If other parameters have less substitution values, they will get void ones.</p>

<p>It is possible to add a regular expression at the end of '-expand'. This regular expression will be removed from the final set of expansion at the end of each line. It is also possible to do substitutions in the expanded item, by using the syntax (if 'f' is the expanded variable) !f:<i>&lt;p&gt;</i>=<i>&lt;q&gt;</i> where <i>&lt;p&gt;</i> and <i>&lt;q&gt;</i> are two regular expressions (without spaces). The pattern <i>&lt;p&gt;</i> will be replaced by the pattern <i>&lt;q&gt;</i> (only the first occurrence will be replaced).</p>

<p>Finally, you may refer in the expanded section to variables whose value is computed via another expansion, which makes it easy to define generic <i>Jmakefiles</i>.</p>
<p>Example:</p>

<pre>SRC = foo.c bar.c
OBJ = \
|expand f!$(SRC)!
	!f:\.c=\.o \
-expand \\
INC = \
|expand f!$(OBJ)!
	!f:\.o=\.h \
-expand \\</pre><p>which will generate in <i>Makefile.SH</i>:</p>

<pre>SRC = foo.c bar.c
OBJ = \
	foo.o \
	bar.o
INC = \
	foo.h \
	bar.h
</pre>
<p>Do not forget to protect special characters in your regular expressions such as backslash, point, etc...</p>

<p>The <i>once</i> command is tagged with a name. The first time the name appears, the once construct is ignored and the text up to '-once' will be copied in the generated Makefile.SH. However, future occurrences of the same name will be ignored (<i>once</i> will behave like <i>skip</i>).</p>
<p>Example:</p>

<pre>|once this_is_a_name
&lt;text&gt;
-once

</pre>

<p>The <i>shell</i> command can be used to generate a shell fragment in the Makefile.SH. For instance, the following section in the Jmakefile:</p>

<pre>|shell
case &quot;$d_usegtk1&quot; in
define) glib=1; gtk=1;;
esac
-shell

</pre><p>will cause the generation of the enclosed fragment in the Makefile.SH to compute the values of the <i>glib</i> and <i>gtk</i> variables based on the configuration variable <i>d_usegtk1</i> set by running Configure.</p>
<p>In turn, this can be used in subsequent <i>case</i> sections to activate parts of the Makefile only when building for GTK1 using glib-1.x:</p>

<pre>|case glib in 1
display:
	echo &quot;Building for glib-1.x&quot;
-case

</pre><p>This section will generate something like this in the Makefile.SH:</p>
<pre>!NO!SUBS!
case &quot;$glib&quot; in
1)
	$spitshell &gt;&gt;Makefile &lt;&lt;'!NO!SUBS!'
display:
	echo &quot;Building for glib-1.x&quot;
!NO!SUBS!
	;;
esac
$spitshell &gt;&gt;Makefile &lt;&lt;'!NO!SUBS!'

</pre><p>And when running Makefile.SH, the &quot;display&quot; rule above will only appear when building for glib-1.x. The form of the final <i>Makefile</i> can therefore depend on the configuration options chosen when <i>Configure</i> was run.</p>

<dl> 
<dt>5)</dt> 
<dd>Initializations:  </dd>
</dl> <ul> <li>+&lt;line&gt;: Puts the whole line in the initialization section.</li> <li>++SYMBOL &lt;value&gt;: Adds &lt;value&gt; to the SYMBOL macro.</li>
</ul> 
<dl> 
<dt>6)</dt> 
<dd>User-defined variables: <p>The user may define CFLAGS, LDFLAGS or DPFLAGS as additional flags to be used in C compilation, linking phase or depend target. It is thus possible to add some extra flags such as -I or libraries for Makefiles in specific sub-directories.</p>  </dd>
</dl> <h2>AUTHOR</h2>
<p>Raphael Manfredi &lt;Raphael_Manfredi@pobox.com&gt;</p> <h2>FILES</h2>
<dl> 
<dt>Jmakefile</dt> 
<dd>High level description of Makefile.SH</dd> 
<dt>Jmake.rules</dt> 
<dd>File holding the macro definitions</dd> 
<dt>Jmake.tmpl</dt> 
<dd>Template used to mould Makefile.SH</dd>
</dl> <h2>BUGS</h2>
<p>On systems whose <i>cpp</i> reduces multiple tabs and spaces to a single space, <i>jmake</i> attempts to put back any necessary tabs (which <i>make</i> expects in front of rules) but does not properly formats the body of the rule itself.</p>
<p>There is a bootstraping problem when creating the first Makefile.SH, because you cannot run it through a shell until there is a decent Configure script, but you can't run <i>metaconfig</i> before there is a Makefile.SH or some needed symbols will not be defined.</p> <h2>SEE ALSO</h2>
<p>jmkmf(1), metaconfig(1).</p>
