---
title: "mk(1)"
name: "mk"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mk/"
description: "mk – maintain (make) related files"
---

<p>mk – maintain (make) related files</p> <h2>SYNOPSIS</h2>
<pre><code>mk [ -f mkfile ] ... [ option ... ] [ target ... ]</code></pre><h2>DESCRIPTION</h2>
<p><i>Mk</i> uses the dependency rules specified in <i>mkfile</i> to control the update (usually by compilation) of <i>targets</i> (usually files) from the source files upon which they depend. The <i>mkfile</i> (default contains a <i>rule</i> for each target that identifies the files and other targets upon which it depends and an <i><a href="/docs/linux/man/1-sh/">sh</a></i>(1) script, a <i>recipe</i>, to update the target. The script is run if the target does not exist or if it is older than any of the files it depends on. <i>Mkfile</i> may also contain <i>meta-rules</i> that define actions for updating implicit targets. If no <i>target</i> is specified, the target of the first rule (not meta-rule) in <i>mkfile</i> is updated.</p>
<p>The environment variable <b>$NPROC</b> determines how many targets may be updated simultaneously; Some operating systems, e.g., Plan 9, set <b>$NPROC</b> automatically to the number of CPUs on the current machine.</p>
<p>Options are:</p>
<dl> 
<dt><b>-a</b></dt> 
<dd>Assume all targets to be out of date. Thus, everything is updated.</dd> 
<dt><b>-d</b>[<b>egp</b>]</dt> 
<dd>Produce debugging output (<b>p</b> is for parsing, <b>g</b> for graph building, <b>e</b> for execution).</dd> 
<dt><b>-e</b></dt> 
<dd>Explain why each target is made.</dd> 
<dt><b>-i</b></dt> 
<dd>Force any missing intermediate targets to be made.</dd> 
<dt><b>-k</b></dt> 
<dd>Do as much work as possible in the face of errors.</dd> 
<dt><b>-n</b></dt> 
<dd>Print, but do not execute, the commands needed to update the targets.</dd> 
<dt><b>-s</b></dt> 
<dd>Make the command line arguments sequentially rather than in parallel.</dd> 
<dt><b>-t</b></dt> 
<dd>Touch (update the modified date of) file targets, without executing any recipes.</dd> 
<dt><b>-w</b><i>target1</i><b>,</b><i>target2,...</i></dt> 
<dd>Pretend the modify time for each <i>target</i> is the current time; useful in conjunction with <b>-n</b> to learn what updates would be triggered by modifying the <i>targets</i>.</dd>
</dl> <h3>The mkfile</h3>
<p>A <i>mkfile</i> consists of <i>assignments</i> (described under `Environment') and <i>rules</i>. A rule contains <i>targets</i> and a <i>tail</i>. A target is a literal string and is normally a file name. The tail contains zero or more <i>prerequisites</i> and an optional <i>recipe</i>, which is an <b>shell</b> script. Each line of the recipe must begin with white space. A rule takes the form</p>
<dl> 
 
<dd> <pre>target: prereq1 prereq2
        <i>recipe using</i> prereq1, prereq2 <i>to build</i> target
    </pre> </dd>
</dl>
<p>When the recipe is executed, the first character on every line is elided.</p>
<p>After the colon on the target line, a rule may specify <i>attributes</i>, described below.</p>
<p>A <i>meta-rule</i> has a target of the form <i>A</i><b>%</b><i>B</i> where <i>A</i> and <i>B</i> are (possibly empty) strings. A meta-rule acts as a rule for any potential target whose name matches <i>A</i><b>%</b><i>B</i> with <b>%</b> replaced by an arbitrary string, called the <i>stem</i>. In interpreting a meta-rule, the stem is substituted for all occurrences of <b>%</b> in the prerequisite names. In the recipe of a meta-rule, the environment variable <b>$stem</b> contains the string matched by the <b>%</b>. For example, a meta-rule to compile a C program using <i>9c</i>(1) might be:</p>
<dl> 
 
<dd> <pre>%:    %.c
        9c -c $stem.c
        9l -o $stem $stem.o
    </pre> </dd>
</dl>
<p>Meta-rules may contain an ampersand <b>&amp;</b> rather than a percent sign <b>%</b>. A <b>%</b> matches a maximal length string of any characters; an <b>&amp;</b> matches a maximal length string of any characters except period or slash.</p>
<p>The text of the <i>mkfile</i> is processed as follows. Lines beginning with <b>&lt;</b> followed by a file name are replaced by the contents of the named file. Lines beginning with <b>&lt;|</b> followed by a file name are replaced by the output of the execution of the named file. Blank lines and comments, which run from unquoted <b>#</b> characters to the following newline, are deleted. The character sequence backslash-newline is deleted, so long lines in <i>mkfile</i> may be folded. Non-recipe lines are processed by substituting for <b>`{</b><i>command</i><b>}</b> the output of the <i>command</i> when run by <i>sh</i>. References to variables are replaced by the variables' values. Special characters may be quoted using single quotes <b>''</b> as in <i><a href="/docs/linux/man/1-sh/">sh</a></i>(1).</p>
<p>Assignments and rules are distinguished by the first unquoted occurrence of <b>:</b> (rule) or <b>=</b> (assignment).</p>
<p>A later rule may modify or override an existing rule under the following conditions:</p>
<dl> 
<dt>-</dt> 
<dd>If the targets of the rules exactly match and one rule contains only a prerequisite clause and no recipe, the clause is added to the prerequisites of the other rule. If either or both targets are virtual, the recipe is always executed.</dd> 
<dt>-</dt> 
<dd>If the targets of the rules match exactly and the prerequisites do not match and both rules contain recipes, <i>mk</i> reports an ``ambiguous recipe'' error.</dd> 
<dt>-</dt> 
<dd>If the target and prerequisites of both rules match exactly, the second rule overrides the first.</dd>
</dl> <h3>Environment</h3>
<p>Rules may make use of shell environment variables. A legal reference of the form <b>$OBJ</b> or <b>${name}</b> is expanded as in <i><a href="/docs/linux/man/1-sh/">sh</a></i>(1). A reference of the form <b>${name:</b><i>A</i><b>%</b><i>B</i><b>=</b><i>C%<i>D}</i>,</i> where <i>A, B, C, D</i> are (possibly empty) strings, has the value formed by expanding <b>$name</b> and substituting <i>C</i> for <i>A</i> and <i>D</i> for <i>B</i> in each word in <b>$name</b> that matches pattern <i>A</i><b>%</b><i>B.</i></p>
<p>Variables can be set by assignments of the form <i> <br/> var=[<i>attr=</i>]<i>value</i></i> <br/> Blanks in the <i>value</i> break it into words. Such variables are exported to the environment of recipes as they are executed, unless <b>U</b>, the only legal attribute <i>attr</i>, is present. The initial value of a variable is taken from (in increasing order of precedence) the default values below, <i>mk's</i> environment, the <i>mkfiles</i>, and any command line assignment as an argument to <i>mk</i>. A variable assignment argument overrides the first (but not any subsequent) assignment to that variable.</p>
<p>The variable <b>MKFLAGS</b> contains all the option arguments (arguments starting with or containing and <b>MKARGS</b> contains all the targets in the call to <i>mk</i>.</p>
<p>The variable <b>MKSHELL</b> contains the shell command line <i>mk</i> uses to run recipes. If the first word of the command ends in <b>rc</b> or <b>rcsh</b>, <i>mk</i> uses <i><a href="/docs/linux/man/1-rc/">rc</a></i>(1)'s quoting rules; otherwise it uses <i><a href="/docs/linux/man/1-sh/">sh</a></i>(1)'s. The <b>MKSHELL</b> variable is consulted when the mkfile is read, not when it is executed, so that different shells can be used within a single mkfile:</p>
<dl> 
 
<dd> <pre>MKSHELL=$PLAN9/bin/rc
use-rc:V:
	for(i in a b c) echo $i
MKSHELL=sh
use-sh:V:
	for i in a b c; do echo $i; done
    </pre> </dd>
</dl>
<p>Mkfiles included via <b>&lt;</b> or <b>&lt;|</b> (<i>q.v.</i>) see their own private copy of <b>MKSHELL</b>, which always starts set to <b>sh .</b></p>
<p>Dynamic information may be included in the mkfile by using a line of the form</p>
<dl> 
 
<dd>&lt;|<i>command</i> <i>args</i></dd>
</dl>
<p>This runs the command <i>command</i> with the given arguments <i>args</i> and pipes its standard output to <i>mk</i> to be included as part of the mkfile. For instance, the Inferno kernels use this technique to run a shell command with an awk script and a configuration file as arguments in order for the <i>awk</i> script to process the file and output a set of variables and their values.</p> <h3>Execution</h3>
<p>During execution, <i>mk</i> determines which targets must be updated, and in what order, to build the <i>names</i> specified on the command line. It then runs the associated recipes.</p>
<p>A target is considered up to date if it has no prerequisites or if all its prerequisites are up to date and it is newer than all its prerequisites. Once the recipe for a target has executed, the target is considered up to date.</p>
<p>The date stamp used to determine if a target is up to date is computed differently for different types of targets. If a target is <i>virtual</i> (the target of a rule with the <b>V</b> attribute), its date stamp is initially zero; when the target is updated the date stamp is set to the most recent date stamp of its prerequisites. Otherwise, if a target does not exist as a file, its date stamp is set to the most recent date stamp of its prerequisites, or zero if it has no prerequisites. Otherwise, the target is the name of a file and the target's date stamp is always that file's modification date. The date stamp is computed when the target is needed in the execution of a rule; it is not a static value.</p>
<p>Nonexistent targets that have prerequisites and are themselves prerequisites are treated specially. Such a target <i>t</i> is given the date stamp of its most recent prerequisite and if this causes all the targets which have <i>t</i> as a prerequisite to be up to date, <i>t</i> is considered up to date. Otherwise, <i>t</i> is made in the normal fashion. The <b>-i</b> flag overrides this special treatment.</p>
<p>Files may be made in any order that respects the preceding restrictions.</p>
<p>A recipe is executed by supplying the recipe as standard input to the command <b>/bin/sh</b>. (Note that unlike <i>make</i>, <i>mk</i> feeds the entire recipe to the shell rather than running each line of the recipe separately.) The environment is augmented by the following variables:</p>
<dl> 
<dt><b>$alltarget</b></dt> 
<dd>all the targets of this rule.</dd> 
<dt><b>$newprereq</b></dt> 
<dd>the prerequisites that caused this rule to execute.</dd> 
<dt><b>$newmember</b></dt> 
<dd>the prerequisites that are members of an aggregate that caused this rule to execute. When the prerequisites of a rule are members of an aggregate, <b>$newprereq</b> contains the name of the aggregate and out of date members, while <b>$newmember</b> contains only the name of the members.</dd> 
<dt><b>$nproc</b></dt> 
<dd>the process slot for this recipe. It satisfies 0≤<b>$nproc</b>&lt;<b>$NPROC</b>.</dd> 
<dt><b>$pid</b></dt> 
<dd>the process id for the <i>mk</i> executing the recipe.</dd> 
<dt><b>$prereq</b></dt> 
<dd>all the prerequisites for this rule.</dd> 
<dt><b>$stem</b></dt> 
<dd>if this is a meta-rule, <b>$stem</b> is the string that matched <b>%</b> or <b>&amp;</b>. Otherwise, it is empty. For regular expression meta-rules (see below), the variables are set to the corresponding subexpressions.</dd> 
<dt><b>$target</b></dt> 
<dd>the targets for this rule that need to be remade.</dd>
</dl>
<p>These variables are available only during the execution of a recipe, not while evaluating the <i>mkfile</i>.</p>
<p>Unless the rule has the <b>Q</b> attribute, the recipe is printed prior to execution with recognizable environment variables expanded. Commands returning error status cause <i>mk</i> to terminate.</p>
<p>Recipes and backquoted <b>rc</b> commands in places such as assignments execute in a copy of <i>mk's</i> environment; changes they make to environment variables are not visible from <i>mk</i>.</p>
<p>Variable substitution in a rule is done when the rule is read; variable substitution in the recipe is done when the recipe is executed. For example:</p>
<dl> 
 
<dd> <pre>bar=a.c
foo:	$bar
        $CC -o foo $bar
bar=b.c
    </pre> </dd>
</dl>
<p>will compile <b>b.c</b> into <b>foo</b>, if <b>a.c</b> is newer than <b>foo</b>.</p> <h3>Aggregates</h3>
<p>Names of the form <i>a</i>(<i>b</i>) refer to member <i>b</i> of the aggregate <i>a</i>. Currently, the only aggregates supported are <i>9ar</i> (see <i>9c</i>(1)) archives.</p> <h3>Attributes</h3>
<p>The colon separating the target from the prerequisites may be immediately followed by <i>attributes</i> and another colon. The attributes are:</p>
<dl> 
<dt><b>D</b></dt> 
<dd>If the recipe exits with a non-null status, the target is deleted.</dd> 
<dt><b>E</b></dt> 
<dd>Continue execution if the recipe draws errors.</dd> 
<dt><b>N</b></dt> 
<dd>If there is no recipe, the target has its time updated.</dd> 
<dt><b>n</b></dt> 
<dd>The rule is a meta-rule that cannot be a target of a virtual rule. Only files match the pattern in the target.</dd> 
<dt><b>P</b></dt> 
<dd>The characters after the <b>P</b> until the terminating <b>:</b> are taken as a program name. It will be invoked as <b>sh -c prog 'arg1' 'arg2'</b> and should return a zero exit status if and only if arg1 is up to date with respect to arg2. Date stamps are still propagated in the normal way.</dd> 
<dt><b>Q</b></dt> 
<dd>The recipe is not printed prior to execution.</dd> 
<dt><b>R</b></dt> 
<dd>The rule is a meta-rule using regular expressions. In the rule, <b>%</b> has no special meaning. The target is interpreted as a regular expression as defined in <i>regexp</i>(7). The prerequisites may contain references to subexpressions in form <b>\</b><i>n,</i> as in the substitute command of <i><a href="/docs/linux/man/1-sed/">sed</a></i>(1).</dd> 
<dt><b>U</b></dt> 
<dd>The targets are considered to have been updated even if the recipe did not do so.</dd> 
<dt><b>V</b></dt> 
<dd>The targets of this rule are marked as virtual. They are distinct from files of the same name.</dd>
</dl> <h2>EXAMPLES</h2>
<p>A simple mkfile to compile a program:</p>
<dl> 
 
<dd> <pre>&lt;/$objtype/mkfile
prog:	a.$O b.$O c.$O
	$LD $LDFLAGS -o $target $prereq
%.$O:	%.c
	$CC $CFLAGS $stem.c
    </pre> </dd>
</dl>
<p>Override flag settings in the mkfile:</p>
<dl> 
 
<dd> <pre>% mk target 'CFLAGS=-S -w'
    </pre> </dd>
</dl>
<p>Maintain a library:</p>
<dl> 
 
<dd> <pre>libc.a(%.$O):N:	%.$O
libc.a:	libc.a(abs.$O) libc.a(access.$O) libc.a(alarm.$O) ...
	ar r libc.a $newmember
    </pre> </dd>
</dl>
<p>String expression variables to derive names from a master list:</p>
<dl> 
 
<dd> <pre>NAMES=alloc arc bquote builtins expand main match mk var word
OBJ=${NAMES:%=%.$O}
    </pre> </dd>
</dl>
<p>Regular expression meta-rules:</p>
<dl> 
 
<dd> <pre>([^/]*)/(.*)\.$O:R:  \1/\2.c
	cd $stem1; $CC $CFLAGS $stem2.c
    </pre> </dd>
</dl>
<p>A correct way to deal with <i><a href="/docs/linux/man/1-yacc/">yacc</a></i>(1) grammars. The file <b>lex.c</b> includes the file <b>x.tab.h</b> rather than <b>y.tab.h</b> in order to reflect changes in content, not just modification time.</p>
<dl> 
 
<dd> <pre>lex.$O:	x.tab.h
x.tab.h:	y.tab.h
	cmp -s x.tab.h y.tab.h || cp y.tab.h x.tab.h
y.tab.c y.tab.h:	gram.y
	$YACC -d gram.y
    </pre> </dd>
</dl>
<p>The above example could also use the <b>P</b> attribute for the <b>x.tab.h</b> rule:</p>
<dl> 
 
<dd> <pre>x.tab.h:Pcmp -s:	y.tab.h
	cp y.tab.h x.tab.h
    </pre> </dd>
</dl> <h2>SOURCE</h2>
<p><b>/src/cmd/mk</b></p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-sh/">sh</a></i>(1), <i>regexp</i>(7)</p>
<p>A. Hume, ``Mk: a Successor to Make'' (Tenth Edition Research Unix Manuals).</p>
<p>Andrew G. Hume and Bob Flandrena, ``Maintaining Files on Plan 9 with Mk''. DOCPREFIX/doc/mk.pdf</p> <h2>HISTORY</h2>
<p>Andrew Hume wrote <i>mk</i> for Tenth Edition Research Unix. It was later ported to Plan 9. This software is a port of the Plan 9 version back to Unix.</p> <h2>BUGS</h2>
<p>Identical recipes for regular expression meta-rules only have one target.</p>
<p>Seemingly appropriate input like <b>CFLAGS=-DHZ=60</b> is parsed as an erroneous attribute; correct it by inserting a space after the first</p>
<p>The recipes printed by <i>mk</i> before being passed to the shell for execution are sometimes erroneously expanded for printing. Don't trust what's printed; rely on what the shell does.</p>
