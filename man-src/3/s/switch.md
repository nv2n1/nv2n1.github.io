---
title: "switch(3)"
name: "switch"
section: "3"
letter: "s"
url: "/docs/linux/man/3-switch/"
description: "switch – Evaluate one of several scripts, depending on a given value"
---

<p>switch – Evaluate one of several scripts, depending on a given value</p> <h2>SYNOPSIS</h2>
<p>switch ?options? string pattern body ?pattern body ...?</p><p>switch ?options? string {pattern body ?pattern body ...?}</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>switch</b> command matches its <i>string</i> argument against each of the <i>pattern</i> arguments in order. As soon as it finds a <i>pattern</i> that matches <i>string</i> it evaluates the following <i>body</i> argument by passing it recursively to the Tcl interpreter and returns the result of that evaluation. If the last <i>pattern</i> argument is <b>default</b> then it matches anything. If no <i>pattern</i> argument matches <i>string</i> and no default is given, then the <b>switch</b> command returns an empty string.</p>
<p>If the initial arguments to <b>switch</b> start with <b>-</b> then they are treated as options unless there are exactly two arguments to <b>switch</b> (in which case the first must the <i>string</i> and the second must be the <i>pattern</i>/<i>body</i> list). The following options are currently supported:</p>
<dl> 
<dt><b>-exact</b></dt> 
<dd>Use exact matching when comparing <i>string</i> to a pattern. This is the default.</dd> 
<dt><b>-glob</b></dt> 
<dd>When matching <i>string</i> to the patterns, use glob-style matching (i.e. the same as implemented by the <b>string match</b> command).</dd> 
<dt><b>-regexp</b></dt> 
<dd>When matching <i>string</i> to the patterns, use regular expression matching (as described in the <b>re_syntax</b> reference page).</dd> 
<dt><b>-nocase</b></dt> 
<dd>Causes comparisons to be handled in a case-insensitive manner.</dd> 
<dt><b>-matchvar</b> <i>varName</i></dt> 
<dd>This option (only legal when <b>-regexp</b> is also specified) specifies the name of a variable into which the list of matches found by the regular expression engine will be written. The first element of the list written will be the overall substring of the input string (i.e. the <i>string</i> argument to <b>switch</b>) matched, the second element of the list will be the substring matched by the first capturing parenthesis in the regular expression that matched, and so on. When a <b>default</b> branch is taken, the variable will have the empty list written to it. This option may be specified at the same time as the <b>-indexvar</b> option.</dd> 
<dt><b>-indexvar</b> <i>varName</i></dt> 
<dd>This option (only legal when <b>-regexp</b> is also specified) specifies the name of a variable into which the list of indices referring to matching substrings found by the regular expression engine will be written. The first element of the list written will be a two-element list specifying the index of the start and index of the first character after the end of the overall substring of the input string (i.e. the <i>string</i> argument to <b>switch</b>) matched, in a similar way to the <b>-indices</b> option to the <b>regexp</b> can obtain. Similarly, the second element of the list refers to the first capturing parenthesis in the regular expression that matched, and so on. When a <b>default</b> branch is taken, the variable will have the empty list written to it. This option may be specified at the same time as the <b>-matchvar</b> option.</dd> 
<dt><b>--</b></dt> 
<dd>Marks the end of options. The argument following this one will be treated as <i>string</i> even if it starts with a <b>-</b>. This is not required when the matching patterns and bodies are grouped together in a single argument.</dd>
</dl>
<p>Two syntaxes are provided for the <i>pattern</i> and <i>body</i> arguments. The first uses a separate argument for each of the patterns and commands; this form is convenient if substitutions are desired on some of the patterns or commands. The second form places all of the patterns and commands together into a single argument; the argument must have proper list structure, with the elements of the list being the patterns and commands. The second form makes it easy to construct multi-line switch commands, since the braces around the whole list make it unnecessary to include a backslash at the end of each line. Since the <i>pattern</i> arguments are in braces in the second form, no command or variable substitutions are performed on them; this makes the behavior of the second form different than the first form in some cases.</p>
<p>If a <i>body</i> is specified as “<b>-</b>” it means that the <i>body</i> for the next pattern should also be used as the body for this pattern (if the next pattern also has a body of “<b>-</b>” then the body after that is used, and so on). This feature makes it possible to share a single <i>body</i> among several patterns.</p>
<p>Beware of how you place comments in <b>switch</b> commands. Comments should only be placed <b>inside</b> the execution body of one of the patterns, and not intermingled with the patterns.</p> <h2>EXAMPLES</h2>
<p>The <b>switch</b> command can match against variables and not just literals, as shown here (the result is <i>2</i>):</p>
 <pre>set foo &quot;abc&quot;
<b>switch</b> abc a - b {expr {1}} $foo {expr {2}} default {expr {3}}</pre> <p>Using glob matching and the fall-through body is an alternative to writing regular expressions with alternations, as can be seen here (this returns <i>1</i>):</p>
 <pre><b>switch</b> -glob aaab {
    a*b     -
    b       {expr {1}}
    a*      {expr {2}}
    default {expr {3}}
}</pre> <p>Whenever nothing matches, the <b>default</b> clause (which must be last) is taken. This example has a result of <i>3</i>:</p>
 <pre><b>switch</b> xyz {
    a -
    b {
        # Correct Comment Placement
        expr {1}
    }
    c {
        expr {2}
    }
    default {
        expr {3}
    }
}</pre> <p>When matching against regular expressions, information about what exactly matched is easily obtained using the <b>-matchvar</b> option:</p>
 <pre><b>switch</b> -regexp -matchvar foo -- $bar {
    a(b*)c {
        puts &quot;Found [string length [lindex $foo 1]] 'b's&quot;
    }
    d(e*)f(g*)h {
        puts &quot;Found [string length [lindex $foo 1]] 'e's and\
                [string length [lindex $foo 2]] 'g's&quot;
    }
}</pre> <h2>SEE ALSO</h2>
<p>for(3tcl), if(3tcl), regexp(3tcl)</p> <h2>KEYWORDS</h2>
<p>switch, match, regular expression</p>
