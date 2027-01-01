---
title: "Text::Template(3)"
name: "text-template"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-template/"
description: "Text::Template – Expand template text with embedded Perl"
---

<p>Text::Template – Expand template text with embedded Perl</p> <h2>VERSION</h2>
<p>version 1.61</p> <h2>SYNOPSIS</h2>
<pre><code> use Text::Template;
 $template = Text::Template-&gt;new(TYPE =&gt; 'FILE',  SOURCE =&gt; 'filename.tmpl');
 $template = Text::Template-&gt;new(TYPE =&gt; 'ARRAY', SOURCE =&gt; [ ... ] );
 $template = Text::Template-&gt;new(TYPE =&gt; 'FILEHANDLE', SOURCE =&gt; $fh );
 $template = Text::Template-&gt;new(TYPE =&gt; 'STRING', SOURCE =&gt; '...' );
 $template = Text::Template-&gt;new(PREPEND =&gt; q{use strict;}, ...);
 # Use a different template file syntax:
 $template = Text::Template-&gt;new(DELIMITERS =&gt; [$open, $close], ...);
 $recipient = 'King';
 $text = $template-&gt;fill_in();  # Replaces `{$recipient}' with `King'
 print $text;
 $T::recipient = 'Josh';
 $text = $template-&gt;fill_in(PACKAGE =&gt; T);
 # Pass many variables explicitly
 $hash = { recipient =&gt; 'Abed-Nego',
           friends =&gt; [ 'me', 'you' ],
           enemies =&gt; { loathsome =&gt; 'Saruman',
                        fearsome =&gt; 'Sauron' },
         };
 $text = $template-&gt;fill_in(HASH =&gt; $hash, ...);
 # $recipient is Abed-Nego,
 # @friends is ( 'me', 'you' ),
 # %enemies is ( loathsome =&gt; ..., fearsome =&gt; ... )
 # Call &amp;callback in case of programming errors in template
 $text = $template-&gt;fill_in(BROKEN =&gt; \&amp;callback, BROKEN_ARG =&gt; $ref, ...);
 # Evaluate program fragments in Safe compartment with restricted permissions
 $text = $template-&gt;fill_in(SAFE =&gt; $compartment, ...);
 # Print result text instead of returning it
 $success = $template-&gt;fill_in(OUTPUT =&gt; \*FILEHANDLE, ...);
 # Parse template with different template file syntax:
 $text = $template-&gt;fill_in(DELIMITERS =&gt; [$open, $close], ...);
 # Note that this is *faster* than using the default delimiters
 # Prepend specified perl code to each fragment before evaluating:
 $text = $template-&gt;fill_in(PREPEND =&gt; q{use strict 'vars';}, ...);
 use Text::Template 'fill_in_string';
 $text = fill_in_string( &lt;&lt;'EOM', PACKAGE =&gt; 'T', ...);
 Dear {$recipient},
 Pay me at once.
        Love, 
         G.V.
 EOM
 use Text::Template 'fill_in_file';
 $text = fill_in_file($filename, ...);
 # All templates will always have `use strict vars' attached to all fragments
 Text::Template-&gt;always_prepend(q{use strict 'vars';});</code></pre><h2>DESCRIPTION</h2>
<p>This is a library for generating form letters, building HTML pages, or filling in templates generally. A `template' is a piece of text that has little Perl programs embedded in it here and there. When you `fill in' a template, you evaluate the little programs and replace them with their values.</p>
<p>You can store a template in a file outside your program. People can modify the template without modifying the program. You can separate the formatting details from the main code, and put the formatting parts of the program into the template. That prevents code bloat and encourages functional separation.</p> <h3>Example</h3>
<p>Here's an example of a template, which we'll suppose is stored in the file &quot;formletter.tmpl&quot;:</p>

<pre>    Dear {$title} {$lastname},
    It has come to our attention that you are delinquent in your
    {$monthname[$last_paid_month]} payment.  Please remit
    ${sprintf(&quot;%.2f&quot;, $amount)} immediately, or your patellae may
    be needlessly endangered.
                    Love,
                    Mark &quot;Vizopteryx&quot; Dominus
</pre>
<p>The result of filling in this template is a string, which might look something like this:</p>

<pre>    Dear Mr. Smith,
    It has come to our attention that you are delinquent in your
    February payment.  Please remit
    $392.12 immediately, or your patellae may
    be needlessly endangered.
                    Love,
                    Mark &quot;Vizopteryx&quot; Dominus
</pre>
<p>Here is a complete program that transforms the example template into the example result, and prints it out:</p>

<pre>    use Text::Template;
    my $template = Text::Template-&gt;new(SOURCE =&gt; 'formletter.tmpl')
      or die &quot;Couldn't construct template: $Text::Template::ERROR&quot;;
    my @monthname = qw(January February March April May June
                       July August September October November December);
    my %vars = (title           =&gt; 'Mr.',
                firstname       =&gt; 'John',
                lastname        =&gt; 'Smith',
                last_paid_month =&gt; 1,   # February
                amount          =&gt; 392.12,
                monthname       =&gt; \@monthname);
    my $result = $template-&gt;fill_in(HASH =&gt; \%vars);
    if (defined $result) { print $result }
    else { die &quot;Couldn't fill in template: $Text::Template::ERROR&quot; }
</pre> <h3>Philosophy</h3>
<p>When people make a template module like this one, they almost always start by inventing a special syntax for substitutions. For example, they build it so that a string like &quot;%%VAR%%&quot; is replaced with the value of $VAR. Then they realize the need extra formatting, so they put in some special syntax for formatting. Then they need a loop, so they invent a loop syntax. Pretty soon they have a new little template language.</p>
<p>This approach has two problems: First, their little language is crippled. If you need to do something the author hasn't thought of, you lose. Second: Who wants to learn another language? You already know Perl, so why not use it?</p>
<p>&quot;Text::Template&quot; templates are programmed in <i>Perl</i>. You embed Perl code in your template, with &quot;{&quot; at the beginning and &quot;}&quot; at the end. If you want a variable interpolated, you write it the way you would in Perl. If you need to make a loop, you can use any of the Perl loop constructions. All the Perl built-in functions are available.</p> <h2>Details</h2> <h3>Template Parsing</h3>
<p>The &quot;Text::Template&quot; module scans the template source. An open brace &quot;{&quot; begins a program fragment, which continues until the matching close brace &quot;}&quot;. When the template is filled in, the program fragments are evaluated, and each one is replaced with the resulting value to yield the text that is returned.</p>
<p>A backslash &quot;\&quot; in front of a brace (or another backslash that is in front of a brace) escapes its special meaning. The result of filling out this template:</p>

<pre>    \{ The sum of 1 and 2 is {1+2}  \}
</pre>
<p>is</p>

<pre>    { The sum of 1 and 2 is 3  }
</pre>
<p>If you have an unmatched brace, &quot;Text::Template&quot; will return a failure code and a warning about where the problem is. Backslashes that do not precede a brace are passed through unchanged. If you have a template like this:</p>

<pre>    { &quot;String that ends in a newline.\n&quot; }
</pre>
<p>The backslash inside the string is passed through to Perl unchanged, so the &quot;\n&quot; really does turn into a newline. See the note at the end for details about the way backslashes work. Backslash processing is <i>not</i> done when you specify alternative delimiters with the &quot;DELIMITERS&quot; option. (See &quot;Alternative Delimiters&quot;, below.)</p>
<p>Each program fragment should be a sequence of Perl statements, which are evaluated the usual way. The result of the last statement executed will be evaluated in scalar context; the result of this statement is a string, which is interpolated into the template in place of the program fragment itself.</p>
<p>The fragments are evaluated in order, and side effects from earlier fragments will persist into later fragments:</p>

<pre>    {$x = @things; ''}The Lord High Chamberlain has gotten {$x}
    things for me this year.
    { $diff = $x - 17;
      $more = 'more'
      if ($diff == 0) {
        $diff = 'no';
      } elsif ($diff &lt; 0) {
        $more = 'fewer';
      }
      '';
    }
    That is {$diff} {$more} than he gave me last year.
</pre>
<p>The value of $x set in the first line will persist into the next fragment that begins on the third line, and the values of $diff and $more set in the second fragment will persist and be interpolated into the last line. The output will look something like this:</p>

<pre>    The Lord High Chamberlain has gotten 42
    things for me this year.
    That is 25 more than he gave me last year.
</pre>
<p>That is all the syntax there is.</p> <h3>The $OUT variable</h3>
<p>There is one special trick you can play in a template. Here is the motivation for it: Suppose you are going to pass an array, @items, into the template, and you want the template to generate a bulleted list with a header, like this:</p>

<pre>    Here is a list of the things I have got for you since 1907:
      * Ivory
      * Apes
      * Peacocks
      * ...
</pre>
<p>One way to do it is with a template like this:</p>

<pre>    Here is a list of the things I have got for you since 1907:
    { my $blist = '';
      foreach $i (@items) {
          $blist .= qq{  * $i\n};
      }
      $blist;
    }
</pre>
<p>Here we construct the list in a variable called $blist, which we return at the end. This is a little cumbersome. There is a shortcut.</p>
<p>Inside of templates, there is a special variable called $OUT. Anything you append to this variable will appear in the output of the template. Also, if you use $OUT in a program fragment, the normal behavior, of replacing the fragment with its return value, is disabled; instead the fragment is replaced with the value of $OUT. This means that you can write the template above like this:</p>

<pre>    Here is a list of the things I have got for you since 1907:
    { foreach $i (@items) {
        $OUT .= &quot;  * $i\n&quot;;
      }
    }
</pre>
<p>$OUT is reinitialized to the empty string at the start of each program fragment. It is private to &quot;Text::Template&quot;, so you can't use a variable named $OUT in your template without invoking the special behavior.</p> <h3>General Remarks</h3>
<p>All &quot;Text::Template&quot; functions return &quot;undef&quot; on failure, and set the variable $Text::Template::ERROR to contain an explanation of what went wrong. For example, if you try to create a template from a file that does not exist, $Text::Template::ERROR will contain something like:</p>

<pre>    Couldn't open file xyz.tmpl: No such file or directory
</pre> <h3>&quot;new&quot;</h3>
<pre>    $template = Text::Template-&gt;new( TYPE =&gt; ..., SOURCE =&gt; ... );
</pre>
<p>This creates and returns a new template object. &quot;new&quot; returns &quot;undef&quot; and sets $Text::Template::ERROR if it can't create the template object. &quot;SOURCE&quot; says where the template source code will come from. &quot;TYPE&quot; says what kind of object the source is.</p>
<p>The most common type of source is a file:</p>

<pre>    Text::Template-&gt;new( TYPE =&gt; 'FILE', SOURCE =&gt; $filename );
</pre>
<p>This reads the template from the specified file. The filename is opened with the Perl &quot;open&quot; command, so it can be a pipe or anything else that makes sense with &quot;open&quot;.</p>
<p>The &quot;TYPE&quot; can also be &quot;STRING&quot;, in which case the &quot;SOURCE&quot; should be a string:</p>

<pre>    Text::Template-&gt;new( TYPE =&gt; 'STRING',
                         SOURCE =&gt; &quot;This is the actual template!&quot; );
</pre>
<p>The &quot;TYPE&quot; can be &quot;ARRAY&quot;, in which case the source should be a reference to an array of strings. The concatenation of these strings is the template:</p>

<pre>    Text::Template-&gt;new( TYPE =&gt; 'ARRAY',
                             SOURCE =&gt; [ &quot;This is &quot;, &quot;the actual&quot;,
                                         &quot; template!&quot;,
                                       ]
                       );
</pre>
<p>The &quot;TYPE&quot; can be FILEHANDLE, in which case the source should be an open filehandle (such as you got from the &quot;FileHandle&quot; or &quot;IO::*&quot; packages, or a glob, or a reference to a glob). In this case &quot;Text::Template&quot; will read the text from the filehandle up to end-of-file, and that text is the template:</p>

<pre>    # Read template source code from STDIN:
    Text::Template-&gt;new ( TYPE =&gt; 'FILEHANDLE', 
                          SOURCE =&gt; \*STDIN  );
</pre>
<p>If you omit the &quot;TYPE&quot; attribute, it's taken to be &quot;FILE&quot;. &quot;SOURCE&quot; is required. If you omit it, the program will abort.</p>
<p>The words &quot;TYPE&quot; and &quot;SOURCE&quot; can be spelled any of the following ways:</p>

<pre>    TYPE     SOURCE
    Type     Source
    type     source
    -TYPE    -SOURCE
    -Type    -Source
    -type    -source
</pre>
<p>Pick a style you like and stick with it.</p>
<dl> 
<dt>&quot;DELIMITERS&quot;</dt> 
<dd>You may also add a &quot;DELIMITERS&quot; option. If this option is present, its value should be a reference to an array of two strings. The first string is the string that signals the beginning of each program fragment, and the second string is the string that signals the end of each program fragment. See &quot;Alternative Delimiters&quot;, below.</dd> 
<dt>&quot;ENCODING&quot;</dt> 
<dd>You may also add a &quot;ENCODING&quot; option. If this option is present, and the &quot;SOURCE&quot; is a &quot;FILE&quot;, then the data will be decoded from the given encoding using the Encode module. You can use any encoding that Encode recognizes. E.g.:  <pre>    Text::Template-&gt;new(
        TYPE     =&gt; 'FILE',
        ENCODING =&gt; 'UTF-8',
        SOURCE   =&gt; 'xyz.tmpl');
    </pre> </dd> 
<dt>&quot;UNTAINT&quot;</dt> 
<dd>If your program is running in taint mode, you may have problems if your templates are stored in files. Data read from files is considered 'untrustworthy', and taint mode will not allow you to evaluate the Perl code in the file. (It is afraid that a malicious person might have tampered with the file.) <p>In some environments, however, local files are trustworthy. You can tell &quot;Text::Template&quot; that a certain file is trustworthy by supplying &quot;UNTAINT =&gt; 1&quot; in the call to &quot;new&quot;. This will tell &quot;Text::Template&quot; to disable taint checks on template code that has come from a file, as long as the filename itself is considered trustworthy. It will also disable taint checks on template code that comes from a filehandle. When used with &quot;TYPE =&gt; 'string'&quot; or &quot;TYPE =&gt; 'array'&quot;, it has no effect.</p> <p>See perlsec for more complete information about tainting.</p> <p>Thanks to Steve Palincsar, Gerard Vreeswijk, and Dr. Christoph Baehr for help with this feature.</p> </dd> 
<dt>&quot;PREPEND&quot;</dt> 
<dd>This option is passed along to the &quot;fill_in&quot; call unless it is overridden in the arguments to &quot;fill_in&quot;. See &quot;PREPEND&quot; feature and using &quot;strict&quot; in templates&gt; below.</dd> 
<dt>&quot;BROKEN&quot;</dt> 
<dd>This option is passed along to the &quot;fill_in&quot; call unless it is overridden in the arguments to &quot;fill_in&quot;. See &quot;BROKEN&quot; below.</dd>
</dl> <h3>&quot;compile&quot;</h3>
<pre>    $template-&gt;compile()
</pre>
<p>Loads all the template text from the template's source, parses and compiles it. If successful, returns true; otherwise returns false and sets $Text::Template::ERROR. If the template is already compiled, it returns true and does nothing.</p>
<p>You don't usually need to invoke this function, because &quot;fill_in&quot; (see below) compiles the template if it isn't compiled already.</p>
<p>If there is an argument to this function, it must be a reference to an array containing alternative delimiter strings. See &quot;Alternative Delimiters&quot;, below.</p> <h3>&quot;fill_in&quot;</h3>
<pre>    $template-&gt;fill_in(OPTIONS);
</pre>
<p>Fills in a template. Returns the resulting text if successful. Otherwise, returns &quot;undef&quot; and sets $Text::Template::ERROR.</p>
<p>The <i>OPTIONS</i> are a hash, or a list of key-value pairs. You can write the key names in any of the six usual styles as above; this means that where this manual says &quot;PACKAGE&quot; (for example) you can actually use any of</p>

<pre>    PACKAGE Package package -PACKAGE -Package -package
</pre>
<p>Pick a style you like and stick with it. The all-lowercase versions may yield spurious warnings about</p>

<pre>    Ambiguous use of package =&gt; resolved to &quot;package&quot;
</pre>
<p>so you might like to avoid them and use the capitalized versions.</p>
<p>At present, there are eight legal options: &quot;PACKAGE&quot;, &quot;BROKEN&quot;, &quot;BROKEN_ARG&quot;, &quot;FILENAME&quot;, &quot;SAFE&quot;, &quot;HASH&quot;, &quot;OUTPUT&quot;, and &quot;DELIMITERS&quot;.</p>
<dl> 
<dt>&quot;PACKAGE&quot;</dt> 
<dd>&quot;PACKAGE&quot; specifies the name of a package in which the program fragments should be evaluated. The default is to use the package from which &quot;fill_in&quot; was called. For example, consider this template:  <pre>    The value of the variable x is {$x}.
    </pre> <p>If you use &quot;$template-&gt;fill_in(PACKAGE =&gt; 'R')&quot; , then the $x in the template is actually replaced with the value of $R::x. If you omit the &quot;PACKAGE&quot; option, $x will be replaced with the value of the $x variable in the package that actually called &quot;fill_in&quot;.</p> <p>You should almost always use &quot;PACKAGE&quot;. If you don't, and your template makes changes to variables, those changes will be propagated back into the main program. Evaluating the template in a private package helps prevent this. The template can still modify variables in your program if it wants to, but it will have to do so explicitly. See the section at the end on `Security'.</p> <p>Here's an example of using &quot;PACKAGE&quot;:</p>  <pre>    Your Royal Highness,
    Enclosed please find a list of things I have gotten
    for you since 1907:
    { foreach $item (@items) {
            $item_no++;
        $OUT .= &quot; $item_no. \u$item\n&quot;;
      }
    }
    Signed,
    Lord High Chamberlain
    </pre> <p>We want to pass in an array which will be assigned to the array @items. Here's how to do that:</p>  <pre>    @items = ('ivory', 'apes', 'peacocks', );
    $template-&gt;fill_in();
    </pre> <p>This is not very safe. The reason this isn't as safe is that if you had a variable named $item_no in scope in your program at the point you called &quot;fill_in&quot;, its value would be clobbered by the act of filling out the template. The problem is the same as if you had written a subroutine that used those variables in the same way that the template does. ($OUT is special in templates and is always safe.)</p> <p>One solution to this is to make the $item_no variable private to the template by declaring it with &quot;my&quot;. If the template does this, you are safe.</p> <p>But if you use the &quot;PACKAGE&quot; option, you will probably be safe even if the template does <i>not</i> declare its variables with &quot;my&quot;:</p>  <pre>    @Q::items = ('ivory', 'apes', 'peacocks', );
    $template-&gt;fill_in(PACKAGE =&gt; 'Q');
    </pre> <p>In this case the template will clobber the variable $Q::item_no, which is not related to the one your program was using.</p> <p>Templates cannot affect variables in the main program that are declared with &quot;my&quot;, unless you give the template references to those variables.</p> </dd> 
<dt>&quot;HASH&quot;</dt> 
<dd>You may not want to put the template variables into a package. Packages can be hard to manage: You can't copy them, for example. &quot;HASH&quot; provides an alternative. <p>The value for &quot;HASH&quot; should be a reference to a hash that maps variable names to values. For example,</p>  <pre>    $template-&gt;fill_in(
        HASH =&gt; {
            recipient =&gt; &quot;The King&quot;,
            items     =&gt; ['gold', 'frankincense', 'myrrh'],
            object    =&gt; \$self,
        }
    );
    </pre> <p>will fill out the template and use &quot;The King&quot; as the value of $recipient and the list of items as the value of @items. Note that we pass an array reference, but inside the template it appears as an array. In general, anything other than a simple string or number should be passed by reference.</p> <p>We also want to pass an object, which is in $self; note that we pass a reference to the object, &quot;\$self&quot; instead. Since we've passed a reference to a scalar, inside the template the object appears as $object.</p> <p>The full details of how it works are a little involved, so you might want to skip to the next section.</p> <p>Suppose the key in the hash is <i>key</i> and the value is <i>value</i>.</p> </dd>
</dl> <ul> <li>If the <i>value</i> is &quot;undef&quot;, then any variables named $key, @key, %key, etc., are undefined.</li> <li>If the <i>value</i> is a string or a number, then $key is set to that value in the template.</li> <li>For anything else, you must pass a reference. <p>If the <i>value</i> is a reference to an array, then @key is set to that array. If the <i>value</i> is a reference to a hash, then %key is set to that hash. Similarly if <i>value</i> is any other kind of reference. This means that</p>  <pre>    var =&gt; &quot;foo&quot;
    </pre> <p>and</p>  <pre>    var =&gt; \&quot;foo&quot;
    </pre> <p>have almost exactly the same effect. (The difference is that in the former case, the value is copied, and in the latter case it is aliased.)</p> </li> <li>In particular, if you want the template to get an object or any kind, you must pass a reference to it:  <pre>    $template-&gt;fill_in(HASH =&gt; { database_handle =&gt; \$dbh, ... });
    </pre> <p>If you do this, the template will have a variable $database_handle which is the database handle object. If you leave out the &quot;\&quot;, the template will have a hash %database_handle, which exposes the internal structure of the database handle object; you don't want that.</p> </li>
</ul> <p>Normally, the way this works is by allocating a private package, loading all the variables into the package, and then filling out the template as if you had specified that package. A new package is allocated each time. However, if you <i>also</i> use the &quot;PACKAGE&quot; option, &quot;Text::Template&quot; loads the variables into the package you specified, and they stay there after the call returns. Subsequent calls to &quot;fill_in&quot; that use the same package will pick up the values you loaded in.</p>
<p>If the argument of &quot;HASH&quot; is a reference to an array instead of a reference to a hash, then the array should contain a list of hashes whose contents are loaded into the template package one after the other. You can use this feature if you want to combine several sets of variables. For example, one set of variables might be the defaults for a fill-in form, and the second set might be the user inputs, which override the defaults when they are present:</p>

<pre>    $template-&gt;fill_in(HASH =&gt; [\%defaults, \%user_input]);
</pre>
<p>You can also use this to set two variables with the same name:</p>

<pre>    $template-&gt;fill_in(
        HASH =&gt; [
            { v =&gt; &quot;The King&quot; },
            { v =&gt; [1,2,3] }
        ]
    );
</pre>
<p>This sets $v to &quot;The King&quot; and @v to &quot;(1,2,3)&quot;.</p> <dl> 
<dt>&quot;BROKEN&quot;</dt> 
<dd>If any of the program fragments fails to compile or aborts for any reason, and you have set the &quot;BROKEN&quot; option to a function reference, &quot;Text::Template&quot; will invoke the function. This function is called the <i></i><i>&quot;BROKEN&quot;</i><i> function</i>. The &quot;BROKEN&quot; function will tell &quot;Text::Template&quot; what to do next. <p>If the &quot;BROKEN&quot; function returns &quot;undef&quot;, &quot;Text::Template&quot; will immediately abort processing the template and return the text that it has accumulated so far. If your function does this, it should set a flag that you can examine after &quot;fill_in&quot; returns so that you can tell whether there was a premature return or not.</p> <p>If the &quot;BROKEN&quot; function returns any other value, that value will be interpolated into the template as if that value had been the return value of the program fragment to begin with. For example, if the &quot;BROKEN&quot; function returns an error string, the error string will be interpolated into the output of the template in place of the program fragment that cased the error.</p> <p>If you don't specify a &quot;BROKEN&quot; function, &quot;Text::Template&quot; supplies a default one that returns something like</p>  <pre>    Program fragment delivered error ``Illegal division by 0 at
    template line 37''
    </pre> <p>(Note that the format of this message has changed slightly since version 1.31.) The return value of the &quot;BROKEN&quot; function is interpolated into the template at the place the error occurred, so that this template:</p>  <pre>    (3+4)*5 = { 3+4)*5 }
    </pre> <p>yields this result:</p>  <pre>    (3+4)*5 = Program fragment delivered error ``syntax error at template line 1''
    </pre> <p>If you specify a value for the &quot;BROKEN&quot; attribute, it should be a reference to a function that &quot;fill_in&quot; can call instead of the default function.</p> <p>&quot;fill_in&quot; will pass a hash to the &quot;broken&quot; function. The hash will have at least these three members:</p> </dd>
</dl> <dl> 
<dt>&quot;text&quot;</dt> 
<dd>The source code of the program fragment that failed</dd> 
<dt>&quot;error&quot;</dt> 
<dd>The text of the error message ($@) generated by eval. <p>The text has been modified to omit the trailing newline and to include the name of the template file (if there was one). The line number counts from the beginning of the template, not from the beginning of the failed program fragment.</p> </dd> 
<dt>&quot;lineno&quot;</dt> 
<dd>The line number of the template at which the program fragment began.</dd>
</dl> <p>There may also be an &quot;arg&quot; member. See &quot;BROKEN_ARG&quot;, below</p> <dl> 
<dt>&quot;BROKEN_ARG&quot;</dt> 
<dd>If you supply the &quot;BROKEN_ARG&quot; option to &quot;fill_in&quot;, the value of the option is passed to the &quot;BROKEN&quot; function whenever it is called. The default &quot;BROKEN&quot; function ignores the &quot;BROKEN_ARG&quot;, but you can write a custom &quot;BROKEN&quot; function that uses the &quot;BROKEN_ARG&quot; to get more information about what went wrong. <p>The &quot;BROKEN&quot; function could also use the &quot;BROKEN_ARG&quot; as a reference to store an error message or some other information that it wants to communicate back to the caller. For example:</p>  <pre>    $error = '';
    sub my_broken {
       my %args = @_;
       my $err_ref = $args{arg};
       ...
       $$err_ref = &quot;Some error message&quot;;
       return undef;
    }
    $template-&gt;fill_in(
        BROKEN     =&gt; \&amp;my_broken,
        BROKEN_ARG =&gt; \$error
    );
    if ($error) {
      die &quot;It didn't work: $error&quot;;
    }
    </pre> <p>If one of the program fragments in the template fails, it will call the &quot;BROKEN&quot; function, &quot;my_broken&quot;, and pass it the &quot;BROKEN_ARG&quot;, which is a reference to $error. &quot;my_broken&quot; can store an error message into $error this way. Then the function that called &quot;fill_in&quot; can see if &quot;my_broken&quot; has left an error message for it to find, and proceed accordingly.</p> </dd> 
<dt>&quot;FILENAME&quot;</dt> 
<dd>If you give &quot;fill_in&quot; a &quot;FILENAME&quot; option, then this is the file name that you loaded the template source from. This only affects the error message that is given for template errors. If you loaded the template from &quot;foo.txt&quot; for example, and pass &quot;foo.txt&quot; as the &quot;FILENAME&quot; parameter, errors will look like &quot;... at foo.txt line N&quot; rather than &quot;... at template line N&quot;. <p>Note that this does NOT have anything to do with loading a template from the given filename. See &quot;fill_in_file()&quot; for that.</p> <p>For example:</p>  <pre> my $template = Text::Template-&gt;new(
     TYPE   =&gt; 'string',
     SOURCE =&gt; 'The value is {1/0}');
 $template-&gt;fill_in(FILENAME =&gt; 'foo.txt') or die $Text::Template::ERROR;
    </pre> <p>will die with an error that contains</p>  <pre> Illegal division by zero at at foo.txt line 1
    </pre> </dd> 
<dt>&quot;SAFE&quot;</dt> 
<dd>If you give &quot;fill_in&quot; a &quot;SAFE&quot; option, its value should be a safe compartment object from the &quot;Safe&quot; package. All evaluation of program fragments will be performed in this compartment. See Safe for full details about such compartments and how to restrict the operations that can be performed in them. <p>If you use the &quot;PACKAGE&quot; option with &quot;SAFE&quot;, the package you specify will be placed into the safe compartment and evaluation will take place in that package as usual.</p> <p>If not, &quot;SAFE&quot; operation is a little different from the default. Usually, if you don't specify a package, evaluation of program fragments occurs in the package from which the template was invoked. But in &quot;SAFE&quot; mode the evaluation occurs inside the safe compartment and cannot affect the calling package. Normally, if you use &quot;HASH&quot; without &quot;PACKAGE&quot;, the hash variables are imported into a private, one-use-only package. But if you use &quot;HASH&quot; and &quot;SAFE&quot; together without &quot;PACKAGE&quot;, the hash variables will just be loaded into the root namespace of the &quot;Safe&quot; compartment.</p> </dd> 
<dt>&quot;OUTPUT&quot;</dt> 
<dd>If your template is going to generate a lot of text that you are just going to print out again anyway, you can save memory by having &quot;Text::Template&quot; print out the text as it is generated instead of making it into a big string and returning the string. If you supply the &quot;OUTPUT&quot; option to &quot;fill_in&quot;, the value should be a filehandle. The generated text will be printed to this filehandle as it is constructed. For example:  <pre>    $template-&gt;fill_in(OUTPUT =&gt; \*STDOUT, ...);
    </pre> <p>fills in the $template as usual, but the results are immediately printed to STDOUT. This may result in the output appearing more quickly than it would have otherwise.</p> <p>If you use &quot;OUTPUT&quot;, the return value from &quot;fill_in&quot; is still true on success and false on failure, but the complete text is not returned to the caller.</p> </dd> 
<dt>&quot;PREPEND&quot;</dt> 
<dd>You can have some Perl code prepended automatically to the beginning of every program fragment. See &quot;&quot;PREPEND&quot; feature and using &quot;strict&quot; in templates&quot; below.</dd> 
<dt>&quot;DELIMITERS&quot;</dt> 
<dd>If this option is present, its value should be a reference to a list of two strings. The first string is the string that signals the beginning of each program fragment, and the second string is the string that signals the end of each program fragment. See &quot;Alternative Delimiters&quot;, below. <p>If you specify &quot;DELIMITERS&quot; in the call to &quot;fill_in&quot;, they override any delimiters you set when you created the template object with &quot;new&quot;.</p> </dd>
</dl> <h2>Convenience Functions</h2> <h3>&quot;fill_this_in&quot;</h3>
<p>The basic way to fill in a template is to create a template object and then call &quot;fill_in&quot; on it. This is useful if you want to fill in the same template more than once.</p>
<p>In some programs, this can be cumbersome. &quot;fill_this_in&quot; accepts a string, which contains the template, and a list of options, which are passed to &quot;fill_in&quot; as above. It constructs the template object for you, fills it in as specified, and returns the results. It returns &quot;undef&quot; and sets $Text::Template::ERROR if it couldn't generate any results.</p>
<p>An example:</p>

<pre>    $Q::name = 'Donald';
    $Q::amount = 141.61;
    $Q::part = 'hyoid bone';
    $text = Text::Template-&gt;fill_this_in( &lt;&lt;'EOM', PACKAGE =&gt; Q);
    Dear {$name},
    You owe me \\${sprintf('%.2f', $amount)}.
    Pay or I will break your {$part}.
        Love,
        Grand Vizopteryx of Irkutsk.
    EOM
</pre>
<p>Notice how we included the template in-line in the program by using a `here document' with the &quot;&lt;&lt;&quot; notation.</p>
<p>&quot;fill_this_in&quot; is a deprecated feature. It is only here for backwards compatibility, and may be removed in some far-future version in &quot;Text::Template&quot;. You should use &quot;fill_in_string&quot; instead. It is described in the next section.</p> <h3>&quot;fill_in_string&quot;</h3>
<p>It is stupid that &quot;fill_this_in&quot; is a class method. It should have been just an imported function, so that you could omit the &quot;Text::Template-&gt;&quot; in the example above. But I made the mistake four years ago and it is too late to change it.</p>
<p>&quot;fill_in_string&quot; is exactly like &quot;fill_this_in&quot; except that it is not a method and you can omit the &quot;Text::Template-&gt;&quot; and just say</p>

<pre>    print fill_in_string(&lt;&lt;'EOM', ...);
    Dear {$name},
      ...
    EOM
</pre>
<p>To use &quot;fill_in_string&quot;, you need to say</p>

<pre>    use Text::Template 'fill_in_string';
</pre>
<p>at the top of your program. You should probably use &quot;fill_in_string&quot; instead of &quot;fill_this_in&quot;.</p> <h3>&quot;fill_in_file&quot;</h3>
<p>If you import &quot;fill_in_file&quot;, you can say</p>

<pre>    $text = fill_in_file(filename, ...);
</pre>
<p>The &quot;...&quot; are passed to &quot;fill_in&quot; as above. The filename is the name of the file that contains the template you want to fill in. It returns the result text. or &quot;undef&quot;, as usual.</p>
<p>If you are going to fill in the same file more than once in the same program you should use the longer &quot;new&quot; / &quot;fill_in&quot; sequence instead. It will be a lot faster because it only has to read and parse the file once.</p> <h3>Including files into templates</h3>
<p>People always ask for this. ``Why don't you have an include function?'' they want to know. The short answer is this is Perl, and Perl already has an include function. If you want it, you can just put</p>

<pre>    {qx{cat filename}}
</pre>
<p>into your template. Voilà.</p>
<p>If you don't want to use &quot;cat&quot;, you can write a little four-line function that opens a file and dumps out its contents, and call it from the template. I wrote one for you. In the template, you can say</p>

<pre>    {Text::Template::_load_text(filename)}
</pre>
<p>If that is too verbose, here is a trick. Suppose the template package that you are going to be mentioning in the &quot;fill_in&quot; call is package &quot;Q&quot;. Then in the main program, write</p>

<pre>    *Q::include = \&amp;Text::Template::_load_text;
</pre>
<p>This imports the &quot;_load_text&quot; function into package &quot;Q&quot; with the name &quot;include&quot;. From then on, any template that you fill in with package &quot;Q&quot; can say</p>

<pre>    {include(filename)}
</pre>
<p>to insert the text from the named file at that point. If you are using the &quot;HASH&quot; option instead, just put &quot;include =&gt; \&amp;Text::Template::_load_text&quot; into the hash instead of importing it explicitly.</p>
<p>Suppose you don't want to insert a plain text file, but rather you want to include one template within another? Just use &quot;fill_in_file&quot; in the template itself:</p>

<pre>    {Text::Template::fill_in_file(filename)}
</pre>
<p>You can do the same importing trick if this is too much to type.</p> <h2>Miscellaneous</h2> <h3>&quot;my&quot; variables</h3>
<p>People are frequently surprised when this doesn't work:</p>

<pre>    my $recipient = 'The King';
    my $text = fill_in_file('formletter.tmpl');
</pre>
<p>The text &quot;The King&quot; doesn't get into the form letter. Why not? Because $recipient is a &quot;my&quot; variable, and the whole point of &quot;my&quot; variables is that they're private and inaccessible except in the scope in which they're declared. The template is not part of that scope, so the template can't see $recipient.</p>
<p>If that's not the behavior you want, don't use &quot;my&quot;. &quot;my&quot; means a private variable, and in this case you don't want the variable to be private. Put the variables into package variables in some other package, and use the &quot;PACKAGE&quot; option to &quot;fill_in&quot;:</p>

<pre>    $Q::recipient = $recipient;
    my $text = fill_in_file('formletter.tmpl', PACKAGE =&gt; 'Q');
</pre>
<p>or pass the names and values in a hash with the &quot;HASH&quot; option:</p>

<pre>    my $text = fill_in_file('formletter.tmpl', HASH =&gt; { recipient =&gt; $recipient });
</pre> <h3>Security Matters</h3>
<p>All variables are evaluated in the package you specify with the &quot;PACKAGE&quot; option of &quot;fill_in&quot;. if you use this option, and if your templates don't do anything egregiously stupid, you won't have to worry that evaluation of the little programs will creep out into the rest of your program and wreck something.</p>
<p>Nevertheless, there's really no way (except with &quot;Safe&quot;) to protect against a template that says</p>

<pre>    { $Important::Secret::Security::Enable = 0;
      # Disable security checks in this program
    }
</pre>
<p>or</p>

<pre>    { $/ = &quot;ho ho ho&quot;;   # Sabotage future uses of &lt;FH&gt;.
      # $/ is always a global variable
    }
</pre>
<p>or even</p>

<pre>    { system(&quot;rm -rf /&quot;) }
</pre>
<p>so <b>don't</b> go filling in templates unless you're sure you know what's in them. If you're worried, or you can't trust the person who wrote the template, use the &quot;SAFE&quot; option.</p>
<p>A final warning: program fragments run a small risk of accidentally clobbering local variables in the &quot;fill_in&quot; function itself. These variables all have names that begin with $fi_, so if you stay away from those names you'll be safe. (Of course, if you're a real wizard you can tamper with them deliberately for exciting effects; this is actually how $OUT works.) I can fix this, but it will make the package slower to do it, so I would prefer not to. If you are worried about this, send me mail and I will show you what to do about it.</p> <h3>Alternative Delimiters</h3>
<p>Lorenzo Valdettaro pointed out that if you are using &quot;Text::Template&quot; to generate TeX output, the choice of braces as the program fragment delimiters makes you suffer suffer suffer. Starting in version 1.20, you can change the choice of delimiters to something other than curly braces.</p>
<p>In either the &quot;new()&quot; call or the &quot;fill_in()&quot; call, you can specify an alternative set of delimiters with the &quot;DELIMITERS&quot; option. For example, if you would like code fragments to be delimited by &quot;[@--&quot; and &quot;--@]&quot; instead of &quot;{&quot; and &quot;}&quot;, use</p>

<pre>    ... DELIMITERS =&gt; [ '[@--', '--@]' ], ...
</pre>
<p>Note that these delimiters are <i>literal strings</i>, not regexes. (I tried for regexes, but it complicates the lexical analysis too much.) Note also that &quot;DELIMITERS&quot; disables the special meaning of the backslash, so if you want to include the delimiters in the literal text of your template file, you are out of luck---it is up to you to choose delimiters that do not conflict with what you are doing. The delimiter strings may still appear inside of program fragments as long as they nest properly. This means that if for some reason you absolutely must have a program fragment that mentions one of the delimiters, like this:</p>

<pre>    [@--
        print &quot;Oh no, a delimiter: --@]\n&quot;
    --@]
</pre>
<p>you may be able to make it work by doing this instead:</p>

<pre>    [@--
        # Fake matching delimiter in a comment: [@--
        print &quot;Oh no, a delimiter: --@]\n&quot;
    --@]
</pre>
<p>It may be safer to choose delimiters that begin with a newline character.</p>
<p>Because the parsing of templates is simplified by the absence of backslash escapes, using alternative &quot;DELIMITERS&quot; may speed up the parsing process by 20-25%. This shows that my original choice of &quot;{&quot; and &quot;}&quot; was very bad.</p> <h3>&quot;PREPEND&quot; feature and using &quot;strict&quot; in templates</h3>
<p>Suppose you would like to use &quot;strict&quot; in your templates to detect undeclared variables and the like. But each code fragment is a separate lexical scope, so you have to turn on &quot;strict&quot; at the top of each and every code fragment:</p>

<pre>    { use strict;
      use vars '$foo';
      $foo = 14;
      ...
    }
    ...
    { # we forgot to put `use strict' here
      my $result = $boo + 12;    # $boo is misspelled and should be $foo
      # No error is raised on `$boo'
    }
</pre>
<p>Because we didn't put &quot;use strict&quot; at the top of the second fragment, it was only active in the first fragment, and we didn't get any &quot;strict&quot; checking in the second fragment. Then we misspelled $foo and the error wasn't caught.</p>
<p>&quot;Text::Template&quot; version 1.22 and higher has a new feature to make this easier. You can specify that any text at all be automatically added to the beginning of each program fragment.</p>
<p>When you make a call to &quot;fill_in&quot;, you can specify a</p>

<pre>    PREPEND =&gt; 'some perl statements here'
</pre>
<p>option; the statements will be prepended to each program fragment for that one call only. Suppose that the &quot;fill_in&quot; call included a</p>

<pre>    PREPEND =&gt; 'use strict;'
</pre>
<p>option, and that the template looked like this:</p>

<pre>    { use vars '$foo';
      $foo = 14;
      ...
    }
    ...
    { my $result = $boo + 12;    # $boo is misspelled and should be $foo
      ...
    }
</pre>
<p>The code in the second fragment would fail, because $boo has not been declared. &quot;use strict&quot; was implied, even though you did not write it explicitly, because the &quot;PREPEND&quot; option added it for you automatically.</p>
<p>There are three other ways to do this. At the time you create the template object with &quot;new&quot;, you can also supply a &quot;PREPEND&quot; option, in which case the statements will be prepended each time you fill in that template. If the &quot;fill_in&quot; call has its own &quot;PREPEND&quot; option, this overrides the one specified at the time you created the template. Finally, you can make the class method call</p>

<pre>    Text::Template-&gt;always_prepend('perl statements');
</pre>
<p>If you do this, then call calls to &quot;fill_in&quot; for <i>any</i> template will attach the perl statements to the beginning of each program fragment, except where overridden by &quot;PREPEND&quot; options to &quot;new&quot; or &quot;fill_in&quot;.</p>
<p>An alternative to adding &quot;use strict;&quot; to the PREPEND option, you can pass STRICT =&gt; 1 to fill_in when also passing the HASH option.</p>
<p>Suppose that the &quot;fill_in&quot; call included both</p>

<pre>    HASH   =&gt; {$foo =&gt; ''} and
    STRICT =&gt; 1
</pre>
<p>options, and that the template looked like this:</p>

<pre>    {
      $foo = 14;
      ...
    }
    ...
    { my $result = $boo + 12;    # $boo is misspelled and should be $foo
      ...
    }
</pre>
<p>The code in the second fragment would fail, because $boo has not been declared. &quot;use strict&quot; was implied, even though you did not write it explicitly, because the &quot;STRICT&quot; option added it for you automatically. Any variable referenced in the template that is not in the &quot;HASH&quot; option will be an error.</p> <h3>Prepending in Derived Classes</h3>
<p>This section is technical, and you should skip it on the first few readings.</p>
<p>Normally there are three places that prepended text could come from. It could come from the &quot;PREPEND&quot; option in the &quot;fill_in&quot; call, from the &quot;PREPEND&quot; option in the &quot;new&quot; call that created the template object, or from the argument of the &quot;always_prepend&quot; call. &quot;Text::Template&quot; looks for these three things in order and takes the first one that it finds.</p>
<p>In a subclass of &quot;Text::Template&quot;, this last possibility is ambiguous. Suppose &quot;S&quot; is a subclass of &quot;Text::Template&quot;. Should</p>

<pre>    Text::Template-&gt;always_prepend(...);
</pre>
<p>affect objects in class &quot;Derived&quot;? The answer is that you can have it either way.</p>
<p>The &quot;always_prepend&quot; value for &quot;Text::Template&quot; is normally stored in a hash variable named %GLOBAL_PREPEND under the key &quot;Text::Template&quot;. When &quot;Text::Template&quot; looks to see what text to prepend, it first looks in the template object itself, and if not, it looks in $GLOBAL_PREPEND{<i>class</i>} where <i>class</i> is the class to which the template object belongs. If it doesn't find any value, it looks in $GLOBAL_PREPEND{'Text::Template'}. This means that objects in class &quot;Derived&quot; <i>will</i> be affected by</p>

<pre>    Text::Template-&gt;always_prepend(...);
</pre>
<p><i>unless</i> there is also a call to</p>

<pre>    Derived-&gt;always_prepend(...);
</pre>
<p>So when you're designing your derived class, you can arrange to have your objects ignore &quot;Text::Template::always_prepend&quot; calls by simply putting &quot;Derived-&gt;always_prepend('')&quot; at the top of your module.</p>
<p>Of course, there is also a final escape hatch: Templates support a &quot;prepend_text&quot; that is used to look up the appropriate text to be prepended at &quot;fill_in&quot; time. Your derived class can override this method to get an arbitrary effect.</p> <h3>JavaScript</h3>
<p>Jennifer D. St Clair asks:</p>

<pre>    &gt; Most of my pages contain JavaScript and Stylesheets.
    &gt; How do I change the template identifier?
</pre>
<p>Jennifer is worried about the braces in the JavaScript being taken as the delimiters of the Perl program fragments. Of course, disaster will ensue when perl tries to evaluate these as if they were Perl programs. The best choice is to find some unambiguous delimiter strings that you can use in your template instead of curly braces, and then use the &quot;DELIMITERS&quot; option. However, if you can't do this for some reason, there are two easy workarounds:</p>
<p>1. You can put &quot;\&quot; in front of &quot;{&quot;, &quot;}&quot;, or &quot;\&quot; to remove its special meaning. So, for example, instead of</p>

<pre>    if (br== &quot;n3&quot;) { 
        // etc.
    }
</pre>
<p>you can put</p>

<pre>    if (br== &quot;n3&quot;) \{
        // etc.
    \}
</pre>
<p>and it'll come out of the template engine the way you want.</p>
<p>But here is another method that is probably better. To see how it works, first consider what happens if you put this into a template:</p>

<pre>    { 'foo' }
</pre>
<p>Since it's in braces, it gets evaluated, and obviously, this is going to turn into</p>

<pre>    foo
</pre>
<p>So now here's the trick: In Perl, &quot;q{...}&quot; is the same as '...'. So if we wrote</p>

<pre>    {q{foo}}
</pre>
<p>it would turn into</p>

<pre>    foo
</pre>
<p>So for your JavaScript, just write</p>

<pre>    {q{if (br== &quot;n3&quot;) {
       // etc.
       }}
    }
</pre>
<p>and it'll come out as</p>

<pre>    if (br== &quot;n3&quot;) {
        // etc.
    }
</pre>
<p>which is what you want.</p>
<p>head2 Shut Up!</p>
<p>People sometimes try to put an initialization section at the top of their templates, like this:</p>

<pre>    { ...
        $var = 17;
    }
</pre>
<p>Then they complain because there is a 17 at the top of the output that they didn't want to have there.</p>
<p>Remember that a program fragment is replaced with its own return value, and that in Perl the return value of a code block is the value of the last expression that was evaluated, which in this case is 17. If it didn't do that, you wouldn't be able to write &quot;{$recipient}&quot; and have the recipient filled in.</p>
<p>To prevent the 17 from appearing in the output is very simple:</p>

<pre>    { ...
        $var = 17;
        '';
    }
</pre>
<p>Now the last expression evaluated yields the empty string, which is invisible. If you don't like the way this looks, use</p>

<pre>    { ...
        $var = 17;
        ($SILENTLY);
    }
</pre>
<p>instead. Presumably, $SILENTLY has no value, so nothing will be interpolated. This is what is known as a `trick'.</p> <h3>Compatibility</h3>
<p>Every effort has been made to make this module compatible with older versions. The only known exceptions follow:</p>
<p>The output format of the default &quot;BROKEN&quot; subroutine has changed twice, most recently between versions 1.31 and 1.40.</p>
<p>Starting in version 1.10, the $OUT variable is arrogated for a special meaning. If you had templates before version 1.10 that happened to use a variable named $OUT, you will have to change them to use some other variable or all sorts of strangeness will result.</p>
<p>Between versions 0.1b and 1.00 the behavior of the \ metacharacter changed. In 0.1b, \\ was special everywhere, and the template processor always replaced it with a single backslash before passing the code to Perl for evaluation. The rule now is more complicated but probably more convenient. See the section on backslash processing, below, for a full discussion.</p> <h3>Backslash Processing</h3>
<p>In &quot;Text::Template&quot; beta versions, the backslash was special whenever it appeared before a brace or another backslash. That meant that while &quot;{&quot;\n&quot;}&quot; did indeed generate a newline, &quot;{&quot;\\&quot;}&quot; did not generate a backslash, because the code passed to Perl for evaluation was &quot;\&quot; which is a syntax error. If you wanted a backslash, you would have had to write &quot;{&quot;\\\\&quot;}&quot;.</p>
<p>In &quot;Text::Template&quot; versions 1.00 through 1.10, there was a bug: Backslash was special everywhere. In these versions, &quot;{&quot;\n&quot;}&quot; generated the letter &quot;n&quot;.</p>
<p>The bug has been corrected in version 1.11, but I did not go back to exactly the old rule, because I did not like the idea of having to write &quot;{&quot;\\\\&quot;}&quot; to get one backslash. The rule is now more complicated to remember, but probably easier to use. The rule is now: Backslashes are always passed to Perl unchanged <i>unless</i> they occur as part of a sequence like &quot;\\\\\\{&quot; or &quot;\\\\\\}&quot;. In these contexts, they are special; &quot;\\&quot; is replaced with &quot;\&quot;, and &quot;\{&quot; and &quot;\}&quot; signal a literal brace.</p>
<p>Examples:</p>

<pre>    \{ foo \}
</pre>
<p>is <i>not</i> evaluated, because the &quot;\&quot; before the braces signals that they should be taken literally. The result in the output looks like this:</p>

<pre>    { foo }
</pre>
<p>This is a syntax error:</p>

<pre>    { &quot;foo}&quot; }
</pre>
<p>because &quot;Text::Template&quot; thinks that the code ends at the first &quot;}&quot;, and then gets upset when it sees the second one. To make this work correctly, use</p>

<pre>    { &quot;foo\}&quot; }
</pre>
<p>This passes &quot;foo}&quot; to Perl for evaluation. Note there's no &quot;\&quot; in the evaluated code. If you really want a &quot;\&quot; in the evaluated code, use</p>

<pre>    { &quot;foo\\\}&quot; }
</pre>
<p>This passes &quot;foo\}&quot; to Perl for evaluation.</p>
<p>Starting with &quot;Text::Template&quot; version 1.20, backslash processing is disabled if you use the &quot;DELIMITERS&quot; option to specify alternative delimiter strings.</p> <h3>A short note about $Text::Template::ERROR</h3>
<p>In the past some people have fretted about `violating the package boundary' by examining a variable inside the &quot;Text::Template&quot; package. Don't feel this way. $Text::Template::ERROR is part of the published, official interface to this package. It is perfectly OK to inspect this variable. The interface is not going to change.</p>
<p>If it really, really bothers you, you can import a function called &quot;TTerror&quot; that returns the current value of the $ERROR variable. So you can say:</p>

<pre>    use Text::Template 'TTerror';
    my $template = Text::Template-&gt;new(SOURCE =&gt; $filename);
    unless ($template) {
        my $err = TTerror;
        die &quot;Couldn't make template: $err; aborting&quot;;
    }
</pre>
<p>I don't see what benefit this has over just doing this:</p>

<pre>    use Text::Template;
    my $template = Text::Template-&gt;new(SOURCE =&gt; $filename)
        or die &quot;Couldn't make template: $Text::Template::ERROR; aborting&quot;;
</pre>
<p>But if it makes you happy to do it that way, go ahead.</p> <h3>Sticky Widgets in Template Files</h3>
<p>The &quot;CGI&quot; module provides functions for `sticky widgets', which are form input controls that retain their values from one page to the next. Sometimes people want to know how to include these widgets into their template output.</p>
<p>It's totally straightforward. Just call the &quot;CGI&quot; functions from inside the template:</p>

<pre>    { $q-&gt;checkbox_group(NAME      =&gt; 'toppings',
                         LINEBREAK =&gt; true,
                         COLUMNS   =&gt; 3,
                         VALUES    =&gt; \@toppings,
                        );
    }
</pre> <h3>Automatic preprocessing of program fragments</h3>
<p>It may be useful to preprocess the program fragments before they are evaluated. See &quot;Text::Template::Preprocess&quot; for more details.</p> <h3>Automatic postprocessing of template hunks</h3>
<p>It may be useful to process hunks of output before they are appended to the result text. For this, subclass and replace the &quot;append_text_to_result&quot; method. It is passed a list of pairs with these entries:</p>

<pre>  handle - a filehandle to which to print the desired output
  out    - a ref to a string to which to append, to use if handle is not given
  text   - the text that will be appended
  type   - where the text came from: TEXT for literal text, PROG for code
</pre> <h2>HISTORY</h2>
<p>Originally written by Mark Jason Dominus, Plover Systems (versions 0.01 - 1.46)</p>
<p>Maintainership transferred to Michael Schout &lt;mschout@cpan.org&gt; in version 1.47</p> <h2>THANKS</h2>
<p>Many thanks to the following people for offering support, encouragement, advice, bug reports, and all the other good stuff.</p>
<ul> <li>Andrew G Wood</li> <li>Andy Wardley</li> <li>António Aragão</li> <li>Archie Warnock</li> <li>Bek Oberin</li> <li>Bob Dougherty</li> <li>Brian C. Shensky</li> <li>Chris Nandor</li> <li>Chris Wesley</li> <li>Chris.Brezil</li> <li>Daini Xie</li> <li>Dan Franklin</li> <li>Daniel LaLiberte</li> <li>David H. Adler</li> <li>David Marshall</li> <li>Dennis Taylor</li> <li>Donald L. Greer Jr.</li> <li>Dr. Frank Bucolo</li> <li>Fred Steinberg</li> <li>Gene Damon</li> <li>Hans Persson</li> <li>Hans Stoop</li> <li>Itamar Almeida de Carvalho</li> <li>James H. Thompson</li> <li>James Mastros</li> <li>Jarko Hietaniemi</li> <li>Jason Moore</li> <li>Jennifer D. St Clair</li> <li>Joel Appelbaum</li> <li>Joel Meulenberg</li> <li>Jonathan Roy</li> <li>Joseph Cheek</li> <li>Juan E. Camacho</li> <li>Kevin Atteson</li> <li>Kevin Madsen</li> <li>Klaus Arnhold</li> <li>Larry Virden</li> <li>Lieven Tomme</li> <li>Lorenzo Valdettaro</li> <li>Marek Grac</li> <li>Matt Womer</li> <li>Matt X. Hunter</li> <li>Michael G Schwern</li> <li>Michael J. Suzio</li> <li>Michaely Yeung</li> <li>Michelangelo Grigni</li> <li>Mike Brodhead</li> <li>Niklas Skoglund</li> <li>Randal L. Schwartz</li> <li>Reuven M. Lerner</li> <li>Robert M. Ioffe</li> <li>Ron Pero</li> <li>San Deng</li> <li>Sean Roehnelt</li> <li>Sergey Myasnikov</li> <li>Shabbir J. Safdar</li> <li>Shad Todd</li> <li>Steve Palincsar</li> <li>Tim Bunce</li> <li>Todd A. Green</li> <li>Tom Brown</li> <li>Tom Henry</li> <li>Tom Snee</li> <li>Trip Lilley</li> <li>Uwe Schneider</li> <li>Val Luck</li> <li>Yannis Livassof</li> <li>Yonat Sharon</li> <li>Zac Hansen</li> <li>gary at dls.net</li>
</ul>
<p>Special thanks to:</p>
<dl> 
<dt>Jonathan Roy</dt> 
<dd>for telling me how to do the &quot;Safe&quot; support (I spent two years worrying about it, and then Jonathan pointed out that it was trivial.)</dd> 
<dt>Ranjit Bhatnagar</dt> 
<dd>for demanding less verbose fragments like they have in ASP, for helping me figure out the Right Thing, and, especially, for talking me out of adding any new syntax. These discussions resulted in the $OUT feature.</dd>
</dl> <h3>Bugs and Caveats</h3>
<p>&quot;my&quot; variables in &quot;fill_in&quot; are still susceptible to being clobbered by template evaluation. They all begin with &quot;fi_&quot;, so avoid those names in your templates.</p>
<p>The line number information will be wrong if the template's lines are not terminated by &quot;\n&quot;. You should let me know if this is a problem. If you do, I will fix it.</p>
<p>The $OUT variable has a special meaning in templates, so you cannot use it as if it were a regular variable.</p>
<p>There are not quite enough tests in the test suite.</p> <h2>SOURCE</h2>
<p>The development version is on github at &lt;https://https://github.com/mschout/perl-text-template&gt; and may be cloned from &lt;git://https://github.com/mschout/perl-text-template.git&gt;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://github.com/mschout/perl-text-template/issues&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>AUTHOR</h2>
<p>Michael Schout &lt;mschout@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 by Mark Jason Dominus &lt;mjd@cpan.org&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
