---
title: "B::Deparse(3)"
name: "b-deparse"
section: "3"
letter: "b"
url: "/docs/linux/man/3-b-deparse/"
description: "B::Deparse – Perl compiler backend to produce perl code"
---

<p>B::Deparse – Perl compiler backend to produce perl code</p> <h2>SYNOPSIS</h2>
<pre><code>perl -MO=Deparse[,-d][,-fFILE][,-p][,-q][,-l]
[,-sLETTERS][,-xLEVEL] prog.pl</code></pre><h2>DESCRIPTION</h2>
<p>B::Deparse is a backend module for the Perl compiler that generates perl source code, based on the internal compiled structure that perl itself creates after parsing a program. The output of B::Deparse won't be exactly the same as the original source, since perl doesn't keep track of comments or whitespace, and there isn't a one-to-one correspondence between perl's syntactical constructions and their compiled form, but it will often be close. When you use the <b>-p</b> option, the output also includes parentheses even when they are not required by precedence, which can make it easy to see if perl is parsing your expressions the way you intended.</p>
<p>While B::Deparse goes to some lengths to try to figure out what your original program was doing, some parts of the language can still trip it up; it still fails even on some parts of Perl's own test suite. If you encounter a failure other than the most common ones described in the BUGS section below, you can help contribute to B::Deparse's ongoing development by submitting a bug report with a small example.</p> <h2>OPTIONS</h2>
<p>As with all compiler backend options, these must follow directly after the '-MO=Deparse', separated by a comma but not any white space.</p>
<dl> 
<dt><b>-d</b></dt> 
<dd>Output data values (when they appear as constants) using Data::Dumper. Without this option, B::Deparse will use some simple routines of its own for the same purpose. Currently, Data::Dumper is better for some kinds of data (such as complex structures with sharing and self-reference) while the built-in routines are better for others (such as odd floating-point values).</dd> 
<dt><b>-f</b><i>FILE</i></dt> 
<dd>Normally, B::Deparse deparses the main code of a program, and all the subs defined in the same file. To include subs defined in other files, pass the <b>-f</b> option with the filename. You can pass the <b>-f</b> option several times, to include more than one secondary file. (Most of the time you don't want to use it at all.) You can also use this option to include subs which are defined in the scope of a <b>#line</b> directive with two parameters.</dd> 
<dt><b>-l</b></dt> 
<dd>Add '#line' declarations to the output based on the line and file locations of the original code.</dd> 
<dt><b>-p</b></dt> 
<dd>Print extra parentheses. Without this option, B::Deparse includes parentheses in its output only when they are needed, based on the structure of your program. With <b>-p</b>, it uses parentheses (almost) whenever they would be legal. This can be useful if you are used to LISP, or if you want to see how perl parses your input. If you say  <pre>    if ($var &amp; 0x7f == 65) {print &quot;Gimme an A!&quot;}
    print ($which ? $a : $b), &quot;\n&quot;;
    $name = $ENV{USER} or &quot;Bob&quot;;
    </pre> <p>&quot;B::Deparse,-p&quot; will print</p>  <pre>    if (($var &amp; 0)) {
        print('Gimme an A!')
    };
    (print(($which ? $a : $b)), '???');
    (($name = $ENV{'USER'}) or '???')
    </pre> <p>which probably isn't what you intended (the '???' is a sign that perl optimized away a constant value).</p> </dd> 
<dt><b>-P</b></dt> 
<dd>Disable prototype checking. With this option, all function calls are deparsed as if no prototype was defined for them. In other words,  <pre>    perl -MO=Deparse,-P -e 'sub foo (\@) { 1 } foo @x'
    </pre> <p>will print</p>  <pre>    sub foo (\@) {
        1;
    }
    &amp;foo(\@x);
    </pre> <p>making clear how the parameters are actually passed to &quot;foo&quot;.</p> </dd> 
<dt><b>-q</b></dt> 
<dd>Expand double-quoted strings into the corresponding combinations of concatenation, uc, ucfirst, lc, lcfirst, quotemeta, and join. For instance, print  <pre>    print &quot;Hello, $world, @ladies, \u$gentlemen\E, \u\L$me!&quot;;
    </pre> <p>as</p>  <pre>    print 'Hello, ' . $world . ', ' . join($&quot;, @ladies) . ', '
          . ucfirst($gentlemen) . ', ' . ucfirst(lc $me . '!');
    </pre> <p>Note that the expanded form represents the way perl handles such constructions internally -- this option actually turns off the reverse translation that B::Deparse usually does. On the other hand, note that &quot;$x = &quot;$y&quot;&quot; is not the same as &quot;$x = $y&quot;: the former makes the value of $y into a string before doing the assignment.</p> </dd> 
<dt><b>-s</b><i>LETTERS</i></dt> 
<dd>Tweak the style of B::Deparse's output. The letters should follow directly after the 's', with no space or punctuation. The following options are available:</dd>
</dl> <dl> 
<dt><b>C</b></dt> 
<dd>Cuddle &quot;elsif&quot;, &quot;else&quot;, and &quot;continue&quot; blocks. For example, print  <pre>    if (...) {
         ...
    } else {
         ...
    }
    </pre> <p>instead of</p>  <pre>    if (...) {
         ...
    }
    else {
         ...
    }
    </pre> <p>The default is not to cuddle.</p> </dd> 
<dt><b>i</b><i>NUMBER</i></dt> 
<dd>Indent lines by multiples of <i>NUMBER</i> columns. The default is 4 columns.</dd> 
<dt><b>T</b></dt> 
<dd>Use tabs for each 8 columns of indent. The default is to use only spaces. For instance, if the style options are <b>-si4T</b>, a line that's indented 3 times will be preceded by one tab and four spaces; if the options were <b>-si8T</b>, the same line would be preceded by three tabs.</dd> 
<dt><b>v</b><i>STRING</i><b>.</b></dt> 
<dd>Print <i>STRING</i> for the value of a constant that can't be determined because it was optimized away (mnemonic: this happens when a constant is used in <b>v</b>oid context). The end of the string is marked by a period. The string should be a valid perl expression, generally a constant. Note that unless it's a number, it probably needs to be quoted, and on a command line quotes need to be protected from the shell. Some conventional values include 0, 1, 42, '', 'foo', and 'Useless use of constant omitted' (which may need to be <b>-sv&quot;'Useless use of constant omitted'.&quot;</b> or something similar depending on your shell). The default is '???'. If you're using B::Deparse on a module or other file that's require'd, you shouldn't use a value that evaluates to false, since the customary true constant at the end of a module will be in void context when the file is compiled as a main program.</dd>
</dl> 
<dl> 
<dt><b>-x</b><i>LEVEL</i></dt> 
<dd>Expand conventional syntax constructions into equivalent ones that expose their internal operation. <i>LEVEL</i> should be a digit, with higher values meaning more expansion. As with <b>-q</b>, this actually involves turning off special cases in B::Deparse's normal operations. <p>If <i>LEVEL</i> is at least 3, &quot;for&quot; loops will be translated into equivalent while loops with continue blocks; for instance</p>  <pre>    for ($i = 0; $i &lt; 10; ++$i) {
        print $i;
    }
    </pre> <p>turns into</p>  <pre>    $i = 0;
    while ($i &lt; 10) {
        print $i;
    } continue {
        ++$i
    }
    </pre> <p>Note that in a few cases this translation can't be perfectly carried back into the source code -- if the loop's initializer declares a my variable, for instance, it won't have the correct scope outside of the loop.</p> <p>If <i>LEVEL</i> is at least 5, &quot;use&quot; declarations will be translated into &quot;BEGIN&quot; blocks containing calls to &quot;require&quot; and &quot;import&quot;; for instance,</p>  <pre>    use strict 'refs';
    </pre> <p>turns into</p>  <pre>    sub BEGIN {
        require strict;
        do {
            'strict'-&gt;import('refs')
        };
    }
    </pre> <p>If <i>LEVEL</i> is at least 7, &quot;if&quot; statements will be translated into equivalent expressions using &quot;&amp;&amp;&quot;, &quot;?:&quot; and &quot;do {}&quot;; for instance</p>  <pre>    print 'hi' if $nice;
    if ($nice) {
        print 'hi';
    }
    if ($nice) {
        print 'hi';
    } else {
        print 'bye';
    }
    </pre> <p>turns into</p>  <pre>    $nice and print 'hi';
    $nice and do { print 'hi' };
    $nice ? do { print 'hi' } : do { print 'bye' };
    </pre> <p>Long sequences of elsifs will turn into nested ternary operators, which B::Deparse doesn't know how to indent nicely.</p> </dd>
</dl> <h2>USING B::Deparse AS A MODULE</h2> <h3>Synopsis</h3>
<pre>    use B::Deparse;
    $deparse = B::Deparse-&gt;new(&quot;-p&quot;, &quot;-sC&quot;);
    $body = $deparse-&gt;coderef2text(\&amp;func);
    eval &quot;sub func $body&quot;; # the inverse operation
</pre> <h3>Description</h3>
<p>B::Deparse can also be used on a sub-by-sub basis from other perl programs.</p> <h3>new</h3>
<pre>    $deparse = B::Deparse-&gt;new(OPTIONS)
</pre>
<p>Create an object to store the state of a deparsing operation and any options. The options are the same as those that can be given on the command line (see &quot;OPTIONS&quot;); options that are separated by commas after <b>-MO=Deparse</b> should be given as separate strings.</p> <h3>ambient_pragmas</h3>
<pre>    $deparse-&gt;ambient_pragmas(strict =&gt; 'all', '$[' =&gt; $[);
</pre>
<p>The compilation of a subroutine can be affected by a few compiler directives, <b>pragmas</b>. These are:</p>
<ul> <li>use strict;</li> <li>use warnings;</li> <li>Assigning to the special variable $[</li> <li>use integer;</li> <li>use bytes;</li> <li>use utf8;</li> <li>use re;</li>
</ul>
<p>Ordinarily, if you use B::Deparse on a subroutine which has been compiled in the presence of one or more of these pragmas, the output will include statements to turn on the appropriate directives. So if you then compile the code returned by coderef2text, it will behave the same way as the subroutine which you deparsed.</p>
<p>However, you may know that you intend to use the results in a particular context, where some pragmas are already in scope. In this case, you use the <b>ambient_pragmas</b> method to describe the assumptions you wish to make.</p>
<p>Not all of the options currently have any useful effect. See &quot;BUGS&quot; for more details.</p>
<p>The parameters it accepts are:</p>
<dl> 
<dt>strict</dt> 
<dd>Takes a string, possibly containing several values separated by whitespace. The special values &quot;all&quot; and &quot;none&quot; mean what you'd expect.  <pre>    $deparse-&gt;ambient_pragmas(strict =&gt; 'subs refs');
    </pre> </dd> 
<dt>$[</dt> 
<dd>Takes a number, the value of the array base $[. Obsolete: cannot be non-zero.</dd> 
<dt>bytes</dt> 
 
<dt>utf8</dt> 
 
<dt>integer</dt> 
<dd>If the value is true, then the appropriate pragma is assumed to be in the ambient scope, otherwise not.</dd> 
<dt>re</dt> 
<dd>Takes a string, possibly containing a whitespace-separated list of values. The values &quot;all&quot; and &quot;none&quot; are special. It's also permissible to pass an array reference here.  <pre>    $deparser-&gt;ambient_pragmas(re =&gt; 'eval');
    </pre> </dd> 
<dt>warnings</dt> 
<dd>Takes a string, possibly containing a whitespace-separated list of values. The values &quot;all&quot; and &quot;none&quot; are special, again. It's also permissible to pass an array reference here.  <pre>    $deparser-&gt;ambient_pragmas(warnings =&gt; [qw[void io]]);
    </pre> <p>If one of the values is the string &quot;FATAL&quot;, then all the warnings in that list will be considered fatal, just as with the <b>warnings</b> pragma itself. Should you need to specify that some warnings are fatal, and others are merely enabled, you can pass the <b>warnings</b> parameter twice:</p>  <pre>    $deparser-&gt;ambient_pragmas(
        warnings =&gt; 'all',
        warnings =&gt; [FATAL =&gt; qw/void io/],
    );
    </pre> <p>See warnings for more information about lexical warnings.</p> </dd> 
<dt>hint_bits</dt> 
 
<dt>warning_bits</dt> 
<dd>These two parameters are used to specify the ambient pragmas in the format used by the special variables $^H and ${^WARNING_BITS}. <p>They exist principally so that you can write code like:</p>  <pre>    { my ($hint_bits, $warning_bits);
    BEGIN {($hint_bits, $warning_bits) = ($^H, ${^WARNING_BITS})}
    $deparser-&gt;ambient_pragmas (
        hint_bits    =&gt; $hint_bits,
        warning_bits =&gt; $warning_bits,
        '$['         =&gt; 0 + $[
    ); }
    </pre> <p>which specifies that the ambient pragmas are exactly those which are in scope at the point of calling.</p> </dd> 
<dt>%^H</dt> 
<dd>This parameter is used to specify the ambient pragmas which are stored in the special hash %^H.</dd>
</dl> <h3>coderef2text</h3>
<pre>    $body = $deparse-&gt;coderef2text(\&amp;func)
    $body = $deparse-&gt;coderef2text(sub ($$) { ... })
</pre>
<p>Return source code for the body of a subroutine (a block, optionally preceded by a prototype in parens), given a reference to the sub. Because a subroutine can have no names, or more than one name, this method doesn't return a complete subroutine definition -- if you want to eval the result, you should prepend &quot;sub subname &quot;, or &quot;sub &quot; for an anonymous function constructor. Unless the sub was defined in the main:: package, the code will include a package declaration.</p> <h2>BUGS</h2>
<ul> <li>The only pragmas to be completely supported are: &quot;use warnings&quot;, &quot;use strict&quot;, &quot;use bytes&quot;, &quot;use integer&quot; and &quot;use feature&quot;. <p>Excepting those listed above, we're currently unable to guarantee that B::Deparse will produce a pragma at the correct point in the program. (Specifically, pragmas at the beginning of a block often appear right before the start of the block instead.) Since the effects of pragmas are often lexically scoped, this can mean that the pragma holds sway over a different portion of the program than in the input file.</p> </li> <li>In fact, the above is a specific instance of a more general problem: we can't guarantee to produce BEGIN blocks or &quot;use&quot; declarations in exactly the right place. So if you use a module which affects compilation (such as by over-riding keywords, overloading constants or whatever) then the output code might not work as intended.</li> <li>Some constants don't print correctly either with or without <b>-d</b>. For instance, neither B::Deparse nor Data::Dumper know how to print dual-valued scalars correctly, as in:  <pre>    use constant E2BIG =&gt; ($!=7); $y = E2BIG; print $y, 0+$y;
    use constant H =&gt; { &quot;#&quot; =&gt; 1 }; H-&gt;{&quot;#&quot;};
    </pre> </li> <li>An input file that uses source filtering probably won't be deparsed into runnable code, because it will still include the <b>use</b> declaration for the source filtering module, even though the code that is produced is already ordinary Perl which shouldn't be filtered again.</li> <li>Optimized-away statements are rendered as '???'. This includes statements that have a compile-time side-effect, such as the obscure  <pre>    my $x if 0;
    </pre> <p>which is not, consequently, deparsed correctly.</p>  <pre>    foreach my $i (@_) { 0 }
  =&gt;
    foreach my $i (@_) { '???' }
    </pre> </li> <li>Lexical (my) variables declared in scopes external to a subroutine appear in coderef2text output text as package variables. This is a tricky problem, as perl has no native facility for referring to a lexical variable defined within a different scope, although PadWalker is a good start. <p>See also Data::Dump::Streamer, which combines B::Deparse and PadWalker to serialize closures properly.</p> </li> <li>There are probably many more bugs on non-ASCII platforms (EBCDIC).</li>
</ul> <h2>AUTHOR</h2>
<p>Stephen McCamant &lt;smcc@CSUA.Berkeley.EDU&gt;, based on an earlier version by Malcolm Beattie &lt;mbeattie@sable.ox.ac.uk&gt;, with contributions from Gisle Aas, James Duncan, Albert Dvornik, Robin Houston, Dave Mitchell, Hugo van der Sanden, Gurusamy Sarathy, Nick Ing-Simmons, and Rafael Garcia-Suarez.</p>
