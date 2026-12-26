---

title: "perlstyle(1)"
name: "perlstyle"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perlstyle/"
description: "perlstyle – Perl style guide"
---

<p>perlstyle – Perl style guide</p> <h2>DESCRIPTION</h2>
<p>Each programmer will, of course, have his or her own preferences in regards to formatting, but there are some general guidelines that will make your programs easier to read, understand, and maintain.</p>
<p>The most important thing is to use strict and warnings in all your code or know the reason why not to. You may turn them off explicitly for particular portions of code via &quot;no warnings&quot; or &quot;no strict&quot;, and this can be limited to the specific warnings or strict features you wish to disable. The <b>-w</b> flag and $^W variable should not be used for this purpose since they can affect code you use but did not write, such as modules from core or CPAN.</p>
<p>A concise way to arrange for this is to use the &quot;use VERSION&quot; syntax, requesting a version 5.36 or above, which will enable both the &quot;strict&quot; and &quot;warnings&quot; pragmata (as well as several other useful named features).</p>

<pre>    use v5.36;
</pre>
<p>Regarding aesthetics of code layout, about the only thing Larry cares strongly about is that the closing curly bracket of a multi-line BLOCK should line up with the keyword that started the construct. Beyond that, he has other preferences that aren't so strong:</p>
<ul> <li>4-column indent.</li> <li>Opening curly on same line as keyword, if possible, otherwise line up.</li> <li>Space before the opening curly of a multi-line BLOCK.</li> <li>One-line BLOCK may be put on one line, including curlies.</li> <li>No space before the semicolon.</li> <li>Semicolon omitted in &quot;short&quot; one-line BLOCK.</li> <li>Space around most operators.</li> <li>Space around a &quot;complex&quot; subscript (inside brackets).</li> <li>Blank lines between chunks that do different things.</li> <li>Uncuddled elses.</li> <li>No space between function name and its opening parenthesis.</li> <li>Space after each comma.</li> <li>Long lines broken after an operator (except &quot;and&quot; and &quot;or&quot;).</li> <li>Space after last parenthesis matching on current line.</li> <li>Line up corresponding items vertically.</li> <li>Omit redundant punctuation as long as clarity doesn't suffer.</li>
</ul>
<p>Larry has his reasons for each of these things, but he doesn't claim that everyone else's mind works the same as his does.</p>
<p>Here are some other more substantive style issues to think about:</p>
<ul> <li>Just because you <i>CAN</i> do something a particular way doesn't mean that you <i>SHOULD</i> do it that way. Perl is designed to give you several ways to do anything, so consider picking the most readable one. For instance  <pre>    open(my $fh, '&lt;', $foo) || die &quot;Can't open $foo: $!&quot;;
    </pre> <p>is better than</p>  <pre>    die &quot;Can't open $foo: $!&quot; unless open(my $fh, '&lt;', $foo);
    </pre> <p>because the second way hides the main point of the statement in a modifier. On the other hand</p>  <pre>    print &quot;Starting analysis\n&quot; if $verbose;
    </pre> <p>is better than</p>  <pre>    $verbose &amp;&amp; print &quot;Starting analysis\n&quot;;
    </pre> <p>because the main point isn't whether the user typed <b>-v</b> or not.</p> <p>Similarly, just because an operator lets you assume default arguments doesn't mean that you have to make use of the defaults. The defaults are there for lazy systems programmers writing one-shot programs. If you want your program to be readable, consider supplying the argument.</p> <p>Along the same lines, just because you <i>CAN</i> omit parentheses in many places doesn't mean that you ought to:</p>  <pre>    return print reverse sort num values %array;
    return print(reverse(sort num (values(%array))));
    </pre> <p>When in doubt, parenthesize. At the very least it will let some poor schmuck bounce on the % key in <b>vi</b>.</p> <p>Even if you aren't in doubt, consider the mental welfare of the person who has to maintain the code after you, and who will probably put parentheses in the wrong place.</p> </li> <li>Don't go through silly contortions to exit a loop at the top or the bottom, when Perl provides the &quot;last&quot; operator so you can exit in the middle. Just &quot;outdent&quot; it a little to make it more visible:  <pre>    LINE:
        for (;;) {
            statements;
          last LINE if $foo;
            next LINE if /^#/;
            statements;
        }
    </pre> </li> <li>Don't be afraid to use loop labels--they're there to enhance readability as well as to allow multilevel loop breaks. See the previous example.</li> <li>Avoid using grep() (or map()) or `backticks` in a void context, that is, when you just throw away their return values. Those functions all have return values, so use them. Otherwise use a foreach() loop or the system() function instead.</li> <li>For portability, when using features that may not be implemented on every machine, test the construct in an eval to see if it fails. If you know what version or patchlevel a particular feature was implemented, you can test $] ($PERL_VERSION in &quot;English&quot;) to see if it will be there. The &quot;Config&quot; module will also let you interrogate values determined by the <b>Configure</b> program when Perl was installed.</li> <li>Choose mnemonic identifiers. If you can't remember what mnemonic means, you've got a problem.</li> <li>While short identifiers like $gotit are probably ok, use underscores to separate words in longer identifiers. It is generally easier to read $var_names_like_this than $VarNamesLikeThis, especially for non-native speakers of English. It's also a simple rule that works consistently with &quot;VAR_NAMES_LIKE_THIS&quot;. <p>Package names are sometimes an exception to this rule. Perl informally reserves lowercase module names for &quot;pragma&quot; modules like &quot;integer&quot; and &quot;strict&quot;. Other modules should begin with a capital letter and use mixed case, but probably without underscores due to limitations in primitive file systems' representations of module names as files that must fit into a few sparse bytes.</p> </li> <li>You may find it helpful to use letter case to indicate the scope or nature of a variable. For example:  <pre>    $ALL_CAPS_HERE   constants only (beware clashes with perl vars!)
    $Some_Caps_Here  package-wide global/static
    $no_caps_here    function scope my() or local() variables
    </pre> <p>Function and method names seem to work best as all lowercase. E.g., &quot;$obj-&gt;as_string()&quot;.</p> <p>You can use a leading underscore to indicate that a variable or function should not be used outside the package that defined it.</p> </li> <li>If you have a really hairy regular expression, use the &quot;/x&quot; or &quot;/xx&quot; modifiers and put in some whitespace to make it look a little less like line noise. Don't use slash as a delimiter when your regexp has slashes or backslashes.</li> <li>Use the &quot;and&quot; and &quot;or&quot; operators to avoid having to parenthesize list operators so much, and to reduce the incidence of punctuation operators like &quot;&amp;&amp;&quot; and &quot;||&quot;. Call your subroutines as if they were functions or list operators to avoid excessive ampersands and parentheses.</li> <li>Use here documents instead of repeated print() statements.</li> <li>Line up corresponding things vertically, especially if it'd be too long to fit on one line anyway.  <pre>    $IDX = $ST_MTIME;
    $IDX = $ST_ATIME       if $opt_u;
    $IDX = $ST_CTIME       if $opt_c;
    $IDX = $ST_SIZE        if $opt_s;
    mkdir $tmpdir, 0700 or die &quot;can't mkdir $tmpdir: $!&quot;;
    chdir($tmpdir)      or die &quot;can't chdir $tmpdir: $!&quot;;
    mkdir 'tmp',   0777 or die &quot;can't mkdir $tmpdir/tmp: $!&quot;;
    </pre> </li> <li>Always check the return codes of system calls. Good error messages should go to &quot;STDERR&quot;, include which program caused the problem, what the failed system call and arguments were, and (VERY IMPORTANT) should contain the standard system error message for what went wrong. Here's a simple but sufficient example:  <pre>    opendir(my $dh, $dir)        or die &quot;can't opendir $dir: $!&quot;;
    </pre> </li> <li>Line up your transliterations when it makes sense:  <pre>    tr [abc]
       [xyz];
    </pre> </li> <li>Think about reusability. Why waste brainpower on a one-shot when you might want to do something like it again? Consider generalizing your code. Consider writing a module or object class. Consider making your code run cleanly with &quot;use strict&quot; and &quot;use warnings&quot; in effect. Consider giving away your code. Consider changing your whole world view. Consider... oh, never mind.</li> <li>Try to document your code and use Pod formatting in a consistent way. Here are commonly expected conventions:</li>
</ul> <ul> <li>use &quot;C&lt;&gt;&quot; for function, variable and module names (and more generally anything that can be considered part of code, like filehandles or specific values). Note that function names are considered more readable with parentheses after their name, that is function().</li> <li>use &quot;B&lt;&gt;&quot; for commands names like <b>cat</b> or <b>grep</b>.</li> <li>use &quot;F&lt;&gt;&quot; or &quot;C&lt;&gt;&quot; for file names. &quot;F&lt;&gt;&quot; should be the only Pod code for file names, but as most Pod formatters render it as italic, Unix and Windows paths with their slashes and backslashes may be less readable, and better rendered with &quot;C&lt;&gt;&quot;.</li>
</ul> 
<ul> <li>Be consistent.</li> <li>Be nice.</li>
</ul>
