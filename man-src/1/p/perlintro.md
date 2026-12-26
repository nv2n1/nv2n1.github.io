---

title: "perlintro(1)"
name: "perlintro"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perlintro/"
description: "perlintro – a brief introduction and overview of Perl"
---

<p>perlintro – a brief introduction and overview of Perl</p> <h2>DESCRIPTION</h2>
<p>This document is intended to give you a quick overview of the Perl programming language, along with pointers to further documentation. It is intended as a &quot;bootstrap&quot; guide for those who are new to the language, and provides just enough information for you to be able to read other peoples' Perl and understand roughly what it's doing, or write your own simple scripts.</p>
<p>This introductory document does not aim to be complete. It does not even aim to be entirely accurate. In some cases perfection has been sacrificed in the goal of getting the general idea across. You are <i>strongly</i> advised to follow this introduction with more information from the full Perl manual, the table of contents to which can be found in perltoc.</p>
<p>Throughout this document you'll see references to other parts of the Perl documentation. You can read that documentation using the &quot;perldoc&quot; command or whatever method you're using to read this document.</p>
<p>Throughout Perl's documentation, you'll find numerous examples intended to help explain the discussed features. Please keep in mind that many of them are code fragments rather than complete programs.</p>
<p>These examples often reflect the style and preference of the author of that piece of the documentation, and may be briefer than a corresponding line of code in a real program. Except where otherwise noted, you should assume that &quot;use strict&quot; and &quot;use warnings&quot; statements appear earlier in the &quot;program&quot;, and that any variables used have already been declared, even if those declarations have been omitted to make the example easier to read.</p>
<p>Do note that the examples have been written by many different authors over a period of several decades. Styles and techniques will therefore differ, although some effort has been made to not vary styles too widely in the same sections. Do not consider one style to be better than others - &quot;There's More Than One Way To Do It&quot; is one of Perl's mottos. After all, in your journey as a programmer, you are likely to encounter different styles.</p> <h3>What is Perl?</h3>
<p>Perl is a general-purpose programming language originally developed for text manipulation and now used for a wide range of tasks including system administration, web development, network programming, GUI development, and more.</p>
<p>The language is intended to be practical (easy to use, efficient, complete) rather than beautiful (tiny, elegant, minimal). Its major features are that it's easy to use, supports both procedural and object-oriented (OO) programming, has powerful built-in support for text processing, and has one of the world's most impressive collections of third-party modules.</p>
<p>Different definitions of Perl are given in perl, perlfaq1 and no doubt other places. From this we can determine that Perl is different things to different people, but that lots of people think it's at least worth writing about.</p> <h3>Running Perl programs</h3>
<p>To run a Perl program from the Unix command line:</p>

<pre> perl progname.pl
</pre>
<p>Alternatively, put this as the first line of your script:</p>

<pre> #!/usr/bin/env perl
</pre>
<p>... and run the script as <i>/path/to/script.pl</i>. Of course, it'll need to be executable first, so &quot;chmod 755 script.pl&quot; (under Unix).</p>
<p>(This start line assumes you have the <b>env</b> program. You can also put directly the path to your perl executable, like in &quot;#!/usr/bin/perl&quot;).</p>
<p>For more information, including instructions for other platforms such as Windows, read perlrun.</p> <h3>Safety net</h3>
<p>Perl by default is very forgiving. In order to make it more robust it is recommended to start every program with the following lines:</p>

<pre> #!/usr/bin/perl
 use strict;
 use warnings;
</pre>
<p>The two additional lines request from perl to catch various common problems in your code. They check different things so you need both. A potential problem caught by &quot;use strict;&quot; will cause your code to stop immediately when it is encountered, while &quot;use warnings;&quot; will merely give a warning (like the command-line switch <b>-w</b>) and let your code run. To read more about them, check their respective manual pages at strict and warnings.</p>
<p>A &quot;use v5.35&quot; (or higher) declaration will enable both &quot;strict&quot; and &quot;warnings&quot;:</p>

<pre>  #!/usr/bin/perl
  use v5.35;
</pre>
<p>In addition to enabling the &quot;strict&quot; and &quot;warnings&quot; pragmata, this declaration will also activate a &quot;feature bundle&quot;; a collection of named features that enable many of the more recent additions and changes to the language, as well as occasionally removing older features found to have been mistakes in design and discouraged.</p> <h3>Basic syntax overview</h3>
<p>A Perl script or program consists of one or more statements. These statements are simply written in the script in a straightforward fashion. There is no need to have a main() function or anything of that kind.</p>
<p>Perl statements end in a semi-colon:</p>

<pre> print &quot;Hello, world&quot;;
</pre>
<p>Comments start with a hash symbol and run to the end of the line</p>

<pre> # This is a comment
</pre>
<p>Whitespace is irrelevant:</p>

<pre> print
     &quot;Hello, world&quot;
     ;
</pre>
<p>... except inside quoted strings:</p>

<pre> # this would print with a linebreak in the middle
 print &quot;Hello
 world&quot;;
</pre>
<p>Double quotes or single quotes may be used around literal strings:</p>

<pre> print &quot;Hello, world&quot;;
 print 'Hello, world';
</pre>
<p>However, only double quotes &quot;interpolate&quot; variables and special characters such as newlines (&quot;\n&quot;):</p>

<pre> print &quot;Hello, $name\n&quot;;     # works fine
 print 'Hello, $name\n';     # prints $name\n literally
</pre>
<p>Numbers don't need quotes around them:</p>

<pre> print 42;
</pre>
<p>You can use parentheses for functions' arguments or omit them according to your personal taste. They are only required occasionally to clarify issues of precedence.</p>

<pre> print(&quot;Hello, world\n&quot;);
 print &quot;Hello, world\n&quot;;
</pre>
<p>More detailed information about Perl syntax can be found in perlsyn.</p> <h3>Perl variable types</h3>
<p>You may have noticed the strange character string &lt;$name&gt; above. That denotes a variable, which is generally pronounced as &quot;name&quot;. The dollar sign is called a &quot;sigil&quot;, and indicates that &quot;name&quot; is a variable. Unlike many other computer languages where variables are just strings of typically only alphabetic and numeric characters, all Perl variables are preceded by a sigil.</p>
<p>Perl has three main variable types: scalars, arrays, and hashes. The particular sigil used for a variable name indicates the type of that variable. We've already seen the dollar sign used as a sigil, $name. The dollar sign indicates this variable is a scalar.</p>
<dl> 
<dt>Scalars</dt> 
<dd>A scalar represents a single value:  <pre> my $animal = &quot;camel&quot;;
 my $answer = 42;
    </pre> <p>Scalar values can be strings, integers or floating point numbers, and Perl will automatically convert between them as required. You have to declare them using the &quot;my&quot; keyword the first time you use them. (This is one of the requirements of &quot;use strict;&quot;.)</p> <p>Scalar values can be used in various ways:</p>  <pre> print $animal;
 print &quot;The animal is $animal\n&quot;;
 print &quot;The square of $answer is &quot;, $answer * $answer, &quot;\n&quot;;
    </pre> <p>Perl defines a number of special scalars with short names, often single punctuation marks or digits. These variables are used for all kinds of purposes, and are documented in perlvar. The only one you need to know about for now is $_ which is the &quot;default variable&quot;. It's used as the default argument to a number of functions in Perl, and it's set implicitly by certain looping constructs.</p>  <pre> print;          # prints contents of $_ by default
    </pre> </dd> 
<dt>Arrays</dt> 
<dd>An array represents a list of values. A &quot;@&quot; sigil indicates a variable is an array:  <pre> my @animals = (&quot;camel&quot;, &quot;llama&quot;, &quot;owl&quot;);
 my @numbers = (23, 42, 69);
 my @mixed   = (&quot;camel&quot;, 42, 1.23);
    </pre> <p>Each of these arrays is an aggregation of individual values. And each value is actually a scalar.</p> <p>Arrays are zero-indexed. Here's how you get at the individual scalar elements in an array:</p>  <pre> print $animals[0];              # prints &quot;camel&quot;
 print $animals[1];              # prints &quot;llama&quot;
    </pre> <p>In Perl, scalars are always referenced with the &quot;$&quot; sigil. Thus we wrote $animals[0] above to get the 0th scalar variable inside the @animals array. The square brackets &quot;[...]&quot; indicate that it is an array that we are getting the value from. This is a major point of confusion for newcomers to Perl. When you are looking at a single value, you need to use &quot;$&quot;, even though that value is part of a larger aggregation.</p> <p>The special variable $#array tells you the index of the last element of an array:</p>  <pre> print $mixed[$#mixed];       # last element, prints 1.23
    </pre> <p>You might be tempted to use &quot;$#array + 1&quot; to tell you how many items there are in an array. Don't bother. As it happens, using @array where Perl expects to find a scalar value (&quot;in scalar context&quot;) will give you the number of elements in the array:</p>  <pre> if (@animals &lt; 5) { ... }
    </pre> <p>The elements we're getting from the array start with a &quot;$&quot; because we're getting just a single value out of the array; you ask for a scalar, you get a scalar.</p> <p>To get multiple values from an array:</p>  <pre> @animals[0,1];                 # gives (&quot;camel&quot;, &quot;llama&quot;);
 @animals[0..2];                # gives (&quot;camel&quot;, &quot;llama&quot;, &quot;owl&quot;);
 @animals[1..$#animals];        # gives all except the first element
    </pre> <p>This is called an &quot;array slice&quot;. We used the &quot;@&quot; sigil here because we want multiple values; &quot;$&quot; is reserved for referencing single values.</p> <p>You can do various useful things to lists:</p>  <pre> my @sorted    = sort @animals;
 my @backwards = reverse @numbers;
    </pre> <p>There are a couple of special arrays too, such as @ARGV (the command line arguments to your script) and @_ (the arguments passed to a subroutine). These are documented in perlvar.</p> </dd> 
<dt>Hashes</dt> 
<dd>A hash represents a set of key/value pairs. A &quot;%&quot; sigil indicates a variable is a hash:  <pre> my %fruit_color = (&quot;apple&quot;, &quot;red&quot;, &quot;banana&quot;, &quot;yellow&quot;);
    </pre> <p>You can use whitespace and the &quot;=&gt;&quot; operator to lay them out more nicely:</p>  <pre> my %fruit_color = (
     apple  =&gt; &quot;red&quot;,
     banana =&gt; &quot;yellow&quot;,
     lime   =&gt; &quot;green&quot;,
 );
    </pre> <p>To get at hash elements:</p>  <pre> $fruit_color{&quot;apple&quot;};           # gives &quot;red&quot;
    </pre> <p>Note again the use of the &quot;$&quot; sigil to access a single hash element. The curly braces &quot;{...}&quot; indicate that it is an hash that we are getting the value from.</p> <p>And we can get multiple values using a slice</p>  <pre>    my @non_red = @fruit_color{&quot;banana&quot;, &quot;lime&quot;};
    print $non_red[0], &quot;\n&quot;;    # yellow
    print $non_red[1], &quot;\n&quot;;    # green
    </pre> <p>Note again that multiple values use the sigil &quot;@&quot;, and single ones use &quot;$&quot;.</p> <p>You can get at lists of the keys and values with keys() and values().</p>  <pre> my @fruits = keys %fruit_color;
 my @colors = values %fruit_color;
    </pre> <p>Hashes have no particular internal order, though you can sort the keys and loop through them.</p> <p>Just like special scalars and arrays, there are also special hashes. The most well known of these is %ENV which contains environment variables. Read all about it (and other special variables) in perlvar.</p> </dd>
</dl>
<p>Scalars, arrays and hashes are documented more fully in perldata.</p>
<p>Note that $name, @name, and %name are three different variables. It can be confusing to use the same alphanumerics to represent different variables, but in some situations it might be clarifying; one such could be to use $name to represent the particular element currently of interest within the array @name. The naming choice is yours; the Perl interpreter doesn't care. When multiple variables have the same name, using square brackets versus curly braces tells the interpreter which one is meant.</p>
<p>More complex data types can be constructed using references, which allow you to build lists and hashes within lists and hashes.</p>
<p>A reference is a scalar value and can refer to any other Perl data type. So by storing a reference as the value of an array or hash element, you can easily create lists and hashes within lists and hashes. The following example shows a 2 level hash of hash structure using anonymous hash references.</p>

<pre> my $variables = {
     scalar  =&gt;  {
                  description =&gt; &quot;single item&quot;,
                  sigil =&gt; '$',
                 },
     array   =&gt;  {
                  description =&gt; &quot;ordered list of items&quot;,
                  sigil =&gt; '@',
                 },
     hash    =&gt;  {
                  description =&gt; &quot;key/value pairs&quot;,
                  sigil =&gt; '%',
                 },
 };
 print &quot;Scalars begin with a $variables-&gt;{'scalar'}-&gt;{'sigil'}\n&quot;;
</pre>
<p>Exhaustive information on the topic of references can be found in perlreftut, perllol, perlref and perldsc.</p> <h3>Variable scoping</h3>
<p>Throughout the previous section all the examples have used the syntax:</p>

<pre> my $var = &quot;value&quot;;
</pre>
<p>The &quot;my&quot; is actually not required; you could just use:</p>

<pre> $var = &quot;value&quot;;
</pre>
<p>However, the above usage will create global variables throughout your program, which is bad programming practice. &quot;my&quot; creates lexically scoped variables instead. The variables are scoped to the block (i.e. a bunch of statements surrounded by curly-braces) in which they are defined.</p>

<pre> my $x = &quot;foo&quot;;
 my $some_condition = 1;
 if ($some_condition) {
     my $y = &quot;bar&quot;;
     print $x;           # prints &quot;foo&quot;
     print $y;           # prints &quot;bar&quot;
 }
 print $x;               # prints &quot;foo&quot;
 print $y;               # prints nothing; $y has fallen out of scope
</pre>
<p>Using &quot;my&quot; in combination with a &quot;use strict;&quot; at the top of your Perl scripts means that the interpreter will pick up certain common programming errors. For instance, in the example above, the final &quot;print $y&quot; would cause a compile-time error and prevent you from running the program. Using &quot;strict&quot; is highly recommended.</p> <h3>Conditional and looping constructs</h3>
<p>Perl has most of the usual conditional and looping constructs.</p>
<p>The conditions can be any Perl expression. See the list of operators in the next section for information on comparison and boolean logic operators, which are commonly used in conditional statements.</p>
<dl> 
<dt>if</dt> 
<dd> <pre> if ( condition ) {
     ...
 } elsif ( other condition ) {
     ...
 } else {
     ...
 }
    </pre> <p>There's also a negated version of it:</p>  <pre> unless ( condition ) {
     ...
 }
    </pre> <p>This is provided as a more readable version of &quot;if (!<i>condition</i>)&quot;.</p> <p>Note that the braces are required in Perl, even if you've only got one line in the block. However, there is a clever way of making your one-line conditional blocks more English like:</p>  <pre> # the traditional way
 if ($zippy) {
     print &quot;Yow!&quot;;
 }
 # the Perlish post-condition way
 print &quot;Yow!&quot; if $zippy;
 print &quot;We have no bananas&quot; unless $bananas;
    </pre> </dd> 
<dt>while</dt> 
<dd> <pre> while ( condition ) {
     ...
 }
    </pre> <p>There's also a negated version, for the same reason we have &quot;unless&quot;:</p>  <pre> until ( condition ) {
     ...
 }
    </pre> <p>You can also use &quot;while&quot; in a post-condition:</p>  <pre> print &quot;LA LA LA\n&quot; while 1;          # loops forever
    </pre> </dd> 
<dt>for</dt> 
<dd>Exactly like C:  <pre> for ($i = 0; $i &lt;= $max; $i++) {
     ...
 }
    </pre> <p>The C style for loop is rarely needed in Perl since Perl provides the more friendly list scanning &quot;foreach&quot; loop.</p> </dd> 
<dt>foreach</dt> 
<dd> <pre> foreach (@array) {
     print &quot;This element is $_\n&quot;;
 }
 print $list[$_] foreach 0 .. $max;
 # you don't have to use the default $_ either...
 foreach my $key (keys %hash) {
     print &quot;The value of $key is $hash{$key}\n&quot;;
 }
    </pre> <p>The &quot;foreach&quot; keyword is actually a synonym for the &quot;for&quot; keyword. See &quot;&quot;Foreach Loops&quot; in perlsyn&quot;.</p> </dd>
</dl>
<p>For more detail on looping constructs (and some that weren't mentioned in this overview) see perlsyn.</p> <h3>Builtin operators and functions</h3>
<p>Perl comes with a wide selection of builtin functions. Some of the ones we've already seen include &quot;print&quot;, &quot;sort&quot; and &quot;reverse&quot;. A list of them is given at the start of perlfunc and you can easily read about any given function by using &quot;perldoc -f <i>functionname</i>&quot;.</p>
<p>Perl operators are documented in full in perlop, but here are a few of the most common ones:</p>
<dl> 
<dt>Arithmetic</dt> 
<dd> <pre> +   addition
 -   subtraction
 *   multiplication
 /   division
    </pre> </dd> 
<dt>Numeric comparison</dt> 
<dd> <pre> ==  equality
 !=  inequality
 &lt;   less than
 &gt;   greater than
 &lt;=  less than or equal
 &gt;=  greater than or equal
    </pre> </dd> 
<dt>String comparison</dt> 
<dd> <pre> eq  equality
 ne  inequality
 lt  less than
 gt  greater than
 le  less than or equal
 ge  greater than or equal
    </pre> <p>(Why do we have separate numeric and string comparisons? Because we don't have special variable types, and Perl needs to know whether to sort numerically (where 99 is less than 100) or alphabetically (where 100 comes before 99).</p> </dd> 
<dt>Boolean logic</dt> 
<dd> <pre> &amp;&amp;  and
 ||  or
 !   not
    </pre> <p>(&quot;and&quot;, &quot;or&quot; and &quot;not&quot; aren't just in the above table as descriptions of the operators. They're also supported as operators in their own right. They're more readable than the C-style operators, but have different precedence to &quot;&amp;&amp;&quot; and friends. Check perlop for more detail.)</p> </dd> 
<dt>Miscellaneous</dt> 
<dd> <pre> =   assignment
 .   string concatenation
 x   string multiplication (repeats strings)
 ..  range operator (creates a list of numbers or strings)
    </pre> </dd>
</dl>
<p>Many operators can be combined with a &quot;=&quot; as follows:</p>

<pre> $x += 1;        # same as $x = $x + 1
 $x -= 1;        # same as $x = $x - 1
 $x .= &quot;\n&quot;;     # same as $x = $x . &quot;\n&quot;;
</pre> <h3>Files and I/O</h3>
<p>You can open a file for input or output using the open() function. It's documented in extravagant detail in perlfunc and perlopentut, but in short:</p>

<pre> open(my $in,  &quot;&lt;&quot;,  &quot;input.txt&quot;)  or die &quot;Can't open input.txt: $!&quot;;
 open(my $out, &quot;&gt;&quot;,  &quot;output.txt&quot;) or die &quot;Can't open output.txt: $!&quot;;
 open(my $log, &quot;&gt;&gt;&quot;, &quot;my.log&quot;)     or die &quot;Can't open my.log: $!&quot;;
</pre>
<p>You can read from an open filehandle using the &quot;&lt;&gt;&quot; operator. In scalar context it reads a single line from the filehandle, and in list context it reads the whole file in, assigning each line to an element of the list:</p>

<pre> my $line  = &lt;$in&gt;;
 my @lines = &lt;$in&gt;;
</pre>
<p>Reading in the whole file at one time is called slurping. It can be useful but it may be a memory hog. Most text file processing can be done a line at a time with Perl's looping constructs.</p>
<p>The &quot;&lt;&gt;&quot; operator is most often seen in a &quot;while&quot; loop:</p>

<pre> while (&lt;$in&gt;) {     # assigns each line in turn to $_
     print &quot;Just read in this line: $_&quot;;
 }
</pre>
<p>We've already seen how to print to standard output using print(). However, print() can also take an optional first argument specifying which filehandle to print to:</p>

<pre> print STDERR &quot;This is your final warning.\n&quot;;
 print $out $record;
 print $log $logmessage;
</pre>
<p>When you're done with your filehandles, you should close() them (though to be honest, Perl will clean up after you if you forget):</p>

<pre> close $in or die &quot;$in: $!&quot;;
</pre> <h3>Regular expressions</h3>
<p>Perl's regular expression support is both broad and deep, and is the subject of lengthy documentation in perlrequick, perlretut, and elsewhere. However, in short:</p>
<dl> 
<dt>Simple matching</dt> 
<dd> <pre> if (/foo/)       { ... }  # true if $_ contains &quot;foo&quot;
 if ($x =~ /foo/) { ... }  # true if $x contains &quot;foo&quot;
    </pre> <p>The &quot;//&quot; matching operator is documented in perlop. It operates on $_ by default, or can be bound to another variable using the &quot;=~&quot; binding operator (also documented in perlop).</p> </dd> 
<dt>Simple substitution</dt> 
<dd> <pre> s/foo/bar/;               # replaces foo with bar in $_
 $x =~ s/foo/bar/;         # replaces foo with bar in $x
 $x =~ s/foo/bar/g;        # replaces ALL INSTANCES of foo with bar
                           # in $x
    </pre> <p>The &quot;s///&quot; substitution operator is documented in perlop.</p> </dd> 
<dt>More complex regular expressions</dt> 
<dd>You don't just have to match on fixed strings. In fact, you can match on just about anything you could dream of by using more complex regular expressions. These are documented at great length in perlre, but for the meantime, here's a quick cheat sheet:  <pre> .                   a single character
 \s                  a whitespace character (space, tab, newline, ...)
 \S                  non-whitespace character
 \d                  a digit (0-9)
 \D                  a non-digit
 \w                  a word character (a-z, A-Z, 0-9, _)
 \W                  a non-word character
 [aeiou]             matches a single character in the given set
 [^aeiou]            matches a single character outside the given
                     set
 (foo|bar|baz)       matches any of the alternatives specified
 ^                   start of string
 $                   end of string
    </pre> <p>Note that in the above, &quot;$&quot; doesn't match a dollar sign. Similarly &quot;.&quot;, &quot;\&quot;, &quot;[&quot;, &quot;]&quot;, &quot;(&quot;, &quot;)&quot;, and &quot;^&quot; don't match the characters you might expect. These are called &quot;metacharacters&quot;. In contrast, the characters &quot;a&quot;, &quot;e&quot;, &quot;i&quot;, &quot;o&quot;, and &quot;u&quot;, for example, are not metacharacters. They match themselves literally. Metacharacters normally match something that isn't their literal value. There are a few more metacharacters than the ones above. Some quantifier ones are given below, and the full list is in &quot;Metacharacters&quot; in perlre.</p> <p>To make a metacharacter match its literal value, you &quot;escape&quot; (or &quot;quote&quot;) it, by preceding it with a backslash. Hence, &quot;\$&quot; does match a dollar sign, and &quot;\\&quot; matches a literal backslash.</p> <p>Note also that above, the string &quot;\s&quot;, for example, doesn't match a backslash followed by the letter &quot;s&quot;. In this case, preceding the non-metacharacter &quot;s&quot; with a backslash turns it into something that doesn't match its literal value. Such a sequence is called an &quot;escape sequence&quot;. perlrebackslash documents all of the current ones.</p> <p>A warning is raised if you escape a character that isn't a metacharacter and isn't part of a currently defined escape sequence.</p> <p>You can specify how many of the previous thing you want to match on by using quantifiers (where &quot;thing&quot; means one of: a literal character, one of the constructs listed above, or a group of either of them in parentheses).</p>  <pre> *                   zero or more of the previous thing
 +                   one or more of the previous thing
 ?                   zero or one of the previous thing
 {3}                 matches exactly 3 of the previous thing
 {3,6}               matches between 3 and 6 of the previous thing
 {3,}                matches 3 or more of the previous thing
    </pre> <p>Some brief examples:</p>  <pre> /^\d+/              string starts with one or more digits
 /^$/                nothing in the string (start and end are
                     adjacent)
 /(\d\s){3}/         three digits, each followed by a whitespace
                     character (eg &quot;3 4 5 &quot;)
 /(a.)+/             matches a string in which every odd-numbered
                     letter is a (eg &quot;abacadaf&quot;)
 # This loop reads from STDIN, and prints non-blank lines:
 while (&lt;&gt;) {
     next if /^$/;
     print;
 }
    </pre> </dd> 
<dt>Parentheses for capturing</dt> 
<dd>As well as grouping, parentheses serve a second purpose. They can be used to capture the results of parts of the regexp match for later use. The results end up in $1, $2 and so on.  <pre> # a cheap and nasty way to break an email address up into parts
 if ($email =~ /([^@]+)@(.+)/) {
     print &quot;Username is $1\n&quot;;
     print &quot;Hostname is $2\n&quot;;
 }
    </pre> </dd> 
<dt>Other regexp features</dt> 
<dd>Perl regexps also support backreferences, lookaheads, and all kinds of other complex details. Read all about them in perlrequick, perlretut, and perlre.</dd>
</dl> <h3>Writing subroutines</h3>
<p>Writing subroutines is easy:</p>

<pre> sub logger {
    my $logmessage = shift;
    open my $logfile, &quot;&gt;&gt;&quot;, &quot;my.log&quot; or die &quot;Could not open my.log: $!&quot;;
    print $logfile $logmessage;
 }
</pre>
<p>Now we can use the subroutine just as any other built-in function:</p>

<pre> logger(&quot;We have a logger subroutine!&quot;);
</pre>
<p>What's that &quot;shift&quot;? Well, the arguments to a subroutine are available to us as a special array called @_ (see perlvar for more on that). The default argument to the &quot;shift&quot; function just happens to be @_. So &quot;my $logmessage = shift;&quot; shifts the first item off the list of arguments and assigns it to $logmessage.</p>
<p>We can manipulate @_ in other ways too:</p>

<pre> my ($logmessage, $priority) = @_;       # common
 my $logmessage = $_[0];                 # uncommon, and ugly
</pre>
<p>Subroutines can also return values:</p>

<pre> sub square {
     my $num = shift;
     my $result = $num * $num;
     return $result;
 }
</pre>
<p>Then use it like:</p>

<pre> $sq = square(8);
</pre>
<p>For more information on writing subroutines, see perlsub.</p> <h3>OO Perl</h3>
<p>OO Perl is relatively simple and is implemented using references which know what sort of object they are based on Perl's concept of packages. However, OO Perl is largely beyond the scope of this document. Read perlootut and perlobj.</p>
<p>As a beginning Perl programmer, your most common use of OO Perl will be in using third-party modules, which are documented below.</p> <h3>Using Perl modules</h3>
<p>Perl modules provide a range of features to help you avoid reinventing the wheel, and can be downloaded from CPAN &lt;https://www.cpan.org/&gt;. A number of popular modules are included with the Perl distribution itself.</p>
<p>Categories of modules range from text manipulation to network protocols to database integration to graphics. A categorized list of modules is also available from CPAN.</p>
<p>To learn how to install modules you download from CPAN, read perlmodinstall.</p>
<p>To learn how to use a particular module, use &quot;perldoc <i>Module::Name</i>&quot;. Typically you will want to &quot;use <i>Module::Name</i>&quot;, which will then give you access to exported functions or an OO interface to the module.</p>
<p>perlfaq contains questions and answers related to many common tasks, and often provides suggestions for good CPAN modules to use.</p>
<p>perlmod describes Perl modules in general. perlmodlib lists the modules which came with your Perl installation.</p>
<p>If you feel the urge to write Perl modules, perlnewmod will give you good advice.</p> <h2>AUTHOR</h2>
<p>Kirrily &quot;Skud&quot; Robert &lt;skud@cpan.org&gt;</p>
