---
title: "readtags(1)"
name: "readtags"
section: "1"
letter: "r"
url: "/docs/linux/man/1-readtags/"
description: "readtags – Find tag file entries matching specified names"
---

<p>readtags - Find tag file entries matching specified names</p> <h2>SYNOPSIS</h2>
<pre><code>readtags -h | --help
readtags (-H | --help-expression) (filter|sorter|formatter)
readtags -v | --version
readtags [OPTION]... ACTION</code></pre><h2>DESCRIPTION</h2>
<p>The <b>readtags</b> program filters, sorts and prints tag entries in a tags file. The basic filtering is done using <b>actions</b>, by which you can list all regular tags, pseudo tags or regular tags matching specific name. Then, further filtering, sorting, and formatting can be done using <b>post processors</b>, namely <b>filter expressions</b>, <b>sorter expressions</b>, and <b>formatter expressions</b>.</p> <h2>ACTIONS</h2> <dl> 
<dt><b><b>-l</b>, <b>--list</b></b></dt> 
<dd>List regular tags.</dd> 
<dt><b><b>[-] NAME</b></b></dt> 
<dd>List regular tags matching NAME. &quot;-&quot; as NAME indicates arguments after this as NAME even if they start with -.</dd> 
<dt><b><b>-D</b>, <b>--list-pseudo-tags</b></b></dt> 
<dd>List pseudo tags. You can use this option with <b>-Q</b> option to extract specified pseudo tags.</dd>
</dl><h2>OPTIONS</h2> <h3>Controlling the Tags Reading Behavior</h3>
<p>The behavior of reading tags can be controlled using these options:</p> <dl> 
<dt><b><b>-t TAGFILE</b>, <b>--tag-file TAGFILE</b></b></dt> 
<dd>Use specified tag file (default: &quot;tags&quot;). Giving &quot;-&quot; as TAGFILE indicates reading the tags file content from the standard input. &quot;-&quot; can make the command line simpler. However, it doesn't mean efficient; readtags stores the data to a temporary file and reads that file for taking the ACTION.</dd> 
<dt><b><b>-s[0|1|2]</b>, <b>--override-sort-detection METHOD</b></b></dt> 
<dd>Override sort detection of tag file. METHOD: unsorted|sorted|foldcase</dd>
</dl><p>The NAME action will perform binary search on sorted (including &quot;foldcase&quot;) tags files, which is much faster then on unsorted tags files.</p> <h3>Controlling the NAME Action Behavior</h3>
<p>The behavior of the NAME action can be controlled using these options:</p> <dl> 
<dt><b><b>-i</b>, <b>--icase-match</b></b></dt> 
<dd>Perform case-insensitive matching in the NAME action.</dd> 
<dt><b><b>-p</b>, <b>--prefix-match</b></b></dt> 
<dd>Perform prefix matching in the NAME action.</dd>
</dl><h3>Controlling the Output</h3>
<p>By default, the output of readtags contains only the name, input and pattern field. The Output can be tweaked using these options:</p> <dl> 
<dt><b><b>-A</b>, <b>--absolute-input</b></b></dt> 
<dd>Do the same as <b>-C</b> option but use only absolute path form.</dd> 
<dt><b><b>-C</b>, <b>--canonicalize-input</b></b></dt> 
<dd>Resolve '..' and '.' in input fields of regular tags. This produces a unique representation of the input path. This option works only with tags files having <b>!_TAG_PROC_CWD</b> pseudo tag. <p>NOTE: The current implementation accepts only <b>!_TAG_PROC_CWD</b> starting with <b>/</b>; a Windows directory name starting with a drive letter like <b>C:\Somewhere</b> is not acceptable.</p> </dd> 
<dt><b><b>-d</b>, <b>--debug</b></b></dt> 
<dd>Turn on debugging output.</dd> 
<dt><b><b>-E</b>, <b>--escape-output</b></b></dt> 
<dd>Escape characters like tabs in output as described in tags(5).</dd> 
<dt><b><b>-e</b>, <b>--extension-fields</b></b></dt> 
<dd>Include extension fields in output.</dd> 
<dt><b><b>-n</b>, <b>--line-number</b></b></dt> 
<dd>Also include the line number field when <b>-e</b> option is give.</dd> 
<dt><b><b>-P</b>, <b>--with-pseudo-tags</b></b></dt> 
<dd>List pseudo tags as if <b>-D</b> option is specified but continues processing without exiting. Even if you specify the <b>-Q</b> and <b>-P</b> options together, <b>-Q</b> affects only regular tags; it doesn't affect pseudo tags.</dd>
</dl><p>About the <b>-E</b> option: certain characters are escaped in a tags file, to make it machine-readable. e.g., ensuring no tabs character appear in fields other than the pattern field. By default, readtags translates them to make it human-readable, but when utilizing readtags output in a script or a client tool, <b>-E</b> option should be used. See ctags-client-tools(7) for more discussion on this.</p>
<p>About printing input fields ({tagfile} in tags(5)) with <b>-E</b> option: readtags always prints the input field literally (as it is in the tags file), and when ctags writes the tags file, the escaping rules are applied only when <b>TAG_OUTPUT_MODE</b> pseudo tag has &quot;u-ctags&quot; and <b>TAG_OUTPUT_FILESEP</b> has &quot;slash&quot; as values for their input fields, as explained in ctags-client-tools(7).</p> <h3>Filtering, Sorting, and Formatting</h3>
<p>Further filtering, sorting, and formatting on the tags listed by actions are performed using:</p> <dl> 
<dt><b><b>-Q EXP</b>, <b>--filter EXP</b></b></dt> 
<dd>Filter the tags listed by ACTION with EXP before printing.</dd> 
<dt><b><b>-S EXP</b>, <b>--sorter EXP</b></b></dt> 
<dd>Sort the tags listed by ACTION with EXP before printing.</dd> 
<dt><b><b>-F EXP</b>, <b>--formatter EXP</b></b></dt> 
<dd>Format the tags listed by ACTION with EXP when printing.</dd>
</dl><p>These are discussed in the EXPRESSION section.</p> <h3>Examples</h3> <dl> 
<dt>•</dt> 
<dd>List all tags in &quot;/path/to/tags&quot;:</dd>
</dl> 
<pre>$ readtags -t /path/to/tags -l
</pre>
<dl> 
<dt>•</dt> 
<dd>List all tags in &quot;tags&quot; that start with &quot;mymethod&quot;:</dd>
</dl> 
<pre>$ readtags -p - mymethod
</pre>
<dl> 
<dt>•</dt> 
<dd>List all tags matching &quot;mymethod&quot;, case insensitively:</dd>
</dl> 
<pre>$ readtags -i - mymethod
</pre>
<dl> 
<dt>•</dt> 
<dd>List all tags start with &quot;myvar&quot;, and printing all fields (i.e., the whole line):</dd>
</dl> 
<pre>$ readtags -p -ne - myvar
</pre>
<h2>EXPRESSION</h2>
<p>Scheme-style expressions are used for the <b>-Q</b>, <b>-S</b>, and <b>-F</b> options. For those who doesn't know Scheme or Lisp, just remember:</p> <ul> <li>A function call is wrapped in a pair of parenthesis. The first item in it is the function/operator name, the others are arguments.</li> <li>Function calls can be nested.</li> <li>Missing values and boolean false are represented by <b>#f</b>. <b>#t</b> and all other values are considered to be true.</li>
</ul><p>So, <b>(+ 1 (+ 2 3))</b> means add 2 and 3 first, then add the result with 1. <b>(and &quot;string&quot; 1 #t)</b> means logical AND on <b>&quot;string&quot;</b>, <b>1</b> and <b>#t</b>, and the result is true since there is no <b>#f</b>.</p> <h3>Filtering</h3>
<p>The tag entries that make the filter expression produces true value are printed by readtags.</p>
<p>The basic operators for filtering are <b>eq?</b>, <b>prefix?</b>, <b>suffix?</b>, <b>substr?</b>, and <b>#/PATTERN/</b>. Language common fields can be accessed using variables starting with <b>$</b>, e.g., <b>$language</b> represents the language field. For example:</p> <dl> 
<dt>•</dt> 
<dd>List all tags start with &quot;myfunc&quot; in Python code files:</dd>
</dl> 
<pre>$ readtags -p -Q '(eq? $language &quot;Python&quot;)' - myfunc
</pre>
<p><b>downcase</b> or <b>upcase</b> operators can be used to perform case-insensitive matching:</p> <dl> 
<dt>•</dt> 
<dd>List all tags containing &quot;my&quot;, case insensitively:</dd>
</dl> 
<pre>$ readtags -Q '(substr? (downcase $name) &quot;my&quot;)' -l
</pre>
<p>We have logical operators like <b>and</b>, <b>or</b> and <b>not</b>. The value of a missing field is #f, so we could deal with missing fields:</p> <dl> 
<dt>•</dt> 
<dd>List all tags containing &quot;impl&quot; in Python code files, but allow the <b>language:</b> field to be missing:</dd>
</dl> 
<pre>$ readtags -Q '(and (substr? $name &quot;impl&quot;)\
                    (or (not $language)\
                        (eq? $language &quot;Python&quot;)))' -l
</pre>
<p><b>#/PATTERN/</b> is for the case when string predicates (<b>prefix?</b>, <b>suffix?</b>, and <b>substr?</b>) are not enough. You can use &quot;Posix extended regular expression&quot; as PATTERN.</p> <dl> 
<dt>•</dt> 
<dd>List all tags inherits from the class &quot;A&quot;:</dd>
</dl> 
<pre>$ readtags -Q '(#/(^|,) ?A(,|$)/ $inherits)' -l
</pre>
<p>Here <b>$inherits</b> is a comma-separated class list like &quot;A,B,C&quot;, &quot;P, A, Q&quot;, or just &quot;A&quot;. Notice that this filter works on both situations where there's a space after each comma or there's not.</p>
<p>Case-insensitive matching can be performed by <b>#/PATTERN/i</b>:</p> <dl> 
<dt>•</dt> 
<dd>List all tags inherits from the class &quot;A&quot; or &quot;a&quot;:</dd>
</dl> 
<pre>$ readtags -Q '(#/(^|,) ?A(,|$)/i $inherits)' -l
</pre>
<p>To include &quot;/&quot; in a pattern, prefix <b>\</b> to the &quot;/&quot;.</p>
<p>NOTE: The above regular expression pattern for inspecting inheritances is just an example to show how to use <b>#/PATTERN/</b> expression. Tags file generators have no consensus about the format of <b>inherits:</b>, e.g., whether there should be a space after a comma. Even parsers in ctags have no consensus. Noticing the format of the <b>inherits:</b> field of specific languages is needed for such queries.</p>
<p>The expressions <b>#/PATTERN/</b> and <b>#/PATTERN/i</b> are for interactive use. Readtags also offers an alias <b>string-&gt;regexp</b>, so <b>#/PATTERN/</b> is equal to <b>(string-&gt;regexp &quot;PATTERN&quot;)</b>, and <b>#/PATTERN/i</b> is equal to <b>(string-&gt;regexp &quot;PATTERN&quot; :case-fold #t)</b>. <b>string-&gt;regexp</b> doesn't need to prefix <b>\</b> for including &quot;/&quot; in a pattern. <b>string-&gt;regexp</b> may simplify a client tool building an expression. See also ctags-client-tools(7) for building expressions in your tool.</p>
<p>Let's now consider missing fields. The tags file may have tag entries that has no <b>inherits:</b> field. In that case <b>$inherits</b> is #f, and the regular expression matching raises an error, since string operators only work for strings. To avoid this problem:</p> <dl> 
<dt>•</dt> 
<dd>Safely list all tags inherits from the class &quot;A&quot;:</dd>
</dl> 
<pre>$ readtags -Q '(and $inherits (#/(^|,) ?A(,|$)/ $inherits))' -l
</pre>
<p>This makes sure <b>$inherits</b> is not missing first, then match it by regexp.</p>
<p>Sometimes you want to keep tags where the field <i>is</i> missing. For example, your want to exclude reference tags, which is marked by the <b>extras:</b> field, then you want to keep tags who doesn't have <b>extras:</b> field since they are also not reference tags. Here's how to do it:</p> <dl> 
<dt>•</dt> 
<dd>List all tags but the reference tags:</dd>
</dl> 
<pre>$ readtags -Q '(or (not $extras) (#/(^|,) ?reference(,|$)/ $extras))' -l
</pre>
<p>Notice that <b>(not $extras)</b> produces <b>#t</b> when <b>$extras</b> is missing, so the whole <b>or</b> expression produces <b>#t</b>.</p>
<p>The combination of <b>ctags -o -</b> and <b>readtags -t -</b> is handy for inspecting a source file as far as the source file is enough short.</p> <dl> 
<dt>•</dt> 
<dd>List all the large (&gt; 100 lines) functions in a file:</dd>
</dl> 
<pre>$ ctags -o - --fields=+neKz input.c \
  | ./readtags -t - -en \
               -Q '(and (eq? $kind &quot;function&quot;) $end $line (&gt; (- $end $line) 100))' \
               -l
</pre>
<dl> 
<dt>•</dt> 
<dd>List all the tags including line 80 in a file:</dd>
</dl> 
<pre>$ ctags -o - --fields=+neKz input.c \
  | readtags -t - -ne \
             -Q '(and $line
                      (or (eq? $line 80)
                          (and $end (&lt; $line 80) (&lt; 80 $end))))' \
    -l
</pre>
<p>Run &quot;readtags -H filter&quot; to know about all valid functions and variables.</p> <h3>Sorting</h3>
<p>When sorting, the sorter expression is evaluated on two tag entries to decide which should sort before the other one, until the order of all tag entries is decided.</p>
<p>In a sorter expression, <b>$</b> and <b>&amp;</b> are used to access the fields in the two tag entries, and let's call them $-entry and &amp;-entry. The sorter expression should have a value of -1, 0 or 1. The value -1 means the $-entry should be put above the &amp;-entry, 1 means the contrary, and 0 makes their order in the output uncertain.</p>
<p>The core operator of sorting is <b>&lt;&gt;</b>. It's used to compare two strings or two numbers (numbers are for the <b>line:</b> or <b>end:</b> fields). In <b>(&lt;&gt; a b)</b>, if <b>a</b> &lt; <b>b</b>, the result is -1; <b>a</b> &gt; <b>b</b> produces 1, and <b>a</b> = <b>b</b> produces 0. Strings are compared using the <b>strcmp</b> function, see <a href="/docs/linux/man/3-strcmp/">strcmp</a>(3).</p>
<p>For example, sort by names, and make those shorter or alphabetically smaller ones appear before the others:</p> 
<pre>$ readtags -S '(&lt;&gt; $name &amp;name)' -l
</pre>
<p>This reads &quot;If the tag name in the $-entry is smaller, it goes before the &amp;-entry&quot;.</p>
<p>The <b>&lt;or&gt;</b> operator is used to chain multiple expressions until one returns -1 or 1. For example, sort by input file names, then line numbers if in the same file:</p> 
<pre>$ readtags -S '(&lt;or&gt; (&lt;&gt; $input &amp;input) (&lt;&gt; $line &amp;line))' -l
</pre>
<p>The <b>*-</b> operator is used to flip the compare result. i.e., <b>(*- (&lt;&gt; a b))</b> is the same as <b>(&lt;&gt; b a)</b>.</p>
<p>Filter expressions can be used in sorter expressions. The technique is use <b>if</b> to produce integers that can be compared based on the filter, like:</p> 
<pre>(&lt;&gt; (if filter-expr-on-$-entry -1 1)
    (if filter-expr-on-&amp;-entry -1 1))
</pre>
<p>So if $-entry satisfies the filter, while &amp;-entry doesn't, it's the same as <b>(&lt;&gt; -1 1)</b>, which produces <b>-1</b>.</p>
<p>For example, we want to put tags with &quot;file&quot; kind below other tags, then the sorter would look like:</p> 
<pre>(&lt;&gt; (if (eq? $kind &quot;file&quot;) 1 -1)
    (if (eq? &amp;kind &quot;file&quot;) 1 -1))
</pre>
<p>A quick read tells us: If $-entry has &quot;file&quot; kind, and &amp;-entry doesn't, the sorter becomes <b>(&lt;&gt; 1 -1)</b>, which produces <b>1</b>, so the $-entry is put below the &amp;-entry, exactly what we want.</p> <h3>Formatting</h3>
<p>A formatter expression defines how readtags prints tag entries.</p>
<p>A formatter expression may produce a string, a boolean, an integer, or a list. Readtags prints the produced string, and integer as is. Readtags prints nothing for <b>#f</b>, and a newline for <b>#t</b>.</p>
<p>A list could contain any number of strings, booleans, integers, and/or lists. Readtags prints the elements of a list sequentially and recursively.</p>
<p>All the operators for filtering are also available in formatter expressions. In addition to the operators, <b>list</b> is available in formatter expressions. As the name shows, <b>list</b> is for making a list. <b>list</b> makes a list containing arguments passed to the operator. e.g., the following expression makes a list contains <b>1</b>, <b>#f</b>, and <b>&quot;hello&quot;</b>:</p> 
<pre>(list 1 #f &quot;hello&quot;)
</pre>
<p>NOTE: Unlike real-Lisp, backquote constructs are not available.</p>
<p>To show some examples, the following tags file (<b>output.tags</b>) is assumed as input for readtags:</p> 
<pre>M    input.c 4;&quot;     macro   file:
N    input.c 3;&quot;     macro   file:
bar  input.c 11;&quot;    f       typeref:typename:void   file:   signature:(char ** argv,int * r)
foo  input.c 6;&quot;     f       typeref:typename:int    file:   signature:(int v)
main input.c 16;&quot;    f       typeref:typename:int    signature:(int argc,char ** argv)
</pre>
<p>An example for printing only function names:</p> 
<pre>$ readtags -t output.tags -Q '(eq? $kind &quot;function&quot;)' -F '(list $name #t)' -l
bar
foo
main
</pre>
<p>Doing the same only with a formatter expression:</p> 
<pre>$ readtags -t output.tags -F '(if (eq? $kind &quot;function&quot;) (list $name #t) #f)' -l
bar
foo
main
</pre>
<p>Generating declarations for the functions:</p> 
<pre>$ readtags -t output.tags -F \
  '(if (eq? $kind &quot;function&quot;)
      (list (if $file &quot;static &quot; #f) $typeref-name &quot; &quot; $name $signature &quot;;&quot; #t)
     #f)' -l
static void bar(char ** argv,int * r);
static int foo(int v);
int main(int argc,char ** argv);
</pre>
<h3>Inspecting the Behavior of Expressions</h3>
<p>The <i>print</i> operator can be used to print the value of an expression. For example:</p> 
<pre>$ readtags -Q '(print $name)' -l
</pre>
<p>prints the name of each tag entry before it. Since the return value of <b>print</b> is not #f, all the tag entries are printed. We could control this using the <b>begin</b> or <b>begin0</b> operator. <b>begin</b> returns the value of its last argument, and <b>begin0</b> returns the value of its first argument. For example:</p> 
<pre>$ readtags -Q '(begin0 #f (print (prefix? &quot;ctags&quot; &quot;ct&quot;)))' -l
</pre>
<p>prints a bunch of &quot;#t&quot; (depending on how many lines are in the tags file), and the actual tag entries are not printed.</p> <h2>SEE ALSO</h2>
<p>See tags(5) for the details of tags file format.</p>
<p>See ctags-client-tools(7) for the tips writing a tool utilizing tags file.</p>
<p>The official Universal Ctags web site at:</p>
<p>&lt;https://ctags.io/&gt;</p>
<p>The git repository for the library used in readtags command:</p>
<p>&lt;https://github.com/universal-ctags/libreadtags&gt;</p> <h2>CREDITS</h2>
<p>Universal Ctags project &lt;https://ctags.io/&gt;</p>
<p>Darren Hiebert &lt;&lt;dhiebert@users.sourceforge.net&gt;&gt; &lt;http://DarrenHiebert.com/&gt;</p>
<p>The readtags command and libreadtags maintained at Universal Ctags are derived from readtags.c and readtags.h developed at &lt;http://ctags.sourceforge.net&gt;.</p>
