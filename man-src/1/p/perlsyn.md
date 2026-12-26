---

title: "perlsyn(1)"
name: "perlsyn"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perlsyn/"
description: "perlsyn – Perl syntax: declarations, statements, comments"
---

<p>perlsyn – Perl syntax: declarations, statements, comments</p> <h2>DESCRIPTION</h2>
<p>A Perl program consists of a sequence of declarations and statements which run from the top to the bottom. Loops, subroutines, and other control structures allow you to jump around within the code.</p>
<p>Perl is a <b>free-form</b> language: you can format and indent it however you like. Whitespace serves mostly to separate tokens, unlike languages like Python where it is an important part of the syntax, or Fortran where it is immaterial.</p>
<p>Many of Perl's syntactic elements are <b>optional</b>. Rather than requiring you to put parentheses around every function call and declare every variable, you can often leave such explicit elements off and Perl will figure out what you meant. This is known as <b>Do What I</b> <b>Mean</b>, abbreviated <b>DWIM</b>. It allows programmers to be <b>lazy</b> and to code in a style with which they are comfortable.</p>
<p>Perl <b>borrows syntax</b> and concepts from many languages: awk, sed, C, Bourne Shell, Smalltalk, Lisp and even English. Other languages have borrowed syntax from Perl, particularly its regular expression extensions. So if you have programmed in another language you will see familiar pieces in Perl. They often work the same, but see perltrap for information about how they differ.</p> <h3>Declarations</h3>
<p>The only things you need to declare in Perl are report formats and subroutines (and sometimes not even subroutines). A scalar variable holds the undefined value (&quot;undef&quot;) until it has been assigned a defined value, which is anything other than &quot;undef&quot;. When used as a number, &quot;undef&quot; is treated as 0; when used as a string, it is treated as the empty string, &quot;&quot;; and when used as a reference that isn't being assigned to, it is treated as an error. If you enable warnings, you'll be notified of an uninitialized value whenever you treat &quot;undef&quot; as a string or a number. Well, usually. Boolean contexts, such as:</p>

<pre>    if ($x) {}
</pre>
<p>are exempt from warnings (because they care about truth rather than definedness). Operators such as &quot;++&quot;, &quot;--&quot;, &quot;+=&quot;, &quot;-=&quot;, and &quot;.=&quot;, that operate on undefined variables such as:</p>

<pre>    undef $x;
    $x++;
</pre>
<p>are also always exempt from such warnings.</p>
<p>A declaration can be put anywhere a statement can, but has no effect on the execution of the primary sequence of statements: declarations all take effect at compile time. All declarations are typically put at the beginning or the end of the script. However, if you're using lexically-scoped private variables created with my(), state(), or our(), you'll have to make sure your format or subroutine definition is within the same block scope as the <b>my()</b> if you expect to be able to access those private variables.</p>
<p>Declaring a subroutine allows a subroutine name to be used as if it were a list operator from that point forward in the program. You can declare a subroutine without defining it by saying &quot;sub name&quot;, thus:</p>

<pre>    sub myname;
    $me = myname $0             or die &quot;can't get myname&quot;;
</pre>
<p>A bare declaration like that declares the function to be a list operator, not a unary operator, so you have to be careful to use parentheses (or &quot;or&quot; instead of &quot;||&quot;.) The &quot;||&quot; operator binds too tightly to use after list operators; it becomes part of the last element. You can always use parentheses around the list operators arguments to turn the list operator back into something that behaves more like a function call. Alternatively, you can use the prototype &quot;($)&quot; to turn the subroutine into a unary operator:</p>

<pre>  sub myname ($);
  $me = myname $0             || die &quot;can't get myname&quot;;
</pre>
<p>That now parses as you'd expect, but you still ought to get in the habit of using parentheses in that situation. For more on prototypes, see perlsub.</p>
<p>Subroutines declarations can also be loaded up with the &quot;require&quot; statement or both loaded and imported into your namespace with a &quot;use&quot; statement. See perlmod for details on this.</p>
<p>A statement sequence may contain declarations of lexically-scoped variables, but apart from declaring a variable name, the declaration acts like an ordinary statement, and is elaborated within the sequence of statements as if it were an ordinary statement. That means it actually has both compile-time and run-time effects.</p> <h3>Comments</h3>
<p>Text from a &quot;#&quot; character until the end of the line is a comment, and is ignored. Exceptions include &quot;#&quot; inside a string or regular expression.</p> <h3>Simple Statements</h3>
<p>The only kind of simple statement is an expression evaluated for its side-effects. Every simple statement must be terminated with a semicolon, unless it is the final statement in a block, in which case the semicolon is optional. But put the semicolon in anyway if the block takes up more than one line, because you may eventually add another line. Note that there are operators like &quot;eval {}&quot;, &quot;sub {}&quot;, and &quot;do {}&quot; that <i>look</i> like compound statements, but aren't--they're just TERMs in an expression--and thus need an explicit termination when used as the last item in a statement.</p> <h3>Statement Modifiers</h3>
<p>Any simple statement may optionally be followed by a <i>SINGLE</i> modifier, just before the terminating semicolon (or block ending). The possible modifiers are:</p>

<pre>    if EXPR
    unless EXPR
    while EXPR
    until EXPR
    for LIST
    foreach LIST
    when EXPR
</pre>
<p>The &quot;EXPR&quot; following the modifier is referred to as the &quot;condition&quot;. Its truth or falsehood determines how the modifier will behave.</p>
<p>&quot;if&quot; executes the statement once <i>if</i> and only if the condition is true. &quot;unless&quot; is the opposite, it executes the statement <i>unless</i> the condition is true (that is, if the condition is false). See &quot;Scalar values&quot; in perldata for definitions of true and false.</p>

<pre>    print &quot;Basset hounds got long ears&quot; if length $ear &gt;= 10;
    go_outside() and play() unless $is_raining;
</pre>
<p>The for(each) modifier is an iterator: it executes the statement once for each item in the LIST (with $_ aliased to each item in turn). There is no syntax to specify a C-style for loop or a lexically scoped iteration variable in this form.</p>

<pre>    print &quot;Hello $_!\n&quot; for qw(world Dolly nurse);
</pre>
<p>&quot;while&quot; repeats the statement <i>while</i> the condition is true. Postfix &quot;while&quot; has the same magic treatment of some kinds of condition that prefix &quot;while&quot; has. &quot;until&quot; does the opposite, it repeats the statement <i>until</i> the condition is true (or while the condition is false):</p>

<pre>    # Both of these count from 0 to 10.
    print $i++ while $i &lt;= 10;
    print $j++ until $j &gt;  10;
</pre>
<p>The &quot;while&quot; and &quot;until&quot; modifiers have the usual &quot;&quot;while&quot; loop&quot; semantics (conditional evaluated first), except when applied to a &quot;do&quot;-BLOCK (or to the Perl4 &quot;do&quot;-SUBROUTINE statement), in which case the block executes once before the conditional is evaluated.</p>
<p>This is so that you can write loops like:</p>

<pre>    do {
        $line = &lt;STDIN&gt;;
        ...
    } until !defined($line) || $line eq &quot;.\n&quot;
</pre>
<p>See &quot;do&quot; in perlfunc. Note also that the loop control statements described later will <i>NOT</i> work in this construct, because modifiers don't take loop labels. Sorry. You can always put another block inside of it (for &quot;next&quot;/&quot;redo&quot;) or around it (for &quot;last&quot;) to do that sort of thing.</p>
<p>For &quot;next&quot; or &quot;redo&quot;, just double the braces:</p>

<pre>    do {{
        next if $x == $y;
        # do something here
    }} until $x++ &gt; $z;
</pre>
<p>For &quot;last&quot;, you have to be more elaborate and put braces around it:</p>

<pre>    {
        do {
            last if $x == $y**2;
            # do something here
        } while $x++ &lt;= $z;
    }
</pre>
<p>If you need both &quot;next&quot; and &quot;last&quot;, you have to do both and also use a loop label:</p>

<pre>    LOOP: {
        do {{
            next if $x == $y;
            last LOOP if $x == $y**2;
            # do something here
        }} until $x++ &gt; $z;
    }
</pre>
<p><b>NOTE:</b> The behaviour of a &quot;my&quot;, &quot;state&quot;, or &quot;our&quot; modified with a statement modifier conditional or loop construct (for example, &quot;my $x if ...&quot;) is <b>undefined</b>. The value of the &quot;my&quot; variable may be &quot;undef&quot;, any previously assigned value, or possibly anything else. Don't rely on it. Future versions of perl might do something different from the version of perl you try it out on. Here be dragons.</p>
<p>The &quot;when&quot; modifier is an experimental feature that first appeared in Perl 5.14. To use it, you should include a &quot;use v5.14&quot; declaration. (Technically, it requires only the &quot;switch&quot; feature, but that aspect of it was not available before 5.14.) Operative only from within a &quot;foreach&quot; loop or a &quot;given&quot; block, it executes the statement only if the smartmatch &quot;$_ ~~ <i>EXPR</i>&quot; is true. If the statement executes, it is followed by a &quot;next&quot; from inside a &quot;foreach&quot; and &quot;break&quot; from inside a &quot;given&quot;.</p>
<p>Under the current implementation, the &quot;foreach&quot; loop can be anywhere within the &quot;when&quot; modifier's dynamic scope, but must be within the &quot;given&quot; block's lexical scope. This restriction may be relaxed in a future release. See &quot;Switch Statements&quot; below.</p> <h3>Compound Statements</h3>
<p>In Perl, a sequence of statements that defines a scope is called a block. Sometimes a block is delimited by the file containing it (in the case of a required file, or the program as a whole), and sometimes a block is delimited by the extent of a string (in the case of an eval).</p>
<p>But generally, a block is delimited by curly brackets, also known as braces. We will call this syntactic construct a BLOCK. Because enclosing braces are also the syntax for hash reference constructor expressions (see perlref), you may occasionally need to disambiguate by placing a &quot;;&quot; immediately after an opening brace so that Perl realises the brace is the start of a block. You will more frequently need to disambiguate the other way, by placing a &quot;+&quot; immediately before an opening brace to force it to be interpreted as a hash reference constructor expression. It is considered good style to use these disambiguating mechanisms liberally, not only when Perl would otherwise guess incorrectly.</p>
<p>The following compound statements may be used to control flow:</p>

<pre>    if (EXPR) BLOCK
    if (EXPR) BLOCK else BLOCK
    if (EXPR) BLOCK elsif (EXPR) BLOCK ...
    if (EXPR) BLOCK elsif (EXPR) BLOCK ... else BLOCK
    unless (EXPR) BLOCK
    unless (EXPR) BLOCK else BLOCK
    unless (EXPR) BLOCK elsif (EXPR) BLOCK ...
    unless (EXPR) BLOCK elsif (EXPR) BLOCK ... else BLOCK
    given (EXPR) BLOCK
    LABEL while (EXPR) BLOCK
    LABEL while (EXPR) BLOCK continue BLOCK
    LABEL until (EXPR) BLOCK
    LABEL until (EXPR) BLOCK continue BLOCK
    LABEL for (EXPR; EXPR; EXPR) BLOCK
    LABEL for VAR (LIST) BLOCK
    LABEL for VAR (LIST) BLOCK continue BLOCK
    LABEL foreach (EXPR; EXPR; EXPR) BLOCK
    LABEL foreach VAR (LIST) BLOCK
    LABEL foreach VAR (LIST) BLOCK continue BLOCK
    LABEL BLOCK
    LABEL BLOCK continue BLOCK
    PHASE BLOCK
</pre>
<p>As of Perl 5.36, you can iterate over multiple values at a time by specifying a list of lexicals within parentheses:</p>

<pre>    LABEL for my (VAR, VAR) (LIST) BLOCK
    LABEL for my (VAR, VAR) (LIST) BLOCK continue BLOCK
    LABEL foreach my (VAR, VAR) (LIST) BLOCK
    LABEL foreach my (VAR, VAR) (LIST) BLOCK continue BLOCK
</pre>
<p>If enabled by the &quot;try&quot; feature, the following may also be used</p>

<pre>    try BLOCK catch (VAR) BLOCK
    try BLOCK catch (VAR) BLOCK finally BLOCK
</pre>
<p>The experimental &quot;given&quot; statement is <i>not automatically enabled</i>; see &quot;Switch Statements&quot; below for how to do so, and the attendant caveats.</p>
<p>Unlike in C and Pascal, in Perl these are all defined in terms of BLOCKs, not statements. This means that the curly brackets are <i>required</i>--no dangling statements allowed. If you want to write conditionals without curly brackets, there are several other ways to do it. The following all do the same thing:</p>

<pre>    if (!open(FOO)) { die &quot;Can't open $FOO: $!&quot; }
    die &quot;Can't open $FOO: $!&quot; unless open(FOO);
    open(FOO)  || die &quot;Can't open $FOO: $!&quot;;
    open(FOO) ? () : die &quot;Can't open $FOO: $!&quot;;
        # a bit exotic, that last one
</pre>
<p>The &quot;if&quot; statement is straightforward. Because BLOCKs are always bounded by curly brackets, there is never any ambiguity about which &quot;if&quot; an &quot;else&quot; goes with. If you use &quot;unless&quot; in place of &quot;if&quot;, the sense of the test is reversed. Like &quot;if&quot;, &quot;unless&quot; can be followed by &quot;else&quot;. &quot;unless&quot; can even be followed by one or more &quot;elsif&quot; statements, though you may want to think twice before using that particular language construct, as everyone reading your code will have to think at least twice before they can understand what's going on.</p>
<p>The &quot;while&quot; statement executes the block as long as the expression is true. The &quot;until&quot; statement executes the block as long as the expression is false. The LABEL is optional, and if present, consists of an identifier followed by a colon. The LABEL identifies the loop for the loop control statements &quot;next&quot;, &quot;last&quot;, and &quot;redo&quot;. If the LABEL is omitted, the loop control statement refers to the innermost enclosing loop. This may include dynamically searching through your call-stack at run time to find the LABEL. Such desperate behavior triggers a warning if you use the &quot;use warnings&quot; pragma or the <b>-w</b> flag. If more than one label with the same name occurs, any reference to that name refers to the one labelling the innermost enclosing loop.</p>
<p>If the condition expression of a &quot;while&quot; statement is based on any of a group of iterative expression types then it gets some magic treatment. The affected iterative expression types are &quot;readline&quot;, the &quot;&lt;FILEHANDLE&gt;&quot; input operator, &quot;readdir&quot;, &quot;glob&quot;, the &quot;&lt;PATTERN&gt;&quot; globbing operator, and &quot;each&quot;. If the condition expression is one of these expression types, then the value yielded by the iterative operator will be implicitly assigned to $_. If the condition expression is one of these expression types or an explicit assignment of one of them to a scalar, then the condition actually tests for definedness of the expression's value, not for its regular truth value.</p>
<p>If there is a &quot;continue&quot; BLOCK, it is always executed just before the conditional is about to be evaluated again. Thus it can be used to increment a loop variable, even when the loop has been continued via the &quot;next&quot; statement.</p>
<p>When a block is preceded by a compilation phase keyword such as &quot;BEGIN&quot;, &quot;END&quot;, &quot;INIT&quot;, &quot;CHECK&quot;, or &quot;UNITCHECK&quot;, then the block will run only during the corresponding phase of execution. See perlmod for more details.</p>
<p>Extension modules can also hook into the Perl parser to define new kinds of compound statements. These are introduced by a keyword which the extension recognizes, and the syntax following the keyword is defined entirely by the extension. If you are an implementor, see &quot;PL_keyword_plugin&quot; in perlapi for the mechanism. If you are using such a module, see the module's documentation for details of the syntax that it defines.</p> <h3>Loop Control</h3>
<p>The &quot;next&quot; command starts the next iteration of the loop:</p>

<pre>    LINE: while (&lt;STDIN&gt;) {
        next LINE if /^#/;      # discard comments
        ...
    }
</pre>
<p>The &quot;last&quot; command immediately exits the loop in question. The &quot;continue&quot; block, if any, is not executed:</p>

<pre>    LINE: while (&lt;STDIN&gt;) {
        last LINE if /^$/;      # exit when done with header
        ...
    }
</pre>
<p>The &quot;redo&quot; command restarts the loop block without evaluating the conditional again. The &quot;continue&quot; block, if any, is <i>not</i> executed. This command is normally used by programs that want to lie to themselves about what was just input.</p>
<p>For example, when processing a file like <i>/etc/termcap</i>. If your input lines might end in backslashes to indicate continuation, you want to skip ahead and get the next record.</p>

<pre>    while (&lt;&gt;) {
        chomp;
        if (s/\\$//) {
            $_ .= &lt;&gt;;
            redo unless eof();
        }
        # now process $_
    }
</pre>
<p>which is Perl shorthand for the more explicitly written version:</p>

<pre>    LINE: while (defined($line = &lt;ARGV&gt;)) {
        chomp($line);
        if ($line =~ s/\\$//) {
            $line .= &lt;ARGV&gt;;
            redo LINE unless eof(); # not eof(ARGV)!
        }
        # now process $line
    }
</pre>
<p>Note that if there were a &quot;continue&quot; block on the above code, it would get executed only on lines discarded by the regex (since redo skips the continue block). A continue block is often used to reset line counters or &quot;m?pat?&quot; one-time matches:</p>

<pre>    # inspired by :1,$g/fred/s//WILMA/
    while (&lt;&gt;) {
        m?(fred)?    &amp;&amp; s//WILMA $1 WILMA/;
        m?(barney)?  &amp;&amp; s//BETTY $1 BETTY/;
        m?(homer)?   &amp;&amp; s//MARGE $1 MARGE/;
    } continue {
        print &quot;$ARGV $.: $_&quot;;
        close ARGV  if eof;             # reset $.
        reset       if eof;             # reset ?pat?
    }
</pre>
<p>If the word &quot;while&quot; is replaced by the word &quot;until&quot;, the sense of the test is reversed, but the conditional is still tested before the first iteration.</p>
<p>Loop control statements don't work in an &quot;if&quot; or &quot;unless&quot;, since they aren't loops. You can double the braces to make them such, though.</p>

<pre>    if (/pattern/) {{
        last if /fred/;
        next if /barney/; # same effect as &quot;last&quot;,
                          # but doesn't document as well
        # do something here
    }}
</pre>
<p>This is caused by the fact that a block by itself acts as a loop that executes once, see &quot;Basic BLOCKs&quot;.</p>
<p>The form &quot;while/if BLOCK BLOCK&quot;, available in Perl 4, is no longer available. Replace any occurrence of &quot;if BLOCK&quot; by &quot;if (do BLOCK)&quot;.</p> <h3>For Loops</h3>
<p>Perl's C-style &quot;for&quot; loop works like the corresponding &quot;while&quot; loop; that means that this:</p>

<pre>    for ($i = 1; $i &lt; 10; $i++) {
        ...
    }
</pre>
<p>is the same as this:</p>

<pre>    $i = 1;
    while ($i &lt; 10) {
        ...
    } continue {
        $i++;
    }
</pre>
<p>There is one minor difference: if variables are declared with &quot;my&quot; in the initialization section of the &quot;for&quot;, the lexical scope of those variables is exactly the &quot;for&quot; loop (the body of the loop and the control sections). To illustrate:</p>

<pre>    my $i = 'samba';
    for (my $i = 1; $i &lt;= 4; $i++) {
        print &quot;$i\n&quot;;
    }
    print &quot;$i\n&quot;;
</pre>
<p>when executed, gives:</p>

<pre>    1
    2
    3
    4
    samba
</pre>
<p>As a special case, if the test in the &quot;for&quot; loop (or the corresponding &quot;while&quot; loop) is empty, it is treated as true. That is, both</p>

<pre>    for (;;) {
        ...
    }
</pre>
<p>and</p>

<pre>    while () {
        ...
    }
</pre>
<p>are treated as infinite loops.</p>
<p>Besides the normal array index looping, &quot;for&quot; can lend itself to many other interesting applications. Here's one that avoids the problem you get into if you explicitly test for end-of-file on an interactive file descriptor causing your program to appear to hang.</p>

<pre>    $on_a_tty = -t STDIN &amp;&amp; -t STDOUT;
    sub prompt { print &quot;yes? &quot; if $on_a_tty }
    for ( prompt(); &lt;STDIN&gt;; prompt() ) {
        # do something
    }
</pre>
<p>The condition expression of a &quot;for&quot; loop gets the same magic treatment of &quot;readline&quot; et al that the condition expression of a &quot;while&quot; loop gets.</p> <h3>Foreach Loops</h3>
<p>The &quot;foreach&quot; loop iterates over a normal list value and sets the scalar variable VAR to be each element of the list in turn. If the variable is preceded with the keyword &quot;my&quot;, then it is lexically scoped, and is therefore visible only within the loop. Otherwise, the variable is implicitly local to the loop and regains its former value upon exiting the loop. If the variable was previously declared with &quot;my&quot;, it uses that variable instead of the global one, but it's still localized to the loop. This implicit localization occurs <i>only</i> for non C-style loops.</p>
<p>The &quot;foreach&quot; keyword is actually a synonym for the &quot;for&quot; keyword, so you can use either. If VAR is omitted, $_ is set to each value.</p>
<p>If any element of LIST is an lvalue, you can modify it by modifying VAR inside the loop. Conversely, if any element of LIST is NOT an lvalue, any attempt to modify that element will fail. In other words, the &quot;foreach&quot; loop index variable is an implicit alias for each item in the list that you're looping over.</p>
<p>If any part of LIST is an array, &quot;foreach&quot; will get very confused if you add or remove elements within the loop body, for example with &quot;splice&quot;. So don't do that.</p>
<p>&quot;foreach&quot; probably won't do what you expect if VAR is a tied or other special variable. Don't do that either.</p>
<p>As of Perl 5.22, there is an experimental variant of this loop that accepts a variable preceded by a backslash for VAR, in which case the items in the LIST must be references. The backslashed variable will become an alias to each referenced item in the LIST, which must be of the correct type. The variable needn't be a scalar in this case, and the backslash may be followed by &quot;my&quot;. To use this form, you must enable the &quot;refaliasing&quot; feature via &quot;use feature&quot;. (See feature. See also &quot;Assigning to References&quot; in perlref.)</p>
<p>As of Perl 5.36, you can iterate over multiple values at a time. You can only iterate with lexical scalars as the iterator variables - unlike list assignment, it's not possible to use &quot;undef&quot; to signify a value that isn't wanted. This is a limitation of the current implementation, and might be changed in the future.</p>
<p>If the size of the LIST is not an exact multiple of the number of iterator variables, then on the last iteration the &quot;excess&quot; iterator variables are aliases to &quot;undef&quot;, as if the LIST had &quot;, undef&quot; appended as many times as needed for its length to become an exact multiple. This happens whether LIST is a literal LIST or an array - i.e. arrays are not extended if their size is not a multiple of the iteration size, consistent with iterating an array one-at-a-time. As these padding elements are not lvalues, attempting to modify them will fail, consistent with the behaviour when iterating a list with literal &quot;undef&quot;s. If this is not the behaviour you desire, then before the loop starts either explicitly extend your array to be an exact multiple, or explicitly throw an exception.</p>
<p>Examples:</p>

<pre>    for (@ary) { s/foo/bar/ }
    for my $elem (@elements) {
        $elem *= 2;
    }
    for $count (reverse(1..10), &quot;BOOM&quot;) {
        print $count, &quot;\n&quot;;
        sleep(1);
    }
    for (1..15) { print &quot;Merry Christmas\n&quot;; }
    foreach $item (split(/:[\\\n:]*/, $ENV{TERMCAP})) {
        print &quot;Item: $item\n&quot;;
    }
    use feature &quot;refaliasing&quot;;
    no warnings &quot;experimental::refaliasing&quot;;
    foreach \my %hash (@array_of_hash_references) {
        # do something with each %hash
    }
    foreach my ($foo, $bar, $baz) (@list) {
        # do something three-at-a-time
    }
    foreach my ($key, $value) (%hash) {
        # iterate over the hash
        # The hash is immediately copied to a flat list before the loop
        # starts. The list contains copies of keys but aliases of values.
        # This is the same behaviour as for $var (%hash) {...}
    }
</pre>
<p>Here's how a C programmer might code up a particular algorithm in Perl:</p>

<pre>    for (my $i = 0; $i &lt; @ary1; $i++) {
        for (my $j = 0; $j &lt; @ary2; $j++) {
            if ($ary1[$i] &gt; $ary2[$j]) {
                last; # can't go to outer :-(
            }
            $ary1[$i] += $ary2[$j];
        }
        # this is where that last takes me
    }
</pre>
<p>Whereas here's how a Perl programmer more comfortable with the idiom might do it:</p>

<pre>    OUTER: for my $wid (@ary1) {
    INNER:   for my $jet (@ary2) {
                next OUTER if $wid &gt; $jet;
                $wid += $jet;
             }
          }
</pre>
<p>See how much easier this is? It's cleaner, safer, and faster. It's cleaner because it's less noisy. It's safer because if code gets added between the inner and outer loops later on, the new code won't be accidentally executed. The &quot;next&quot; explicitly iterates the other loop rather than merely terminating the inner one. And it's faster because Perl executes a &quot;foreach&quot; statement more rapidly than it would the equivalent C-style &quot;for&quot; loop.</p>
<p>Perceptive Perl hackers may have noticed that a &quot;for&quot; loop has a return value, and that this value can be captured by wrapping the loop in a &quot;do&quot; block. The reward for this discovery is this cautionary advice: The return value of a &quot;for&quot; loop is unspecified and may change without notice. Do not rely on it.</p> <h3>Try Catch Exception Handling</h3>
<p>The &quot;try&quot;/&quot;catch&quot; syntax provides control flow relating to exception handling. The &quot;try&quot; keyword introduces a block which will be executed when it is encountered, and the &quot;catch&quot; block provides code to handle any exception that may be thrown by the first.</p>
<p>This syntax must first be enabled with &quot;use feature 'try'&quot;.</p>

<pre>    use feature 'try';
    try {
        my $x = call_a_function();
        $x &lt; 100 or die &quot;Too big&quot;;
        send_output($x);
    }
    catch ($e) {
        warn &quot;Unable to output a value; $e&quot;;
    }
    print &quot;Finished\n&quot;;
</pre>
<p>Here, the body of the &quot;catch&quot; block (i.e. the &quot;warn&quot; statement) will be executed if the initial block invokes the conditional &quot;die&quot;, or if either of the functions it invokes throws an uncaught exception. The &quot;catch&quot; block can inspect the $e lexical variable in this case to see what the exception was. If no exception was thrown then the &quot;catch&quot; block does not happen. In either case, execution will then continue from the following statement - in this example the &quot;print&quot;.</p>
<p>The &quot;catch&quot; keyword must be immediately followed by a variable declaration in parentheses, which introduces a new variable visible to the body of the subsequent block. Inside the block this variable will contain the exception value that was thrown by the code in the &quot;try&quot; block. It is not necessary to use the &quot;my&quot; keyword to declare this variable; this is implied (similar as it is for subroutine signatures).</p>
<p>Both the &quot;try&quot; and the &quot;catch&quot; blocks are permitted to contain control-flow expressions, such as &quot;return&quot;, &quot;goto&quot;, or &quot;next&quot;/&quot;last&quot;/&quot;redo&quot;. In all cases they behave as expected without warnings. In particular, a &quot;return&quot; expression inside the &quot;try&quot; block will make its entire containing function return - this is in contrast to its behaviour inside an &quot;eval&quot; block, where it would only make that block return.</p>
<p>Like other control-flow syntax, &quot;try&quot; and &quot;catch&quot; will yield the last evaluated value when placed as the final statement in a function or a &quot;do&quot; block. This permits the syntax to be used to create a value. In this case remember not to use the &quot;return&quot; expression, or that will cause the containing function to return.</p>

<pre>    my $value = do {
        try {
            get_thing(@args);
        }
        catch ($e) {
            warn &quot;Unable to get thing - $e&quot;;
            $DEFAULT_THING;
        }
    };
</pre>
<p>As with other control-flow syntax, &quot;try&quot; blocks are not visible to caller() (just as for example, &quot;while&quot; or &quot;foreach&quot; loops are not). Successive levels of the &quot;caller&quot; result can see subroutine calls and &quot;eval&quot; blocks, because those affect the way that &quot;return&quot; would work. Since &quot;try&quot; blocks do not intercept &quot;return&quot;, they are not of interest to &quot;caller&quot;.</p>
<p>The &quot;try&quot; and &quot;catch&quot; blocks may optionally be followed by a third block introduced by the &quot;finally&quot; keyword. This third block is executed after the rest of the construct has finished.</p>

<pre>    try {
        call_a_function();
    }
    catch ($e) {
        warn &quot;Unable to call; $e&quot;;
    }
    finally {
        print &quot;Finished\n&quot;;
    }
</pre>
<p>The &quot;finally&quot; block is equivalent to using a &quot;defer&quot; block and will be invoked in the same situations; whether the &quot;try&quot; block completes successfully, throws an exception, or transfers control elsewhere by using &quot;return&quot;, a loop control, or &quot;goto&quot;.</p>
<p>Unlike the &quot;try&quot; and &quot;catch&quot; blocks, a &quot;finally&quot; block is not permitted to &quot;return&quot;, &quot;goto&quot; or use any loop controls. The final expression value is ignored, and does not affect the return value of the containing function even if it is placed last in the function.</p>
<p>Use of this &quot;finally&quot; block syntax is currently experimental and will emit a warning in the &quot;experimental::try&quot; category.</p> <h3>Basic BLOCKs</h3>
<p>A BLOCK by itself (labeled or not) is semantically equivalent to a loop that executes once. Thus you can use any of the loop control statements in it to leave or restart the block. (Note that this is <i>NOT</i> true in &quot;eval{}&quot;, &quot;sub{}&quot;, or, contrary to popular belief, &quot;do{}&quot; blocks, which do <i>NOT</i> count as loops.) The &quot;continue&quot; block is optional.</p>
<p>The BLOCK construct can be used to emulate case structures.</p>

<pre>    SWITCH: {
        if (/^abc/) { $abc = 1; last SWITCH; }
        if (/^def/) { $def = 1; last SWITCH; }
        if (/^xyz/) { $xyz = 1; last SWITCH; }
        $nothing = 1;
    }
</pre>
<p>You'll also find that &quot;foreach&quot; loop used to create a topicalizer and a switch:</p>

<pre>    SWITCH:
    for ($var) {
        if (/^abc/) { $abc = 1; last SWITCH; }
        if (/^def/) { $def = 1; last SWITCH; }
        if (/^xyz/) { $xyz = 1; last SWITCH; }
        $nothing = 1;
    }
</pre>
<p>Such constructs are quite frequently used, both because older versions of Perl had no official &quot;switch&quot; statement, and also because the new version described immediately below remains experimental and can sometimes be confusing.</p> <h3>defer blocks</h3>
<p>A block prefixed by the &quot;defer&quot; modifier provides a section of code which runs at a later time during scope exit.</p>
<p>A &quot;defer&quot; block can appear at any point where a regular block or other statement is permitted. If the flow of execution reaches this statement, the body of the block is stored for later, but not invoked immediately. When the flow of control leaves the containing block for any reason, this stored block is executed on the way past. It provides a means of deferring execution until a later time. This acts similarly to syntax provided by some other languages, often using keywords named &quot;try / finally&quot;.</p>
<p>This syntax is available since Perl 5.36 if enabled by the &quot;defer&quot; named feature, and is currently experimental. If experimental warnings are enabled it will emit a warning when used.</p>

<pre>    use feature 'defer';
    {
        say &quot;This happens first&quot;;
        defer { say &quot;This happens last&quot;; }
        say &quot;And this happens inbetween&quot;;
    }
</pre>
<p>If multiple &quot;defer&quot; blocks are contained in a single scope, they are executed in LIFO order; the last one reached is the first one executed.</p>
<p>The code stored by the &quot;defer&quot; block will be invoked when control leaves its containing block due to regular fallthrough, explicit &quot;return&quot;, exceptions thrown by &quot;die&quot; or propagated by functions called by it, &quot;goto&quot;, or any of the loop control statements &quot;next&quot;, &quot;last&quot; or &quot;redo&quot;.</p>
<p>If the flow of control does not reach the &quot;defer&quot; statement itself then its body is not stored for later execution. (This is in direct contrast to the code provided by an &quot;END&quot; phaser block, which is always enqueued by the compiler, regardless of whether execution ever reached the line it was given on.)</p>

<pre>    use feature 'defer';
    {
        defer { say &quot;This will run&quot;; }
        return;
        defer { say &quot;This will not&quot;; }
    }
</pre>
<p>Exceptions thrown by code inside a &quot;defer&quot; block will propagate to the caller in the same way as any other exception thrown by normal code.</p>
<p>If the &quot;defer&quot; block is being executed due to a thrown exception and throws another one it is not specified what happens, beyond that the caller will definitely receive an exception.</p>
<p>Besides throwing an exception, a &quot;defer&quot; block is not permitted to otherwise alter the control flow of its surrounding code. In particular, it may not cause its containing function to &quot;return&quot;, nor may it &quot;goto&quot; a label, or control a containing loop using &quot;next&quot;, &quot;last&quot; or &quot;redo&quot;. These constructions are however, permitted entirely within the body of the &quot;defer&quot;.</p>

<pre>    use feature 'defer';
    {
        defer {
            foreach ( 1 .. 5 ) {
                last if $_ == 3;     # this is permitted
            }
        }
    }
    {
        foreach ( 6 .. 10 ) {
            defer {
                last if $_ == 8;     # this is not
            }
        }
    }
</pre> <h3>Switch Statements</h3>
<p>The &quot;switch&quot; feature is discouraged for new code and is retained for backward compatibility.</p>
<p>Starting from Perl 5.10.1 (well, 5.10.0, but it didn't work right), you can say</p>

<pre>    use feature &quot;switch&quot;;
</pre>
<p>to enable the switch feature. This is loosely based on an old version of a Raku proposal, but it no longer resembles the Raku construct. You also get the switch feature whenever you declare that your code prefers to run under a version of Perl between 5.10 and 5.34. For example:</p>

<pre>    use v5.14;
</pre>
<p>Under the &quot;switch&quot; feature, Perl gains the keywords &quot;given&quot;, &quot;when&quot;, &quot;default&quot;, &quot;continue&quot;, and &quot;break&quot;. Starting from Perl 5.16, one can prefix the switch keywords with &quot;CORE::&quot; to access the feature without a &quot;use feature&quot; statement. The keywords &quot;given&quot; and &quot;when&quot; are analogous to &quot;switch&quot; and &quot;case&quot; in other languages -- though &quot;continue&quot; is not -- so the code in the previous section could be rewritten as</p>

<pre>    use v5.10.1;
    for ($var) {
        when (/^abc/) { $abc = 1 }
        when (/^def/) { $def = 1 }
        when (/^xyz/) { $xyz = 1 }
        default       { $nothing = 1 }
    }
</pre>
<p>The &quot;foreach&quot; is another way to set a topicalizer. If you wish to use &quot;given&quot;, that could be written like this:</p>

<pre>    use v5.10.1;
    given ($var) {
        when (/^abc/) { $abc = 1 }
        when (/^def/) { $def = 1 }
        when (/^xyz/) { $xyz = 1 }
        default       { $nothing = 1 }
    }
</pre>
<p>As of 5.14, that can also be written this way:</p>

<pre>    use v5.14;
    for ($var) {
        $abc = 1 when /^abc/;
        $def = 1 when /^def/;
        $xyz = 1 when /^xyz/;
        default { $nothing = 1 }
    }
</pre>
<p>Or if you don't care to play it safe, like this:</p>

<pre>    use v5.14;
    given ($var) {
        $abc = 1 when /^abc/;
        $def = 1 when /^def/;
        $xyz = 1 when /^xyz/;
        default { $nothing = 1 }
    }
</pre>
<p>The arguments to &quot;given&quot; and &quot;when&quot; are in scalar context, and &quot;given&quot; assigns the $_ variable its topic value.</p>
<p>Exactly what the <i>EXPR</i> argument to &quot;when&quot; does is hard to describe precisely, but in general, it tries to guess what you want done. Sometimes it is interpreted as &quot;$_ ~~ <i>EXPR</i>&quot;, and sometimes it is not. It also behaves differently when lexically enclosed by a &quot;given&quot; block than it does when dynamically enclosed by a &quot;foreach&quot; loop. The rules are far too difficult to understand to be described here. See &quot;Experimental Details on given and when&quot; later on.</p>
<p>Due to an unfortunate bug in how &quot;given&quot; was implemented between Perl 5.10 and 5.16, under those implementations the version of $_ governed by &quot;given&quot; is merely a lexically scoped copy of the original, not a dynamically scoped alias to the original, as it would be if it were a &quot;foreach&quot; or under both the original and the current Raku language specification. This bug was fixed in Perl 5.18 (and lexicalized $_ itself was removed in Perl 5.24).</p>
<p>If your code still needs to run on older versions, stick to &quot;foreach&quot; for your topicalizer and you will be less unhappy.</p> <h3>Goto</h3>
<p>Although not for the faint of heart, Perl does support a &quot;goto&quot; statement. There are three forms: &quot;goto&quot;-LABEL, &quot;goto&quot;-EXPR, and &quot;goto&quot;-&amp;NAME. A loop's LABEL is not actually a valid target for a &quot;goto&quot;; it's just the name of the loop.</p>
<p>The &quot;goto&quot;-LABEL form finds the statement labeled with LABEL and resumes execution there. It may not be used to go into any construct that requires initialization, such as a subroutine or a &quot;foreach&quot; loop. It also can't be used to go into a construct that is optimized away. It can be used to go almost anywhere else within the dynamic scope, including out of subroutines, but it's usually better to use some other construct such as &quot;last&quot; or &quot;die&quot;. The author of Perl has never felt the need to use this form of &quot;goto&quot; (in Perl, that is--C is another matter).</p>
<p>The &quot;goto&quot;-EXPR form expects a label name, whose scope will be resolved dynamically. This allows for computed &quot;goto&quot;s per FORTRAN, but isn't necessarily recommended if you're optimizing for maintainability:</p>

<pre>    goto((&quot;FOO&quot;, &quot;BAR&quot;, &quot;GLARCH&quot;)[$i]);
</pre>
<p>The &quot;goto&quot;-&amp;NAME form is highly magical, and substitutes a call to the named subroutine for the currently running subroutine. This is used by AUTOLOAD() subroutines that wish to load another subroutine and then pretend that the other subroutine had been called in the first place (except that any modifications to @_ in the current subroutine are propagated to the other subroutine.) After the &quot;goto&quot;, not even caller() will be able to tell that this routine was called first.</p>
<p>In almost all cases like this, it's usually a far, far better idea to use the structured control flow mechanisms of &quot;next&quot;, &quot;last&quot;, or &quot;redo&quot; instead of resorting to a &quot;goto&quot;. For certain applications, the catch and throw pair of &quot;eval{}&quot; and <b>die()</b> for exception processing can also be a prudent approach.</p> <h3>The Ellipsis Statement</h3>
<p>Beginning in Perl 5.12, Perl accepts an ellipsis, &quot;&quot;...&quot;&quot;, as a placeholder for code that you haven't implemented yet. When Perl 5.12 or later encounters an ellipsis statement, it parses this without error, but if and when you should actually try to execute it, Perl throws an exception with the text &quot;Unimplemented&quot;:</p>

<pre>    use v5.12;
    sub unimplemented { ... }
    eval { unimplemented() };
    if ($@ =~ /^Unimplemented at /) {
        say &quot;I found an ellipsis!&quot;;
    }
</pre>
<p>You can only use the elliptical statement to stand in for a complete statement. Syntactically, &quot;&quot;...;&quot;&quot; is a complete statement, but, as with other kinds of semicolon-terminated statement, the semicolon may be omitted if &quot;&quot;...&quot;&quot; appears immediately before a closing brace. These examples show how the ellipsis works:</p>

<pre>    use v5.12;
    { ... }
    sub foo { ... }
    ...;
    eval { ... };
    sub somemeth {
        my $self = shift;
        ...;
    }
    $x = do {
        my $n;
        ...;
        say &quot;Hurrah!&quot;;
        $n;
    };
</pre>
<p>The elliptical statement cannot stand in for an expression that is part of a larger statement. These examples of attempts to use an ellipsis are syntax errors:</p>

<pre>    use v5.12;
    print ...;
    open(my $fh, &quot;&gt;&quot;, &quot;/dev/passwd&quot;) or ...;
    if ($condition &amp;&amp; ... ) { say &quot;Howdy&quot; };
    ... if $x &gt; $y;
    say &quot;Cromulent&quot; if ...;
    $flub = 5 + ...;
</pre>
<p>There are some cases where Perl can't immediately tell the difference between an expression and a statement. For instance, the syntax for a block and an anonymous hash reference constructor look the same unless there's something in the braces to give Perl a hint. The ellipsis is a syntax error if Perl doesn't guess that the &quot;{ ... }&quot; is a block. Inside your block, you can use a &quot;;&quot; before the ellipsis to denote that the &quot;{ ... }&quot; is a block and not a hash reference constructor.</p>
<p>Note: Some folks colloquially refer to this bit of punctuation as a &quot;yada-yada&quot; or &quot;triple-dot&quot;, but its true name is actually an ellipsis.</p> <h3>PODs: Embedded Documentation</h3>
<p>Perl has a mechanism for intermixing documentation with source code. While it's expecting the beginning of a new statement, if the compiler encounters a line that begins with an equal sign and a word, like this</p>

<pre>    =head1 Here There Be Pods!
</pre>
<p>Then that text and all remaining text up through and including a line beginning with &quot;=cut&quot; will be ignored. The format of the intervening text is described in perlpod.</p>
<p>This allows you to intermix your source code and your documentation text freely, as in</p>

<pre>    =item snazzle($)
    The snazzle() function will behave in the most spectacular
    form that you can possibly imagine, not even excepting
    cybernetic pyrotechnics.
    =cut back to the compiler, nuff of this pod stuff!
    sub snazzle($) {
        my $thingie = shift;
        .........
    }
</pre>
<p>Note that pod translators should look at only paragraphs beginning with a pod directive (it makes parsing easier), whereas the compiler actually knows to look for pod escapes even in the middle of a paragraph. This means that the following secret stuff will be ignored by both the compiler and the translators.</p>

<pre>    $x=3;
    =secret stuff
     warn &quot;Neither POD nor CODE!?&quot;
    =cut back
    print &quot;got $x\n&quot;;
</pre>
<p>You probably shouldn't rely upon the warn() being podded out forever. Not all pod translators are well-behaved in this regard, and perhaps the compiler will become pickier.</p>
<p>One may also use pod directives to quickly comment out a section of code.</p> <h3>Plain Old Comments (Not!)</h3>
<p>Perl can process line directives, much like the C preprocessor. Using this, one can control Perl's idea of filenames and line numbers in error or warning messages (especially for strings that are processed with eval()). The syntax for this mechanism is almost the same as for most C preprocessors: it matches the regular expression</p>

<pre>    # example: '# line 42 &quot;new_filename.plx&quot;'
    /^\#   \s*
      line \s+ (\d+)   \s*
      (?:\s(&quot;?)([^&quot;]+)\g2)? \s*
     $/x
</pre>
<p>with $1 being the line number for the next line, and $3 being the optional filename (specified with or without quotes). Note that no whitespace may precede the &quot;#&quot;, unlike modern C preprocessors.</p>
<p>There is a fairly obvious gotcha included with the line directive: Debuggers and profilers will only show the last source line to appear at a particular line number in a given file. Care should be taken not to cause line number collisions in code you'd like to debug later.</p>
<p>Here are some examples that you should be able to type into your command shell:</p>

<pre>    % perl
    # line 200 &quot;bzzzt&quot;
    # the '#' on the previous line must be the first char on line
    die 'foo';
    __END__
    foo at bzzzt line 201.
    % perl
    # line 200 &quot;bzzzt&quot;
    eval qq[\n#line 2001 &quot;&quot;\ndie 'foo']; print $@;
    __END__
    foo at - line 2001.
    % perl
    eval qq[\n#line 200 &quot;foo bar&quot;\ndie 'foo']; print $@;
    __END__
    foo at foo bar line 200.
    % perl
    # line 345 &quot;goop&quot;
    eval &quot;\n#line &quot; . __LINE__ . ' &quot;' . __FILE__ .&quot;\&quot;\ndie 'foo'&quot;;
    print $@;
    __END__
    foo at goop line 345.
</pre> <h3>Experimental Details on given and when</h3>
<p>As previously mentioned, the &quot;switch&quot; feature is considered highly experimental (it is also scheduled to be removed in perl 5.42.0); it is subject to change with little notice. In particular, &quot;when&quot; has tricky behaviours that are expected to change to become less tricky in the future. Do not rely upon its current (mis)implementation. Before Perl 5.18, &quot;given&quot; also had tricky behaviours that you should still beware of if your code must run on older versions of Perl.</p>
<p>Here is a longer example of &quot;given&quot;:</p>

<pre>    use feature &quot;:5.10&quot;;
    given ($foo) {
        when (undef) {
            say '$foo is undefined';
        }
        when (&quot;foo&quot;) {
            say '$foo is the string &quot;foo&quot;';
        }
        when ([1,3,5,7,9]) {
            say '$foo is an odd digit';
            continue; # Fall through
        }
        when ($_ &lt; 100) {
            say '$foo is numerically less than 100';
        }
        when (\&amp;complicated_check) {
            say 'a complicated check for $foo is true';
        }
        default {
            die q(I don't know what to do with $foo);
        }
    }
</pre>
<p>Before Perl 5.18, given(EXPR) assigned the value of <i>EXPR</i> to merely a lexically scoped <b><i>copy</i></b><i></i> (!) of $_, not a dynamically scoped alias the way &quot;foreach&quot; does. That made it similar to</p>

<pre>        do { my $_ = EXPR; ... }
</pre>
<p>except that the block was automatically broken out of by a successful &quot;when&quot; or an explicit &quot;break&quot;. Because it was only a copy, and because it was only lexically scoped, not dynamically scoped, you could not do the things with it that you are used to in a &quot;foreach&quot; loop. In particular, it did not work for arbitrary function calls if those functions might try to access $_. Best stick to &quot;foreach&quot; for that.</p>
<p>Most of the power comes from the implicit smartmatching that can sometimes apply. Most of the time, when(EXPR) is treated as an implicit smartmatch of $_, that is, &quot;$_ ~~ EXPR&quot;. (See &quot;Smartmatch Operator&quot; in perlop for more information on smartmatching.) But when <i>EXPR</i> is one of the 10 exceptional cases (or things like them) listed below, it is used directly as a boolean.</p>
<dl> 
<dt>1.</dt> 
<dd>A user-defined subroutine call or a method invocation.</dd> 
<dt>2.</dt> 
<dd>A regular expression match in the form of &quot;/REGEX/&quot;, &quot;$foo =~ /REGEX/&quot;, or &quot;$foo =~ EXPR&quot;. Also, a negated regular expression match in the form &quot;!/REGEX/&quot;, &quot;$foo !~ /REGEX/&quot;, or &quot;$foo !~ EXPR&quot;.</dd> 
<dt>3.</dt> 
<dd>A smart match that uses an explicit &quot;~~&quot; operator, such as &quot;EXPR ~~ EXPR&quot;. <p><b>NOTE:</b> You will often have to use &quot;$c ~~ $_&quot; because the default case uses &quot;$_ ~~ $c&quot; , which is frequently the opposite of what you want.</p> </dd> 
<dt>4.</dt> 
<dd>A boolean comparison operator such as &quot;$_ &lt; 10&quot; or &quot;$x eq &quot;abc&quot;&quot;. The relational operators that this applies to are the six numeric comparisons (&quot;&lt;&quot;, &quot;&gt;&quot;, &quot;&lt;=&quot;, &quot;&gt;=&quot;, &quot;==&quot;, and &quot;!=&quot;), and the six string comparisons (&quot;lt&quot;, &quot;gt&quot;, &quot;le&quot;, &quot;ge&quot;, &quot;eq&quot;, and &quot;ne&quot;).</dd> 
<dt>5.</dt> 
<dd>At least the three builtin functions defined(...), exists(...), and eof(...). We might someday add more of these later if we think of them.</dd> 
<dt>6.</dt> 
<dd>A negated expression, whether &quot;!(EXPR)&quot; or not(EXPR), or a logical exclusive-or, &quot;(EXPR1) xor (EXPR2)&quot;. The bitwise versions (&quot;~&quot; and &quot;^&quot;) are not included.</dd> 
<dt>7.</dt> 
<dd>A filetest operator, with exactly 4 exceptions: &quot;-s&quot;, &quot;-M&quot;, &quot;-A&quot;, and &quot;-C&quot;, as these return numerical values, not boolean ones. The &quot;-z&quot; filetest operator is not included in the exception list.</dd> 
<dt>8.</dt> 
<dd>The &quot;..&quot; and &quot;...&quot; flip-flop operators. Note that the &quot;...&quot; flip-flop operator is completely different from the &quot;...&quot; elliptical statement just described.</dd>
</dl>
<p>In those 8 cases above, the value of EXPR is used directly as a boolean, so no smartmatching is done. You may think of &quot;when&quot; as a smartsmartmatch.</p>
<p>Furthermore, Perl inspects the operands of logical operators to decide whether to use smartmatching for each one by applying the above test to the operands:</p>
<dl> 
<dt>9.</dt> 
<dd>If EXPR is &quot;EXPR1 &amp;&amp; EXPR2&quot; or &quot;EXPR1 and EXPR2&quot;, the test is applied <i>recursively</i> to both EXPR1 and EXPR2. Only if <i>both</i> operands also pass the test, <i>recursively</i>, will the expression be treated as boolean. Otherwise, smartmatching is used.</dd> 
<dt>10.</dt> 
<dd>If EXPR is &quot;EXPR1 || EXPR2&quot;, &quot;EXPR1 // EXPR2&quot;, or &quot;EXPR1 or EXPR2&quot;, the test is applied <i>recursively</i> to EXPR1 only (which might itself be a higher-precedence AND operator, for example, and thus subject to the previous rule), not to EXPR2. If EXPR1 is to use smartmatching, then EXPR2 also does so, no matter what EXPR2 contains. But if EXPR2 does not get to use smartmatching, then the second argument will not be either. This is quite different from the &quot;&amp;&amp;&quot; case just described, so be careful.</dd>
</dl>
<p>These rules are complicated, but the goal is for them to do what you want (even if you don't quite understand why they are doing it). For example:</p>

<pre>    when (/^\d+$/ &amp;&amp; $_ &lt; 75) { ... }
</pre>
<p>will be treated as a boolean match because the rules say both a regex match and an explicit test on $_ will be treated as boolean.</p>
<p>Also:</p>

<pre>    when ([qw(foo bar)] &amp;&amp; /baz/) { ... }
</pre>
<p>will use smartmatching because only <i>one</i> of the operands is a boolean: the other uses smartmatching, and that wins.</p>
<p>Further:</p>

<pre>    when ([qw(foo bar)] || /^baz/) { ... }
</pre>
<p>will use smart matching (only the first operand is considered), whereas</p>

<pre>    when (/^baz/ || [qw(foo bar)]) { ... }
</pre>
<p>will test only the regex, which causes both operands to be treated as boolean. Watch out for this one, then, because an arrayref is always a true value, which makes it effectively redundant. Not a good idea.</p>
<p>Tautologous boolean operators are still going to be optimized away. Don't be tempted to write</p>

<pre>    when (&quot;foo&quot; or &quot;bar&quot;) { ... }
</pre>
<p>This will optimize down to &quot;foo&quot;, so &quot;bar&quot; will never be considered (even though the rules say to use a smartmatch on &quot;foo&quot;). For an alternation like this, an array ref will work, because this will instigate smartmatching:</p>

<pre>    when ([qw(foo bar)] { ... }
</pre>
<p>This is somewhat equivalent to the C-style switch statement's fallthrough functionality (not to be confused with <i>Perl's</i> fallthrough functionality--see below), wherein the same block is used for several &quot;case&quot; statements.</p>
<p>Another useful shortcut is that, if you use a literal array or hash as the argument to &quot;given&quot;, it is turned into a reference. So given(@foo) is the same as given(\@foo), for example.</p>
<p>&quot;default&quot; behaves exactly like &quot;when(1 == 1)&quot;, which is to say that it always matches.</p>
<p><i>Breaking out</i></p>
<p>You can use the &quot;break&quot; keyword to break out of the enclosing &quot;given&quot; block. Every &quot;when&quot; block is implicitly ended with a &quot;break&quot;.</p>
<p><i>Fall-through</i></p>
<p>You can use the &quot;continue&quot; keyword to fall through from one case to the next immediate &quot;when&quot; or &quot;default&quot;:</p>

<pre>    given($foo) {
        when (/x/) { say '$foo contains an x'; continue }
        when (/y/) { say '$foo contains a y'            }
        default    { say '$foo does not contain a y'    }
    }
</pre>
<p><i>Return value</i></p>
<p>When a &quot;given&quot; statement is also a valid expression (for example, when it's the last statement of a block), it evaluates to:</p>
<ul> <li>An empty list as soon as an explicit &quot;break&quot; is encountered.</li> <li>The value of the last evaluated expression of the successful &quot;when&quot;/&quot;default&quot; clause, if there happens to be one.</li> <li>The value of the last evaluated expression of the &quot;given&quot; block if no condition is true.</li>
</ul>
<p>In both last cases, the last expression is evaluated in the context that was applied to the &quot;given&quot; block.</p>
<p>Note that, unlike &quot;if&quot; and &quot;unless&quot;, failed &quot;when&quot; statements always evaluate to an empty list.</p>

<pre>    my $price = do {
        given ($item) {
            when ([&quot;pear&quot;, &quot;apple&quot;]) { 1 }
            break when &quot;vote&quot;;      # My vote cannot be bought
            1e10  when /Mona Lisa/;
            &quot;unknown&quot;;
        }
    };
</pre>
<p>Currently, &quot;given&quot; blocks can't always be used as proper expressions. This may be addressed in a future version of Perl.</p>
<p><i>Switching in a loop</i></p>
<p>Instead of using given(), you can use a foreach() loop. For example, here's one way to count how many times a particular string occurs in an array:</p>

<pre>    use v5.10.1;
    my $count = 0;
    for (@array) {
        when (&quot;foo&quot;) { ++$count }
    }
    print &quot;\@array contains $count copies of 'foo'\n&quot;;
</pre>
<p>Or in a more recent version:</p>

<pre>    use v5.14;
    my $count = 0;
    for (@array) {
        ++$count when &quot;foo&quot;;
    }
    print &quot;\@array contains $count copies of 'foo'\n&quot;;
</pre>
<p>At the end of all &quot;when&quot; blocks, there is an implicit &quot;next&quot;. You can override that with an explicit &quot;last&quot; if you're interested in only the first match alone.</p>
<p>This doesn't work if you explicitly specify a loop variable, as in &quot;for $item (@array)&quot;. You have to use the default variable $_.</p>
<p><i>Differences from Raku</i></p>
<p>The Perl 5 smartmatch and &quot;given&quot;/&quot;when&quot; constructs are not compatible with their Raku analogues. The most visible difference and least important difference is that, in Perl 5, parentheses are required around the argument to given() and when() (except when this last one is used as a statement modifier). Parentheses in Raku are always optional in a control construct such as if(), while(), or when(); they can't be made optional in Perl 5 without a great deal of potential confusion, because Perl 5 would parse the expression</p>

<pre>    given $foo {
        ...
    }
</pre>
<p>as though the argument to &quot;given&quot; were an element of the hash %foo, interpreting the braces as hash-element syntax.</p>
<p>However, there are many, many other differences. For example, this works in Perl 5:</p>

<pre>    use v5.12;
    my @primary = (&quot;red&quot;, &quot;blue&quot;, &quot;green&quot;);
    if (@primary ~~ &quot;red&quot;) {
        say &quot;primary smartmatches red&quot;;
    }
    if (&quot;red&quot; ~~ @primary) {
        say &quot;red smartmatches primary&quot;;
    }
    say &quot;that's all, folks!&quot;;
</pre>
<p>But it doesn't work at all in Raku. Instead, you should use the (parallelizable) &quot;any&quot; operator:</p>

<pre>   if any(@primary) eq &quot;red&quot; {
       say &quot;primary smartmatches red&quot;;
   }
   if &quot;red&quot; eq any(@primary) {
       say &quot;red smartmatches primary&quot;;
   }
</pre>
<p>The table of smartmatches in &quot;Smartmatch Operator&quot; in perlop is not identical to that proposed by the Raku specification, mainly due to differences between Raku's and Perl 5's data models, but also because the Raku spec has changed since Perl 5 rushed into early adoption.</p>
<p>In Raku, when() will always do an implicit smartmatch with its argument, while in Perl 5 it is convenient (albeit potentially confusing) to suppress this implicit smartmatch in various rather loosely-defined situations, as roughly outlined above. (The difference is largely because Perl 5 does not have, even internally, a boolean type.)</p>
