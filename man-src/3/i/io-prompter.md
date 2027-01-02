---
title: "IO::Prompter(3)"
name: "io-prompter"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-prompter/"
description: "IO::Prompter – Prompt for input, read it, clean it, return it."
---

<p>IO::Prompter – Prompt for input, read it, clean it, return it.</p> <h2>VERSION</h2>
<p>This document describes IO::Prompter version 0.005004</p> <h2>SYNOPSIS</h2>
<pre><code>    use IO::Prompter;
    while (prompt -num, 'Enter a number') {
        say "You entered: $_";
    }
    my $passwd
        = prompt 'Enter your password', -echo=&gt;'*';
    my $selection
        = prompt 'Choose wisely...', -menu =&gt; {
                wealth =&gt; [ 'moderate', 'vast', 'incalculable' ],
                health =&gt; [ 'hale', 'hearty', 'rude' ],
                wisdom =&gt; [ 'cosmic', 'folk' ],
          }, '&gt;';</code></pre><h2>CAVEATS</h2>
<dl> 
<dt>1.</dt> 
<dd>Several features of this module are known to have problems under Windows. If using that platform, you may have more success (and less distress) by trying IO::Prompt::Tiny, IO::Prompt::Simple, or IO::Prompt::Hooked first.</dd> 
<dt>2.</dt> 
<dd>By default the prompt() subroutine does not return a string; it returns an object with overloaded string and boolean conversions. This object <b><i>always</i></b><b></b> evaluates true in boolean contexts, unless the read operation actually failed. This means that the object evaluates true <i>even when the input value is zero or</i> <i>an empty string.</i> See &quot;Returning raw data&quot; to turn off this (occasionally counter-intuitive) behaviour.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>IO::Prompter exports a single subroutine, &quot;prompt&quot;, that prints a prompt (but only if the program's selected input and output streams are connected to a terminal), then reads some input, then chomps it, and finally returns an object representing that text.</p>
<p>The prompt() subroutine expects zero-or-more arguments.</p>
<p>Any argument that starts with a hyphen (&quot;-&quot;) is treated as a named option (many of which require an associated value, that may be passed as the next argument). See &quot;Summary of options&quot; and &quot;Options reference&quot; for details of the available options.</p>
<p>Any other argument that is a string is treated as (part of) the prompt to be displayed. All such arguments are concatenated together before the prompt is issued. If no prompt string is provided, the string '&gt; ' is used instead.</p>
<p>Normally, when prompt() is called in either list or scalar context, it returns an opaque object that autoconverts to a string. In scalar boolean contexts this return object evaluates true if the input operation succeeded. In list contexts, if the input operation fails prompt() returns an empty list instead of a return object. This allows failures in list context to behave correctly (i.e. be false).</p>
<p>If you particularly need a list-context call to prompt() to always return a value (i.e. even on failure), prefix the call with &quot;scalar&quot;:</p>

<pre>    # Only produces as many elements
    # as there were successful inputs...
    my @data = (
        prompt(' Name:'),
        prompt('  Age:'),
        prompt('Score:'),
    );
    # Always produces exactly three elements
    # (some of which may be failure objects)...
    my @data = (
        scalar prompt(' Name:'),
        scalar prompt('  Age:'),
        scalar prompt('Score:'),
    );
</pre>
<p>In void contexts, prompt() still requests input, but also issues a warning about the general uselessness of performing an I/O operation whose results are then immediately thrown away. See &quot;Useful useless uses of prompt()&quot; for an exception to this.</p>
<p>The prompt() function also sets $_ if it is called in a boolean context but its return value is not assigned to a variable. Hence, it is designed to be a drop-in replacement for &quot;readline&quot; or &quot;&lt;&gt;&quot;.</p> <h2>INTERFACE</h2>
<p>All the options for prompt() start with a hyphen (&quot;-&quot;). Most have both a short and long form. The short form is always the first letter of the long form.</p>
<p>Most options have some associated value. For short-form options, this value is specified as a string appended to the option itself. The associated value for long-form options is always specified as a separated argument, immediately following the option (typically separated from it by a &quot;=&gt;&quot;).</p>
<p>Note that this implies that short-form options may not be able to specify every possible associated value (for example, the short-form &quot;-d&quot; option cannot specify defaults with values 'efault' or '$%^!'). In such cases, just use the long form of the option (for example: &quot;-def =&gt; 'efault'&quot; or &quot;-default=&gt;'$%^!'&quot;).</p> <h3>Summary of options</h3>
<p>Note: For options preceded by an asterisk, the short form is actually a Perl file operator, and hence cannot be used by itself. Either use the long form of these options, or bundle them with another option, or add a &quot;no-op&quot; to them.</p>

<pre>    Short   Long
    form    form               Effect
    =====   =============      ======================================
    -a      -argv              Prompt for @ARGV data if !@ARGV
            -cancel=&gt;SPEC      Immediately fail if input char smartmatches value
            -comp[lete]=&gt;SPEC  Complete input on &lt;TAB&gt;, as specified
    -dSTR   -def[ault]=&gt;STR    What to return if only &lt;ENTER&gt; typed
            -DEF[AULT]=&gt;STR    (as above, but skip any -must checking)
  * -e[STR] -echo=&gt;STR         Echo string for each character typed
            -echostyle=&gt;SPEC   What colour/style to echo input in
  * -f      -filenames         Input should be name of a readable file
            -fail=&gt;VALUE       Return failure if completed input smartmatches value
            -guar[antee]=&gt;SPEC Only allow the specified words to be entered
    -h[STR] -hist[ory][=&gt;SPEC] Specify the history set this call belongs to
            -in=&gt;HANDLE        Read from specified handle
            -indent=&gt;NUM/STR   Indent each line of prompt by NUM cols or with STR
    -i      -integer[=&gt;SPEC]   Accept only valid integers (that smartmatch SPEC)
    -k      -keyletters        Accept only keyletters (as specified in prompt)
  * -l      -line              Don't autochomp
            -menu=&gt;SPEC        Specify a menu of responses to be displayed
            -must=&gt;HASHREF     Specify requirements/constraints on input
            -monitor=&gt;SUBREF   Specify a sub to be called on every character input
    -n      -num[ber][=&gt;SPEC]  Accept only valid numbers (that smartmatch SPEC)
            -out=&gt;HANDLE       Prompt to specified handle
            -prefill=&gt;STR      Start with the specified string pre-entered
            -prompt=&gt;STR       Specify prompt explicitly
  * -rSTR   -ret[urn]=&gt;STR     After input, echo this string instead of &lt;CR&gt;
  * -s -1   -sing[le]          Return immediately after first key pressed
            -stdio             Use STDIN and STDOUT for prompting
            -style=&gt;SPEC       What colour/style to display the prompt text in
    -tNUM   -time[out]=&gt;NUM    Specify a timeout on the input operation
    -v      -verb[atim]        Return the input string (no context sensitivity)
            -void              Don't complain in void context
  * -w      -wipe              Clear screen
            -wipefirst         Clear screen on first prompt() call only
  * -y      -yes    [=&gt; NUM]   Return true if [yY] entered, false otherwise
    -yn     -yesno  [=&gt; NUM]   Return true if [yY] entered, false if [nN]
    -Y      -Yes    [=&gt; NUM]   Return true if Y entered, false otherwise
    -YN     -YesNo  [=&gt; NUM]   Return true if Y entered, false if N
  * -_                         No-op (handy for bundling ambiguous short forms)
</pre> <h3>Automatic options</h3>
<p>Any of the options listed above (and described in detail below) can be automatically applied to every call to prompt() in the current lexical scope, by passing them (via an array reference) as the arguments to a &quot;use IO::Prompter&quot; statement.</p>
<p>For example:</p>

<pre>    use IO::Prompter;
    # This call has no automatically added options...
    my $assent = prompt &quot;Do you wish to take the test?&quot;, -yn;
    {
        use IO::Prompter [-yesno, -single, -style=&gt;'bold'];
        # These three calls all have: -yesno, -single, -style=&gt;'bold' options
        my $ready = prompt 'Are you ready to begin?';
        my $prev  = prompt 'Have you taken this test before?';
        my $hints = prompt 'Do you want hints as we go?';
    }
    # This call has no automatically added options...
    scalar prompt 'Type any key to start...', -single;
</pre>
<p>The current scope's lexical options are always <i>prepended</i> to the argument list of any call to prompt() in that scope.</p>
<p>To turn off any existing automatic options for the rest of the current scope, use:</p>

<pre>    use IO::Prompter [];
</pre> <h3>Prebound options</h3>
<p>You can also ask IO::Prompter to export modified versions of prompt() with zero or more options prebound. For example, you can request an ask() subroutine that acts exactly like prompt() but has the &quot;- yn&quot; option pre-specified, or a pause() subroutine that is prompt() with a &quot;canned&quot; prompt and the &quot;-echo&quot;, &quot;-single&quot;, and &quot;-void&quot; options.</p>
<p>To specify such subroutines, pass a single hash reference when loading the module:</p>

<pre>    use IO::Prompter {
        ask     =&gt; [-yn],
        pause   =&gt; [-prompt=&gt;'(Press any key to continue)', -echo, -single, -void],
    }
</pre>
<p>Each key will be used as the name of a separate subroutine to be exported, and each value must be an array reference, containing the arguments that are to be automatically supplied.</p>
<p>The resulting subroutines are simply lexically scoped wrappers around prompt(), with the specified arguments prepended to the normal argument list, equivalent to something like:</p>

<pre>    my sub ask {
        return prompt(-yn, @_);
    }
    my sub pause {
        return prompt(-prompt=&gt;'(Press any key to continue)', -echo, -single, -void, @_);
    }
</pre>
<p>Note that these subroutines are lexically scoped, so if you want to use them throughtout a source file, they should be declared in the outermost scope of your program.</p> <h3>Options reference</h3>
<p><i>Specifying what to prompt</i></p>

<p>&quot;-prompt =&gt; <i>STRING</i>&quot;</p><p>&quot;-p<i>STRING</i>&quot;</p> <p>By default, any argument passed to prompt() that does not begin with a hyphen is taken to be part of the prompt string to be displayed before the input operation. Moreover, if no such string is specified in the argument list, the function supplies a default prompt ('&gt; ') automatically.</p>
<p>The &quot;-prompt&quot; option allows you to specify a prompt explicitly, thereby enabling you to use a prompt that starts with a hyphen:</p>

<pre>    my $input
        = prompt -prompt=&gt;'-echo';
</pre>
<p>or to disable prompting entirely:</p>

<pre>    my $input
        = prompt -prompt =&gt; &quot;&quot;;
</pre>
<p>Note that the use of the &quot;-prompt&quot; option doesn't override other string arguments, it merely adds its argument to the collective prompt.</p>
<p>Prompt prettification</p>
<p>If the specified prompt ends in a non-whitespace character, prompt() adds a single space after it, to better format the output. On the other hand, if the prompt ends in a newline, prompt() removes that character, to keep the input position on the same line as the prompt.</p>
<p>You can use that second feature to override the first, if necessary. For example, if you wanted your prompt to look like:</p>

<pre>    Load /usr/share/dict/_
</pre>
<p>(where the _ represents the input cursor), then a call like:</p>

<pre>    $filename = prompt 'Load /usr/share/dict/';
</pre>
<p>would not work because it would automatically add a space, producing:</p>

<pre>    Load /usr/share/dict/ _
</pre>
<p>But since a terminal newline is removed, you could achieve the desired effect with:</p>

<pre>    $filename = prompt &quot;Load /usr/share/dict/\n&quot;;
</pre>
<p>If for some reason you <i>do</i> want a newline at the end of the prompt (i.e. with the input starting on the next line) just put two newlines at the end of the prompt. Only the very last one will be removed.</p>
<p>Prompt position</p>
<p>Sometimes when you are issuing a series of nested prompts, it can be useful to indent different prompts to different depths to help users understand the relationship between requested inputs. For example:</p>

<pre>    Enter a new ID:
        Enter person's full name:
            Enter person's preferred name:
        Enter person's age:
        Enter person's status:
    Enter a new ID:
</pre>
<p>To make this style of interaction easier to achieve, you can call prompt() with the &quot;-indent&quot; option. This option expects either an integer (which specifies the number of space characters to prepend to each output line), or else a string (which is simply prepended to the prompt). For example, to achieve the prompt sequence shown earlier:</p>

<pre>    my $ID     = prompt( -indent=&gt;0, 'Enter a new ID:');
    my $name   = prompt( -indent=&gt;4, 'Enter person's full name:');
    my $pfname = prompt( -indent=&gt;8, 'Enter person's preferred name:');
    my $age    = prompt( -indent=&gt;4, 'Enter person's age:');
    my $status = prompt( -indent=&gt;4, 'Enter person's status:');
</pre>
<p>Alternatively, you can specify the exact string to be prepended to each prompt, by passing &quot;-indent&quot; anything other than an integer. For example:</p>

<pre>    use utf8;
    my $ID     = prompt( -indent=&gt;'', &quot;Enter a new ID:&quot;);
    my $name   = prompt( -indent=&gt;'  ┣━━━ ', &quot;Enter person's full name:&quot;);
    my $pfname = prompt( -indent=&gt;'  ┃      ┗━━━ ', &quot;Enter person's preferred name:&quot;);
    my $age    = prompt( -indent=&gt;'  ┣━━━ ', &quot;Enter person's age:&quot;);
    my $status = prompt( -indent=&gt;'  ┗━━━ ', &quot;Enter person's status:&quot;);
</pre>
<p>...which would then prompt with something like:</p>

<pre>    Enter a new ID:
      ┣━━━ Enter person's full name:
      ┃      ┗━━━ Enter person's preferred name:
      ┣━━━ Enter person's age:
      ┗━━━ Enter person's status:
</pre>
<p>Note that the advantage of using &quot;-indent&quot; rather than just prepending the desired indent directly to the prompt is that &quot;-indent&quot; is applied to <i>every</i> line of a multiline prompt or menu, and also to any constraint-induced reprompts.</p>
<p><i>Specifying how the prompt looks</i></p>

<p>&quot;-style =&gt; <i>SPECIFICATION</i>&quot;</p>
<p>If the &quot;Term::ANSIColor&quot; module is available, this option can be used to specify the colour and styling (e.g. bold, inverse, underlined, etc.) in which the prompt is displayed.</p>
<p>You can can specify that styling as a single string:</p>

<pre>    prompt 'next:' -style=&gt;'bold red on yellow';
</pre>
<p>or an array of styles:</p>

<pre>    prompt 'next:' -style=&gt;['bold', 'red', 'on_yellow'];
</pre>
<p>The range of styles and colour names that the option understands is quite extensive. All of the following work as expected:</p>

<pre>    prompt 'next:' -style=&gt;'bold red on yellow';
    prompt 'next:' -style=&gt;'strong crimson on gold';
    prompt 'next:' -style=&gt;'highlighted vermilion, background of cadmium';
    prompt 'next:' -style=&gt;'vivid russet over amber';
    prompt 'next:' -style=&gt;'gules fort on a field or';
</pre>
<p>However, because &quot;Term::ANSIColor&quot; sometmes maps everything back to the standard eight ANSI text colours and seven ANSI text styles, all of the above may also be rendered identically. See that module's documentation for details.</p>
<p>If &quot;Term::ANSIColor&quot; is not available, this option is silently ignored.</p>
<p>Please bear in mind that up to 10% of people using your interface will have some form of colour vision impairment, so its always a good idea to differentiate information by style <i>and</i> colour, rather than by colour alone. For example:</p>

<pre>    if ($dangerous_action) {
        prompt 'Really proceed?', -style=&gt;'bold red underlined';
    }
    else {
        prompt 'Proceed?', -style=&gt;'green';
    }
</pre>
<p>Also bear in mind that (even though &quot;-style&quot; does support the 'blink' style) up to 99% of people using your interface will have Flashing Text Tolerance Deficiency. Just say &quot;no&quot;.</p>
<p><i>Specifying where to prompt</i></p>

<p>&quot;-out =&gt; FILEHANDLE&quot;</p><p>&quot;-in =&gt; FILEHANDLE&quot;</p>
<p>&quot;-stdio&quot;</p> <p>The &quot;-out&quot; option (which has no short form) is used to specify where the prompt should be written to. If this option is not specified, prompts are written to the currently &quot;select&quot;-ed filehandle. The most common usage is:</p>

<pre>    prompt(out =&gt; *STDERR)
</pre>
<p>The &quot;-in&quot; option (which also has no short form) specifies where the input should be read from. If this option is not specified, input is read from the *ARGV filehandle. The most common usage is:</p>

<pre>    prompt(in =&gt; *STDIN)
</pre>
<p>in those cases where *ARGV has been opened to a file, but you still wish to interact with the terminal (assuming *STDIN is opened to that terminal).</p>
<p>The &quot;-stdio&quot; option (which again has no short form) is simply a shorthand for: &quot;-in =&gt; *STDIN, -out =&gt; *STDOUT&quot;. This is particularly useful when there are arguments on the commandline, but you don't want prompt to treat those arguments as filenames for magic *ARGV reads.</p>
<p><i>Specifying how long to wait for input</i></p>

<p>&quot;-timeout =&gt; <i>N</i>&quot;</p><p>&quot;-t<i>N</i>&quot;</p> <p>Normally, the prompt() function simply waits for input. However, you can use this option to specify a timeout on the read operation. If no input is received within the specified <i>N</i> seconds, the call to prompt() either returns the value specified by the &quot;-default&quot; option (if any), or else an object indicating the read failed.</p>
<p>Note that, if the short form is used, <i>N</i> must be an integer. If the long form is used, <i>N</i> may be an integer or floating point value.</p>
<p>You can determine whether an input operation timed out, even if a default value was returned, by calling the timedout() method on the object returned by prompt():</p>

<pre>    if (prompt('Continue?', -y1, -timeout=&gt;60) &amp;&amp; !$_-&gt;timedout) {
        ...
    }
</pre>
<p>If a time-out occurred, the return value of timedout() is a string describing the timeout, such as:</p>

<pre>    &quot;timed out after 60 seconds&quot;
</pre>
<p><i>Prefilling the input</i></p>
<dl> 
<dt>&quot;-prefill =&gt; <i>STRING</i>&quot;</dt> 

</dl>
<p>Normally, the cursor is placed immediately after the prompt in preparation for input. Initially, of course, there is no input.</p>
<p>However, using the &quot;-prefill&quot; option it is possible to initialize the input buffer with an arbitrary string of text (rather than the usual empty string)...as if that text had already been entered.</p>
<p>This is useful when a prompt is re-issued so as to allow the user to extend, truncate, or otherwise edit a previous input.</p>
<p><i>Providing a menu of responses</i></p>
<dl> 
<dt>&quot;-menu =&gt; <i>SPECIFICATION</i>&quot;</dt> 

</dl>
<p>You can limit the allowable responses to a prompt, by providing a menu.</p>
<p>A menu is specified using the &quot;-menu&quot; option, and the menu choices are specified as an argument to the option, either as a reference to an array, hash, or string, or else as a literal string.</p>
<p>If the menu is specified in a hash, prompt() displays the keys of the hash, sorted alphabetically, and with each alternative marked with a single alphabetic character (its &quot;selector key&quot;).</p>
<p>For example, given:</p>

<pre>    prompt 'Choose...',
           -menu=&gt;{ 'live free'=&gt;1, 'die'=&gt;0, 'transcend'=&gt;-1 },
           '&gt;';
</pre>
<p>prompt() will display:</p>

<pre>    Choose...
        a. die
        b. live free
        c. transcend
    &gt; _
</pre>
<p>It will then only permit the user to enter a valid selector key (in the previous example: 'a', 'b', or 'c'). Once one of the alternatives is selected, prompt() will return the corresponding value from the hash (0, 1, or -1, respectively, in this case).</p>
<p>You can control the order in which keys are sorted, by prefixing one or more keys with an alphabetic control character (i.e. &quot;\cA&quot; to &quot;\cZ&quot;. The entire keys will still be sorted alphabetically, but the leading control characters will always sort before any other characters, and will then be automatically removed from the keys before they are displayed in the menu.</p>
<p>For example, given:</p>

<pre>    prompt 'Choose...',
           -menu=&gt;{ &quot;\cX live free&quot;=&gt;1,
                    &quot;\cY die&quot;=&gt;0,
                    &quot;\cZ transcend&quot;=&gt;-1 },
           '&gt;';
</pre>
<p>prompt() will display:</p>

<pre>    Choose...
        a. live free
        b. die
        c. transcend
    &gt; _
</pre>
<p>Note that the use of alphabetics as selector keys inherently limits the number of usable menu items to 52. See &quot;Numeric menus&quot; for a way to overcome this limitation.</p>
<p>A menu is treated like a special kind of prompt, so that any other prompt strings in the prompt() call will appear either before or after the menu of choices, depending on whether they appear before or after the menu specification in the call to prompt().</p>
<p>If an array is used to specify the choices:</p>

<pre>    prompt 'Choose...',
           -menu=&gt;[ 'live free', 'die', 'transcend' ],
           '&gt;';
</pre>
<p>then each array element is displayed (in the original array order) with a selector key:</p>

<pre>    Choose...
        a. live free
        b. die
        c. transcend
    &gt; _
</pre>
<p>and prompt() returns the element corresponding to the selection (i.e. it returns 'live free' if 'a' is entered, 'die' if 'b' is entered, or 'transcend' if 'c' is entered).</p>
<p>Hence, the difference between using an array and a hash is that the array allows you to control the order of items in the menu, whereas a hash allows you to show one thing (i.e. keys) but have something related (i.e. values) returned instead.</p>
<p>If the argument after &quot;-menu&quot; is a string or a reference to a string, the option splits the string on newlines, and treats the resulting list as if it were an array of choices. This is useful, for example, to request the user select a filename:</p>

<pre>    my $files = `ls`;
    prompt 'Select a file...', -menu=&gt;$files, '&gt;';
</pre>
<p>Numbered menus</p>
<p>As the previous examples indicate, each menu item is given a unique alphabetic selector key. However, if the &quot;-number&quot; or &quot;-integer&quot; option is specified as well:</p>

<pre>    prompt 'Choose...',
           -number,
           -menu=&gt;{ 'live free'=&gt;1, 'die'=&gt;0, 'transcend'=&gt;-1 },
           '&gt;';
</pre>
<p>prompt() will number each menu item instead, using consecutive integers as the selector keys:</p>

<pre>    Choose...
        1. die
        2. live free
        3. transcend
    &gt; _
</pre>
<p>This allows for an unlimited number of alternatives in a single menu, but prevents the use of &quot;-single&quot; for one-key selection from menus if the menu has more than nine items.</p>
<p>Hierarchical menus</p>
<p>If you use a hash to specify a menu, the values of the hash do not have to be strings. Instead, they can be references to nested hashes or arrays.</p>
<p>This allows you to create hierarchical menus, where a selection at the top level may lead to a secondary menu, etc. until an actual choice is possible. For example, the following call to prompt:</p>

<pre>    my $choices = {
        animates =&gt; {
            animals =&gt; {
                felines =&gt; [qw&lt;cat lion lynx&gt;],
                canines =&gt; [qw&lt;dog fox wolf&gt;],
                bovines =&gt; [qw&lt;cow ox buffalo&gt;],
            },
            fish =&gt; [qw&lt;shark carp trout bream&gt;],
        },
        inanimates =&gt; {
            rocks     =&gt; [qw&lt;igneous metamorphic sedimentary&gt;],
            languages =&gt; [qw&lt;Perl Python Ruby Tcl&gt;],
        },
    };
    my $result = prompt -1, 'Select a species...', -menu=&gt;$choices, '&gt; ';
</pre>
<p>might result in an interaction like this:</p>

<pre>    Select a species...
    a.  animates
    b.  inanimates
    &gt; a
    Select from animates:
    a.  animals
    b.  fish
    &gt; b
    Select from fish:
    a.  shark
    b.  carp
    c.  trout
    d.  bream
    &gt; c
</pre>
<p>At which point, prompt() would return the string 'trout'.</p>
<p>Note that you can nest an arbitrary number of hashes, but that each &quot;bottom&quot; level choice has to be either a single string, or an array of strings.</p>
<p>Navigating hierarchical menus</p>
<p>Within a hierarchical menu, the user must either select a valid option (by entering the corresponding letter), or else may request that they be taken back up a level in the hierarchy, by entering &quot;&lt;ESC&gt;&quot;. Pressing &quot;&lt;ESC&gt;&quot; at the top level of a menu causes the call to prompt() to immediately return with failure.</p>
<p><i>Simulating a command-line</i></p>

<p>&quot;-argv&quot;</p><p>&quot;-a&quot;</p> <p>The prompt() subroutine can be used to request that the user provide command-line arguments interactively. When requested, the input operation is only carried out if @ARGV is empty.</p>
<p>Whatever the user enters is broken into a list and assigned to @ARGV.</p>
<p>The input is first &quot;glob&quot;bed for file expansions, and has any environment variables (of the form $VARNAME interpolated). The resulting string is then broken into individual words, except where parts of it contain single or double quotes, the contents of which are always treated as a single string.</p>
<p>This feature is most useful during development, to allow a program to be run from within an editor, and yet pass it a variety of command-lines. The typical usage is (at the start of a program):</p>

<pre>    use IO::Prompter;
    BEGIN { prompt -argv }
</pre>
<p>However, because this pattern is so typical, there is a shortcut:</p>

<pre>    use IO::Prompter -argv;
</pre>
<p>You can also specify the name with which the program args, are to be prompted, in the usual way (i.e. by providing a prompt):</p>

<pre>    use IO::Prompter -argv, 'demo.pl';
</pre>
<p>Note, however, the critical difference between that shortcut (which calls &quot;prompt -argv&quot; when the module is loaded) and:</p>

<pre>    use IO::Prompter [-argv];
</pre>
<p>(which sets &quot;-argv&quot; as an automatic option for every subsequent call to prompt() in the current lexical scope).</p>
<p>Note too that the &quot;-argv&quot; option also implies &quot;-complete=&quot;'filenames'&gt;.</p>
<p><i>Input autocompletion</i></p>

<p>&quot;-comp[lete] =&gt; <i>SPECIFICATION</i>&quot;</p>
<p>When this option is specified, the prompt() subroutine will complete input using the specified collection of strings. By default, when completion is active, word completion is requested using the &quot;&lt;TAB&gt;&quot; key, but this can be changed by setting the $IO_PROMPTER_COMPLETE_KEY environment variable. Once completion has been initiated, you can use the completion key or else &quot;&lt;CTRL-N&gt;&quot; to advance to the next completion candidate. You can also use &quot;&lt;CTRL-P&gt;&quot; to back up to the previous candidate.</p>
<p>The specific completion mechanism can be defined either using a subroutine, an array reference, a hash reference, or a special string:</p>

<pre>    Specification       Possible completions supplied by...
      sub {...}         ...whatever non-subroutine specification
                        (as listed below) is returned when the
                        subroutine is called. The subroutine is passed
                        the words of the current input text, split on
                        whitespace, as its argument list.
        [...]           ...the elements of the array
        {...}           ...the keys of the hash
     'filenames'        ...the list of files supplied by globbing the
                        last whitespace-separated word of the input text
     'dirnames'         ...the list of directories supplied by globbing the
                        last whitespace-separated word of the input text
</pre>
<p>If an array or hash is used, only those elements or keys that begin with the last whitespace-separated word of the current input are offered as completions.</p>
<p>For example:</p>

<pre>    # Complete with the possible commands...
    my $next_cmd
        = prompt -complete =&gt; \%cmds;
    # Complete with valid usernames...
    my $user
        = prompt -complete =&gt; \@usernames;
    # Complete with valid directory names...
    my $file
        = prompt -complete =&gt; 'dirnames';
    # Complete with cmds on the first word, and filenames on the rest...
    my $cmdline
        = prompt -complete =&gt; sub { @_ &lt;= 1 ? \%cmds : 'filenames' };
</pre>
<p>Completing from your own input history</p>
<p>The prompt() subroutine also tracks previous input and allows you to complete with that instead. No special option is required, as the feature is enabled by default.</p>
<p>At the start of a prompted input, the user can cycle backwards through previous inputs by pressing &quot;&lt;CTRL-R&gt;&quot; (this can be changed externally by setting the $IO_PROMPTER_HISTORY_KEY environment variable, or internally by assigning a new keyname to $ENV{IO_PROMPTER_HISTORY_KEY}). After the first &quot;&lt;CTRL-R&gt;&quot;, subsequent &quot;&lt;CTRL-R&gt;&quot;'s will recall earlier inputs. You can also use &quot;&lt;CTRL-N&gt;&quot; and &quot;&lt;CTRL-P&gt;&quot; (as in user-specified completions) to move back and forth through your input history.</p>
<p>If the user has already typed some input, the completion mechanism will only show previous inputs that begin with that partial input.</p>
<p>History sets</p>
<dl> 
<dt>&quot;-h[NAME]&quot;</dt> 
 
<dt>&quot;-hist[ory] [=&gt; NAME]&quot;</dt> 

</dl>
<p>By default, IO::Prompter tracks every call to prompt() within a program, and accumulates a single set of history completions for all of them. That means that, at any prompt, &quot;&lt;CTRL-R&gt;&quot; will take the user back through <i>every</i> previous input, regardless of which call to prompt() originally retrieved it.</p>
<p>Sometimes that's useful, but sometimes you might prefer that different calls to prompt() retained distinct memories. For example, consider the following input loop:</p>

<pre>    while (my $name = prompt 'Name:') {
        my $grade   = prompt 'Grade:', -integer;
        my $comment = prompt 'Comment:';
        ...
    }
</pre>
<p>If you're entering a name, there's no point in prompt() offering to complete it with previous grades or comments. In fact, that's just annoying.</p>
<p>IO::Prompter allows you to specify that a particular call to prompt() belongs to a particular &quot;history set&quot;. Then it completes input history using only the history of those calls belonging to the same history set.</p>
<p>So the previous example could be improved like so:</p>

<pre>    while (my $name = prompt 'Name:', -hNAME) {
        my $grade   = prompt 'Grade:', -hGRADE, -integer;
        my $comment = prompt 'Comment:', -hOTHER;
        ...
    }
</pre>
<p>Now, when prompting for a name, only those inputs in the 'NAME' history set will be offered as history completions. Likewise only previous grades will be recalled when prompting for grades and earlier only comments when requesting comments.</p>
<p>If you specify the &quot;-h&quot; or &quot;-history&quot; option without providing the name of the required history set, prompt() uses the prompt text itself as the name of the call's history set. So the previous example would work equally well if written:</p>

<pre>    while (my $name = prompt 'Name:', -h) {
        my $grade   = prompt 'Grade:', -h, -integer;
        my $comment = prompt 'Comment:', -h;
        ...
    }
</pre>
<p>though now the names of the respective history sets would now be 'Name: ', 'Grade: ', and 'Comment: '. This is by far the more common method of specifying history sets, with explicitly named sets generally only being used when two or more separate calls to prompt() have to share a common history despite using distinct prompts. For example:</p>

<pre>    for my $n (1..3) {
        $address .= prompt &quot;Address (line $n):&quot;, -hADDR;
    }
</pre>
<p>If you specify 'NONE' as the history set, the input is not recorded in the history. This is useful when inputting passwords.</p>
<p>Configuring the autocompletion interaction</p>
<p>By default, when user-defined autocompletion is requested, the prompt() subroutine determines the list of possible completions, displays it above the prompt, and completes to the longest common prefix. If the completion key is pressed again immediately, the subroutine then proceeds to complete with each possible completion in a cyclic sequence. This is known as &quot;list+longest full&quot; mode.</p>
<p>On the other hand, when historical completion is requested, prompt() just immediately cycles through previous full inputs. This is known as &quot;full&quot; mode.</p>
<p>You can change these behaviours by setting the $IO_PROMPTER_COMPLETE_MODES and $IO_PROMPTER_HISTORY_MODES environment variables <i>before the module is loaded</i> (either in your shell, or in a &quot;BEGIN&quot; block before the module is imported).</p>
<p>Specifically, you can set the individual string values of either of these variables to a whitespace-separated sequence containing any of the following:</p>

<pre>    list         List all options above the input line
    longest      Complete to the longest common prefix
    full         Complete with each full match in turn
</pre>
<p>For example:</p>

<pre>    # Just list options without actually completing...
    BEGIN{ $ENV{IO_PROMPTER_COMPLETE_MODES} = 'list'; }
    # Just cycle full alternatives on each &lt;TAB&gt;...
    BEGIN{ $ENV{IO_PROMPTER_COMPLETE_MODES} = 'full'; }
    # For history completion, always start with the
    # longest common prefix on the first &lt;CTRL-R&gt;,
    # then just list the alternatives on a subsequent press...
    BEGIN{ $ENV{IO_PROMPTER_HISTORY_MODES} = 'longest list'; }
</pre>
<p><i>Specifying what to return by default</i></p>

<p>&quot;-DEF[AULT] =&gt; <i>STRING</i>&quot;</p><p>&quot;-def[ault] =&gt; <i>STRING</i>&quot;</p>
<p>&quot;-d<i>STRING</i>&quot;</p> <p>If a default value is specified, that value will be returned if the user enters an empty string at the prompt (i.e. if they just hit &quot;&lt;ENTER&gt;/&lt;RETURN&gt;&quot; immediately) or if the input operation times out under the &quot;timeout&quot; option.</p>
<p>Note that the default value is not added to the prompt, unless you do so yourself. A typical usage might therefore be:</p>

<pre>    my $frequency
        = prompt &quot;Enter polling frequency [default: $DEF_FREQ]&quot;,
                 -num, -def=&gt;$DEF_FREQ;
</pre>
<p>You can determine if the default value was autoselected (as opposed to the same value being typed in explicitly) by calling the defaulted() method on the object returned by prompt(), like so:</p>

<pre>    if ($frequency-&gt;defaulted) {
        say &quot;Using default frequency&quot;;
    }
</pre>
<p>If you use the &quot;-must&quot; option any default value must also satisfy all the constraints you specify, unless you use the &quot;-DEFAULT&quot; form, which skips constraint checking when the default value is selected.</p>
<p>If you use the &quot;-menu&quot; option, the specified default value will be returned immediately &quot;&lt;ENTER&gt;/&lt;RETURN&gt;&quot; is pressed, regardless of the depth you are within the menu. Note that the default value specifies the value to be returned, not the selector key to be entered. The default value does not even have to be one of the menu choices.</p>
<p><i>Specifying what to echo on input</i></p>

<p>&quot;-echo =&gt; <i>STR</i>&quot;</p><p>&quot;-e<i>STR</i>&quot;</p> <p>When this option is specified, the prompt() subroutine will echo the specified string once for each character that is entered. Typically this would be used to shroud a password entry, like so:</p>

<pre>    # Enter password silently:
    my $passwd
        = prompt 'Password:', -echo=&gt;&quot;&quot;;
    # Echo password showing only asterisks:
    my $passwd
        = prompt 'Password:', -echo=&gt;&quot;*&quot;;
</pre>
<p>As a special case, if the &quot;-echo&quot; value contains a slash (&quot;/&quot;) and the any of the &lt;-yesno&gt; options is also specified, the substring before the slash is taken as the string to echo for a 'yes' input, and the substring after the slash is echoed for a 'no' input.</p>
<p>Note that this option is only available when the Term::ReadKey module is installed. If it is used when that module is not available, a warning will be issued.</p>
<p>Specifying how to echo on input</p>
<p>&quot;-echostyle =&gt; <i>SPECIFICATION</i>&quot;</p>
<p>The &quot;-echostyle&quot; option works for the text the user types in the same way that the &quot;-style&quot; option works for the prompt. That is, you can specify the style and colour in which the user's input will be rendered like so:</p>

<pre>    # Echo password showing only black asterisks on a red background:
    my $passwd
        = prompt 'Password:', -echo=&gt;&quot;*&quot;, -echostyle=&gt;'black on red';
</pre>
<p>Note that &quot;-echostyle&quot; is completely independent of &quot;-echo&quot;:</p>

<pre>    # Echo user's name input in bold white:
    my $passwd
        = prompt 'Name:', -echostyle=&gt;'bold white';
</pre>
<p>The &quot;-echostyle&quot; option requires &quot;Term::ANSIColor&quot;, and will be silently ignored if that module is not available.</p>
<p>Input editing</p>
<p>When the Term::ReadKey module is available, prompt() also honours a subset of the usual input cursor motion commands:</p>
<dl> 
<dt>&quot;CTRL-B&quot;</dt> 
<dd>Move the cursor back one character</dd> 
<dt>&quot;CTRL-F&quot;</dt> 
<dd>Move the cursor forward one character</dd> 
<dt>&quot;CTRL-A&quot;</dt> 
<dd>Move the cursor to the start of the input</dd> 
<dt>&quot;CTRL-E&quot;</dt> 
<dd>Move the cursor to the end of the input</dd>
</dl>
<p><i>Specifying when input should fail</i></p>

<p>&quot;-fail =&gt; <i>VALUE</i>&quot;</p><p>&quot;-f<i>STRING</i>&quot;</p> <p>If this option is specified, the final input value is compared with the associated string or value, by smartmatching just before the call to prompt() returns. If the two match, prompt() returns a failure value. This means that instead of writing:</p>

<pre>    while (my $cmd = prompt '&gt;') {
        last if $cmd eq 'quit';
        ...
    }
</pre>
<p>you can just write:</p>

<pre>    while (my $cmd = prompt '&gt;', -fail=&gt;'quit') {
        ...
    }
</pre>
<p><i>Specifying when input should fail immediately</i></p>

<p>&quot;-cancel =&gt; <i>VALUE</i>&quot;</p><p>&quot;-f<i>STRING</i>&quot;</p> <p>If this option is specified, then each individual input character is compared with the associated string or value, by smartmatching during the input process. If any individual input character matches the string/value, prompt() immediately returns a failure value.</p>
<p>Note that this is not the same as the behaviour &quot;-fail&quot; option. A &quot;-fail&quot; waits for the entire input to be completed (typically for a RETURN to be entered) and <i>then</i> tests for failure. A &quot;-cancel&quot; tests each input character as it is entered and fails immediately if any input matches the cancellation condition.</p>
<p>Do, for example, to cancel a prompt whenever an ESCAPE character is entered:</p>

<pre>    my $input = prompt '&gt;', -cancel =&gt; &quot;\e&quot;;
</pre>
<p>Note that (as long as Term::ReadKey is available) the cancellation test is performed before any other internal processing, so you can set the cancellation criterion to be any character, including characters like CNTL-A or TAB, which otherwise have special meanings to prompt().</p>
<p>Note too that the cancellation criterion is tested against each individual character as it is entered, <b>not</b> against the cumulative input so far. If you need to cancel a call to prompt() based on accumulated input, you need to track that yourself. For example, if your cancellation test is the presence of three consecutive exclamation marks:</p>

<pre>    my $input = prompt '&gt;', -cancel =&gt; sub ($nextchar) {
                                state $input;
                                $input .= $nextchar;
                                return $input =~ /!!!/;
                            };
</pre>
<p><i>Constraining what can be typed</i></p>
<dl> 
<dt>&quot;-guar[antee] =&gt; SPEC&quot;</dt> 

</dl>
<p>This option allows you to control what input users can provide. The specification can be a regex or a reference to an array or a hash.</p>
<p>If the specification is a regex, that regex is matched against the input so far, every time an extra character is input. If the regex ever fails to match, the guarantee fails.</p>
<p>If the specification is an array, the input so far is matched against the same number of characters from the start of each of the (string) elements of the array. If none of these substrings match the input, the guarantee fails.</p>
<p>If the specification is a hash, the input so far is matched against the same number of characters from the start of each key of the hash. If none of these substrings match the input, the guarantee fails.</p>
<p>If the guarantee fails, the input is rejected (just as the &quot;-must&quot; option does). However, unlike &quot;-must&quot;, &quot;-guarantee&quot; rejects the input character-by-character as it typed, and <i>before</i> it is even echoed. For example, if your call to prompt() is:</p>

<pre>    my $animal = prompt -guarantee=&gt;['cat','dog','cow'];
</pre>
<p>then at the prompt:</p>

<pre>    &gt; _
</pre>
<p>you will only be able to type in 'c' or 'd'. If you typed 'c', then you would only be able to type 'a' or 'o'. If you then typed 'o', you would only be able to type 'w'.</p>
<p>In other words, &quot;-guarantee&quot; ensures that you can only type in a valid input, and simply ignores any typing that would not lead to such an input.</p>
<p>To help users get the input right, specifying &quot;-guarantee&quot; as an array or hash reference also automatically specifies a &quot;-complete&quot; option with the array or hash as its completion list as well. So, whenever a &quot;-guarantee&quot; is in effect, the user can usually autocomplete the acceptable inputs.</p>
<p>Note, however, that &quot;-guarantee&quot; can only reject (or autocomplete) input as it is typed if the Term::ReadKey module is available. If that module cannot be loaded, &quot;-guarantee&quot; only applies its test after the &quot;&lt;ENTER&gt;/&lt;RETURN&gt;&quot; key is pressed, and there will be no autocompletion available.</p>
<p>Constraining input to numbers</p>
<dl> 
<dt>&quot;-i&quot;</dt> 
 
<dt>&quot;-integer [=&gt; SPEC]&quot;</dt> 
 
<dt>&quot;-n&quot;</dt> 
 
<dt>&quot;-num[ber] [=&gt; SPEC]&quot;</dt> 

</dl>
<p>If any of these options are specified, prompt() will only accept a valid integer or number as input, and will reprompt until one is entered.</p>
<p>If you need to restrict the kind of number further (say, to positive integers), you can supply an extra constraint as an argument to the long-form option. Any number entered must satisfy this constraint by successfully smart-matching it. For example:</p>

<pre>    $rep_count = prompt 'How many reps?', -integer =&gt; sub{ $_ &gt; 0 };
    $die_roll = prompt 'What did you roll?', -integer =&gt; [1..6];
    $factor = prompt 'Prime factor:', -integer =&gt; \&amp;is_prime;
    $score = prompt 'Enter score:', -number =&gt; sub{ 0 &lt;= $_ &amp;&amp; $_ &lt;= 100 };
</pre>
<p>If the constraint is specified as a subroutine, the entered number will be passed to it both as its single argument and in $_.</p>
<p>You cannot pass a scalar value directly as a constraint, except those strings listed below. If you want a scalar value as a constraint, use a regex or array reference instead:</p>

<pre>    # Wrong...
    $answer = prompt &quot;What's the ultimate answer?&quot;,
                      -integer =&gt; 42;
    # Use this instead...
    $answer = prompt &quot;What's the ultimate answer?&quot;,
                     -integer =&gt; qr/^42$/;
    # Or this...
    $answer = prompt &quot;What's the ultimate answer?&quot;,
                     -integer =&gt; [42];
</pre>
<p>Only the following strings may be passed directly as scalar value constraints. They do mot match exactly, but instead act as specifiers for one or more built-in constraints. You can also pass a string that contains two or more of them, separated by whitespace, in which case they must all be satisfied. The specifiers are:</p>
<dl> 
<dt>'pos' or 'positive'</dt> 
<dd>The number must be greater than zero</dd> 
<dt>'neg' or 'negative'</dt> 
<dd>The number must be less than zero</dd> 
<dt>'zero'</dt> 
<dd>The number must be equal to zero</dd> 
<dt>'even' or 'odd'</dt> 
<dd>The number must have the correct parity</dd>
</dl>
<p>You can also prepend &quot;non&quot; to any of the above to reverse their meaning.</p>
<p>For example:</p>

<pre>    $rep_count = prompt 'How much do you bid?', -number =&gt; 'positive';
    $step_value = prompt 'Next step:', -integer =&gt; 'even nonzero';
</pre>
<p>Constraining input to filenames</p>
<dl> 
<dt>&quot;-f&quot;</dt> 
 
<dt>&quot;-filenames&quot;</dt> 

</dl>
<p>You can tell prompt() to accept only valid filenames, using the &quot;-filenames&quot; option (or its shortcut: &quot;-f&quot;).</p>
<p>This option is equivalent to the options:</p>

<pre>    -must =&gt; {
        'File must exist'       =&gt; sub { -e },
        'File must be readable' =&gt; sub { -r },
    },
    -complete =&gt; 'filenames',
</pre>
<p>In other words &quot;-filenames&quot; requires prompt() to accept only the name of an existing, readable file, and it also activates filename completion.</p>
<p>Constraining input to &quot;keyletters&quot;</p>
<dl> 
<dt>&quot;-k&quot;</dt> 
 
<dt>&quot;-key[let[ter]][s]&quot;</dt> 

</dl>
<p>A common interaction is to offer the user a range of actions, each of which is specified by keying a unique letter, like so:</p>

<pre>    INPUT:
    given (prompt '[S]ave, (R)evert, or (D)iscard:', -default=&gt;'S') {
        when (/R/i) { revert_file()  }
        when (/D/i) { discard_file() }
        when (/S/i) { save_file()    }
        default     { goto INPUT;    }
    }
</pre>
<p>This can be cleaned up (very slightly) by using a guarantee:</p>

<pre>    given (prompt '[S]ave, (R)evert, or (D)iscard:', -default=&gt;'S',
                  -guarantee=&gt;qr/[SRD]/i
    ) {
        when (/R/i) { revert_file()  }
        when (/D/i) { discard_file() }
        default     { save_file()    }
    }
</pre>
<p>However, it's still annoying to have to specify the three key letters twice (and the default choice three times) within the call to prompt(). So IO::Prompter provides an option that extracts this information directly from the prompt itself:</p>

<pre>    given (prompt '[S]ave, (R)evert, or (D)iscard:', -keyletters) {
        when (/R/i) { revert_file()  }
        when (/D/i) { discard_file() }
        default     { save_file()    }
    }
</pre>
<p>This option scans the prompt string and extracts any purely alphanumeric character sequences that are enclosed in balanced brackets of any kind (square, angle, round, or curly). It then makes each of these character sequences a valid input (by implicitly setting the &quot;-guarantee&quot; option), and adds the first option in square brackets (if any) as the &quot;-default&quot; value of the prompt.</p>
<p>Note that the key letters don't have to be at the start of a word, don't have to be a single character, and can be either upper or lower case. For example:</p>

<pre>    my $action = prompt -k, '(S)ave, Save(a)ll, (Ex)it without saving';
</pre>
<p>Multi-character key letters are often a good choice for options with serious or irreversible consequences.</p>
<p>A common idiom with key letters is to use the &quot;-single&quot; option as well, so that pressing any key letter immediately completes the input, without the user having to also press &quot;&lt;ENTER&gt;/&lt;RETURN&gt;&quot;:</p>

<pre>    given (prompt -k1, '[S]ave, (R)evert, or (D)iscard:') {
        when (/R/i) { revert_file()  }
        when (/D/i) { discard_file() }
        default     { save_file()    }
    }
</pre>
<p><i>Monitoring input</i></p>
<dl> 
<dt>&quot;-monitor =&gt; SUBREF&quot;</dt> 

</dl>
<p>This option allows you to specify a subroutine that will be called after each character is input. This subroutine will be passed two arguments: a string containing the input so far, and a hash reference containing various options passed into the call to prompt() (specifically: &quot;-prompt&quot;, &quot;-style&quot;, and &quot;-echostyle&quot;).</p>
<p>The hashref contains an extra key (&quot;-cursor_pos&quot;) whose value is the current location of the input cursor within the string. This is typically one character past the end of the string, but see &quot;Input editing&quot;.</p>
<p>The subroutine can perform any actions you choose: set variables, validate input, print out a response to each input character.</p>
<p>If the subroutine prints anything out that will, of course, mess up the prompt and input echoing, so in that case the prompt will automatically be redrawn. The prompt is also redrawn if the monitor subroutine throws an exception.</p>
<p>Monitor subroutines are useful for prvoding extra information during an input process. For example, when prompting for a filepath, as the path is being typed in you could echo all (partially) matching files with something like:</p>

<pre>    my $path = prompt 'File path:',
                      -monitor =&gt; sub ($path, $opts) {
                                     clear_screen();
                                     say for glob(&quot;$path*&quot;);
                                  };
</pre>
<p><i>Preserving terminal newlines</i></p>
<dl> 
<dt>&quot;-l&quot;</dt> 
 
<dt>&quot;-line&quot;</dt> 

</dl>
<p>The (encapsulated) string returned by prompt() is automatically chomped by default. To prevent that chomping, specify this option.</p>
<p><i>Constraining what can be returned</i></p>
<dl> 
<dt>&quot;-must =&gt; HASHREF&quot;</dt> 

</dl>
<p>This option allows you to specify requirements and constraints on the input string that is returned by prompt(). These limitations are specified as the values of a hash.</p>
<p>If the &quot;-must&quot; option is specified, once input is complete every value in the specified hash is smartmatched against the input text. If any of them fail to match, the input is discarded, the corresponding hash key is printed as an error message, and the prompt is repeated.</p>
<p>Note that the values of the constraint hash cannot be single strings or numbers, except for certain strings (such as 'pos', 'nonzero', or 'even', as described in &quot;Constraining input to numbers&quot;).</p>
<p>If you want to constrain the input to a single string or number (a very unusual requirement), just place the value in an array, or match it with a regex:</p>

<pre>    # This doesn't work...
    my $magic_word = prompt &quot;What's the magic word?&quot;,
                            -must =&gt; { 'be polite' =&gt; 'please' };
    # Use this instead...
    my $magic_word = prompt &quot;What's the magic word?&quot;,
                            -must =&gt; { 'be polite' =&gt; ['please'] };
    # Or, better still...
    my $magic_word = prompt &quot;What's the magic word?&quot;,
                            -must =&gt; { 'be polite' =&gt; qr/please/i };
</pre>
<p>The &quot;-must&quot; option allows you to test inputs against multiple conditions and have the appropriate error messages for each displayed. It also ensures that, when prompt() eventually returns, you are guaranteed that the input meets all the specified conditions.</p>
<p>For example, suppose the user is required to enter a positive odd prime number less than 100. You could enforce that with:</p>

<pre>    my $opnlt100 = prompt 'Enter your guess:',
                          -integer,
                          -must =&gt; { 'be odd'                 =&gt; 'odd',
                                     'be in range'            =&gt; [1..100],
                                     'It must also be prime:' =&gt; \&amp;isprime,
                                   };
</pre>
<p>Note that, if the error message begins with anything except an uppercase character, the prompt is reissued followed by the error message in parentheses with the word &quot;must&quot; prepended (where appropriate). Otherwise, if the error message does start with an uppercase character, the prompt is not reissued and the error message is printed verbatim. So a typical input sequence for the previous example might look like:</p>

<pre>    Enter your guess: 101
    Enter your guess: (must be in range) 42
    It must also be prime: 2
    Enter your guess: (must be odd) 7
</pre>
<p>at which point, the call to prompt() would accept the input and return.</p>
<p>See also the &quot;-guarantee&quot; option, which allows you to constrain inputs as they are typed, rather than after they are entered.</p>
<p><i>Changing how returns are echoed</i></p>
<dl> 
<dt>&quot;-r[STR]&quot;</dt> 
 
<dt>&quot;-ret[urn] [=&gt; STR]&quot;</dt> 

</dl>
<p>When &quot;&lt;ENTER&gt;/&lt;RETURN&gt;&quot; is pressed, prompt() usually echoes a carriage return. However, if this option is given, prompt() echoes the specified string instead. If the string is omitted, it defaults to &quot;\n&quot;.</p>
<p>For example:</p>

<pre>    while (1) {
        my $expr = prompt 'Calculate:', -ret=&gt;' = ';
        say evaluate($expr);
    }
</pre>
<p>would prompt for something like this:</p>

<pre>    Calculate: 2*3+4^5_
</pre>
<p>and when the &quot;&lt;ENTER&gt;/&lt;RETURN&gt;&quot; key is pressed, respond with:</p>

<pre>    Calculate: 2*3+4^5 = 1030
    Calculate: _
</pre>
<p>The string specified with &quot;-return&quot; is also automatically echoed if the &quot;-single&quot; option is used, or if an input is cancelled via the &quot;-cancel&quot; option. So if you don't want the automatic carriage return that &quot;-single&quot; mode or &quot;-cancel&quot; supplies, specify &quot;-return=&gt;&quot;&quot;&quot;.</p>
<p><i>Single-character input</i></p>
<dl> 
<dt>&quot;-s&quot;</dt> 
 
<dt>-1</dt> 
 
<dt>&quot;-sing[le]&quot;</dt> 

</dl>
<p>This option causes prompt() to return immediately once any single character is input. The user does not have to push the &quot;&lt;ENTER&gt;/&lt;RETURN&gt;&quot; key to complete the input operation. &quot;-single&quot; mode input is only available if the Term::ReadKey module can be loaded.</p>
<p>By default, prompt() echoes the single character that is entered. Use the &quot;-echo&quot; option to change or prevent that.</p>

<pre>    # Let user navigate through maze by single, silent keypresses...
    while ($nextdir = prompt &quot;\n&quot;, -single, -echo, -guarantee=&gt;qr/[nsew]/) {
        move_player($nextdir);
    }
</pre>
<p>Unless echoing has been disabled, by default prompt() also supplies a carriage return after the input character. Use the &quot;-return&quot; option to change that behaviour. For example, this:</p>

<pre>    my $question = &lt;&lt;END_QUESTION;
    Bast is the goddess of: (a) dogs  (b) cats  (c) cooking  (d) war?
    Your answer:
    END_QUESTION
    my $response = prompt $question, -1, -return=&gt;' is ', -g=&gt;['a'..'d'];
    say $response eq $answer ? 'CORRECT' : 'incorrect';
</pre>
<p>prompts like this:</p>

<pre>    Bast is the goddess of: (a) dogs  (b) cats  (c) cooking  (d) war?
    Your answer: _
</pre>
<p>accepts a single character, like so:</p>

<pre>    Bast is the goddess of: (a) dogs  (b) cats  (c) cooking  (d) war?
    Your answer: b_
</pre>
<p>and completes the line thus:</p>

<pre>    Bast is the goddess of: (a) dogs  (b) cats  (c) cooking  (d) war?
    Your answer: b is CORRECT
    _
</pre>
<p><i>Returning raw data</i></p>
<dl> 
<dt>&quot;-v&quot;</dt> 
 
<dt>&quot;-verb[atim]&quot;</dt> 

</dl>
<p>Normally, prompt() returns a special object that contains the text input, the success value, and other information such as whether the default was selected and whether the input operation timed out.</p>
<p>However, if you prefer to have prompt() just return the input text string directly, you can specify this option.</p>
<p>Note however that, under &quot;-verbatim&quot;, the input is still autochomped (unless you also specify the &quot;-line&quot; option.</p>
<p><i>Prompting on a clear screen</i></p>
<dl> 
<dt>&quot;-w&quot;</dt> 
 
<dt>&quot;-wipe[first]&quot;</dt> 

</dl>
<p>If this option is present, prompt() prints 1000 newlines before printing its prompt, effectively wiping the screen clear of other text.</p>
<p>If the &quot;-wipefirst&quot; variant is used, the wipe will only occur if the particular call to prompt() is the first such call anywhere in your program. This is useful if you'd like the screen cleared at the start of input only, but you're not sure which call to prompt() will happen first: just use &quot;-wipefirst&quot; on all possible initial calls and only the actual first call will wipe the screen.</p>
<p><i>Requesting confirmations</i></p>
<dl> 
<dt>&quot;-y[n]&quot; or &quot;-Y[N]&quot;</dt> 
 
<dt>&quot;-yes[no]&quot; or &quot;-Yes[No]&quot;</dt> 
 
<dt>&quot;-yes[no] =&gt; COUNT&quot; or &quot;-Yes[No] =&gt; COUNT&quot;</dt> 

</dl>
<p>This option invokes a special mode that can be used to confirm (or deny) something. If one of these options is specified, &quot;prompt&quot; still returns the user's input, but the success or failure of the object returned now depends on what the user types in.</p>
<p>A true result is returned if 'y' is the first character entered. If the flag includes an &quot;n&quot; or &quot;N&quot;, a false result is returned if 'n' is the first character entered (and any other input causes the prompt to be reissued). If the option doesn't contain an &quot;n&quot; or &quot;N&quot;, any input except 'y' is treated as a &quot;no&quot; and a false value is returned.</p>
<p>If the option is capitalized (&quot;-Y&quot; or &quot;-YN&quot;), the first letter of the input must be likewise a capital (this is a handy means of slowing down automatic unthinking &quot;y&quot;...&quot;Oh no!&quot; responses to potentially serious decisions).</p>
<p>This option is most often used in conjunction with the &quot;-single&quot; option, like so:</p>

<pre>    $continue = prompt(&quot;Continue? &quot;, -yn1);
</pre>
<p>so that the user can just hit &quot;y&quot; or &quot;n&quot; to continue, without having to hit &quot;&lt;ENTER&gt;/&lt;RETURN&gt;&quot; as well.</p>
<p>If the optional <i>COUNT</i> argument is supplied, the prompting is repeated that many times, with increasingly insistent requests for confirmation. The answer must be &quot;yes&quot; in each case for the final result to be true. For example:</p>

<pre>    $rm_star = prompt(&quot;Do you want to delete all files? &quot;, -Yes=&gt;3 );
</pre>
<p>might prompt:</p>

<pre>    Do you want to delete all files?  Y
    Really?  Y
    Are you sure?  Y
</pre>
<p><i>Bundling short-form options</i></p>
<p>You can bundle together any number of short-form options, including those that take string arguments. For example, instead of writing:</p>

<pre>    if (prompt &quot;Continue? &quot;, -yes, -1, -t10, -dn) {
</pre>
<p>you could just write:</p>

<pre>    if (prompt &quot;Continue? &quot;, -y1t10dn) {...}
</pre>
<p>This often does <i>not</i> improve readability (as the preceding example demonstrates), but is handy for common usages such as &quot;-y1&quot; (&quot;ask for confirmation, don't require an &quot;&lt;ENTER&gt;/&lt;RETURN&gt;&quot;) or &quot;-vl&quot; (&quot;Return a verbatim and unchomped string&quot;).</p>
<p><i>Escaping otherwise-magic options</i></p>

<p>&quot;-_&quot;</p>
<p>The &quot;-_&quot; option exists only to be an explicit no-op. It allows you to specify short-form options that would otherwise be interpreted as Perl file operators or other special constructs, simply by prepending or appending a &quot;_&quot; to them. For example:</p>

<pre>    my $input
        = prompt -l_;  # option -l, not the -l file operator.
</pre>
<p>The following single-letter options require an underscore to chaperone them when they're on their own: &quot;-e&quot;, &quot;-l&quot;, &quot;-r&quot;, &quot;-s&quot;, &quot;-w&quot;, and &quot;-y&quot;. However, an underscore is not required if two or more are bundled together.</p> <h3>Useful useless uses of prompt()</h3>
<p>Normally, in a void context, a call to prompt() issues a warning that you are doing an input operation whose input is immediately thrown away.</p>
<p>There is, however, one situation where this useless use of prompt() in a void context is actually useful:</p>

<pre>    say $data;
    prompt('END OF DATA. Press any key to exit', -echo, -single);
    exit;
</pre>
<p>Here, we're using prompt simply to pause the application after the data is printed. It doesn't matter what the user types in; the typing itself is the message (and the message is &quot;move along&quot;).</p>
<p>In such cases, the &quot;useless use...&quot; warning can be suppressed using the &quot;-void&quot; option:</p>

<pre>    say $data;
    prompt('END OF DATA. Press any key to exit', -echo, -single, -void);
    exit;
</pre> <h3>Simulating input</h3>
<p>IO::Prompter provides a mechanism with which you can &quot;script&quot; a sequence of inputs to an application. This is particularly useful when demonstrating software during a presentation, as you do not have to remember what to type, or concentrate on typing at all.</p>
<p>If you pass a string as an argument to &quot;use IO::Prompter&quot;, the individual lines of that string are used as successive input lines to any call to prompt(). So for example, you could specify several sets of input data, like so:</p>

<pre>    use IO::Prompter &lt;&lt;END_DATA
    Leslie
    45
    165
    Jessie
    28
    178
    Dana
    12
    120
    END_DATA
</pre>
<p>and then read this data in an input loop:</p>

<pre>    while (my $name   = prompt 'Name:') {
           my $age    = prompt 'Age:';
           my $height = prompt 'Height:';
           process($name, $age, $height);
    }
</pre>
<p>Because the &quot;use IO::Prompter&quot; supplies input data, the three calls to prompt() will no longer read data from *ARGV. Instead they will read it from the supplied input data.</p>
<p>Moreover, each call to prompt() will simulate the typing-in process automatically. That is, prompt() uses a special input mode where, each time you press a keyboard letter, it echoes not that character, but rather the next character from the specified input. The effect is that you can just type on the keyboard at random, but have the correct input appear. This greatly increases the convincingness of the simulation.</p>
<p>If at any point, you hit &quot;&lt;ENTER&gt;/&lt;RETURN&gt;&quot; on the keyboard, prompt() finishes typing in the input for you (using a realistic typing speed), and returns the input string. So you can also just hit &quot;&lt;ENTER&gt;/&lt;RETURN&gt;&quot; when the prompt first appears, to have the entire line of input typed for you.</p>
<p>Alternatively, if you hit &quot;&lt;ESC&gt;&quot; at any point, prompt() escapes from the simulated input mode for that particular call to prompt(), and allows you to (temporarily) type text in directly. If you enter only a single &quot;&lt;ESC&gt;&quot;, then prompt() throws away the current line of simulated input; if you enter two &quot;&lt;ESC&gt;&quot;'s, the simulated input is merely deferred to the next call to prompt().</p>
<p>All these keyboard behaviours require the Term::ReadKey module to be available. If it isn't, prompt() falls back on a simpler simulation, where it just autotypes each entire line for you and pauses at the end of the line, waiting for you to hit &quot;&lt;ENTER&gt;/&lt;RETURN&gt;&quot; manually.</p>
<p>Note that any line of the simulated input that begins with a &lt;CTRL-D&gt; or &lt;CTRL-Z&gt; is treated as an input failure (just as if you'd typed that character as input).</p> <h2>DIAGNOSTICS</h2>
<p>All non-fatal diagnostics can be disabled using a &quot;no warnings&quot; with the appropriate category.</p>
<dl> 
<dt>&quot;prompt(): Can't open *ARGV: %s&quot;</dt> 
<dd>(F) By default, prompt() attempts to read input from <br/> the *ARGV filehandle. However, it failed to open <br/> that filehandle. The reason is specified at the end of <br/> the message.</dd> 
<dt>&quot;prompt(): Missing value for %s (expected %s)&quot;</dt> 
<dd>(F) A named option that requires an argument was specified, <br/> but no argument was provided after the option. See <br/> &quot;Summary of options&quot;.</dd> 
<dt>&quot;prompt(): Invalid value for %s (expected %s)&quot;</dt> 
<dd>(F) The named option specified expects an particular type <br/> of argument, but found one of an incompatible type <br/> instead. See &quot;Summary of options&quot;.</dd> 
<dt>&quot;prompt(): Unknown option %s ignored&quot;</dt> 
<dd>(W misc) prompt() was passed a string starting with <br/> a hyphen, but could not parse that string as a <br/> valid option. The option may have been misspelt. <br/> Alternatively, if the string was supposed to be <br/> (part of) the prompt, it will be necessary to use <br/> the &quot;-prompt&quot; option to specify it.</dd> 
<dt>&quot;prompt(): Unexpected argument (% ref) ignored&quot;</dt> 
<dd>(W reserved) prompt() was passed a reference to <br/> an array or hash or subroutine in a position <br/> where an option flag or a prompt string was <br/> expected. This may indicate that a string <br/> variable in the argument list didn't contain <br/> what was expected, or a reference variable was <br/> not properly dereferenced. Alternatively, the <br/> argument may have been intended as the <br/> argument to an option, but has become <br/> separated from it somehow, or perhaps the <br/> option was deleted without removing the <br/> argument as well.</dd> 
<dt>&quot;Useless use of prompt() in void context&quot;</dt> 
<dd>(W void) prompt() was called but its return value was <br/> not stored or used in any way. Since the <br/> subroutine has no side effects in void context, <br/> calling it this way achieves nothing. Either make <br/> use of the return value directly or, if the usage <br/> is deliberate, put a &quot;scalar&quot; in front of the <br/> call to remove the void context.</dd> 
<dt>&quot;prompt(): -default value does not satisfy -must constraints&quot;</dt> 
<dd>(W misc) The &quot;-must&quot; flag was used to specify one or more <br/> input constraints. The &quot;-default&quot; flag was also <br/> specified. Unfortunately, the default value <br/> provided did not satisfy the requirements <br/> specified by the &quot;-must&quot; flag. The call to <br/> prompt() will still go ahead (after issuing the <br/> warning), but the default value will never be <br/> returned, since the constraint check will reject <br/> it. It is probably better simply to include the <br/> default value in the list of constraints.</dd> 
<dt>&quot;prompt(): -keyletters found too many defaults&quot;</dt> 
<dd>(W ambiguous) The &quot;-keyletters&quot; option was specified, <br/> but analysis of the prompt revealed two or <br/> more character sequences enclosed in square <br/> brackets. Since such sequences are taken to <br/> indicate a default value, having two or more <br/> makes the default ambiguous. The prompt <br/> should be rewritten with no more than one set <br/> of square brackets.</dd> 
<dt>&quot;Warning: next input will be in plaintext&quot;</dt> 
<dd>(W bareword) The prompt() subroutine was called with <br/> the &quot;-echo&quot; flag, but the Term::ReadKey <br/> module was not available to implement this <br/> feature. The input will proceed as normal, but <br/> this warning is issued to ensure that the user <br/> doesn't type in something secret, expecting it <br/> to remain hidden, which it won't.</dd> 
<dt>&quot;prompt(): Too many menu items. Ignoring the final %d&quot;</dt> 
<dd>(W misc) A &quot;-menu&quot; was specified with more than 52 choices. <br/> Because, by default, menus use upper and lower- <br/> case alphabetic characters as their selectors, <br/> there were no available selectors for the extra <br/> items after the first 52. Either reduce the number <br/> of choices to 52 or less, or else add the <br/> &quot;-number&quot; option to use numeric selectors instead.</dd>
</dl> <h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>IO::Prompter can be configured by setting any of the following environment variables:</p>
<dl> 
<dt>$IO_PROMPTER_COMPLETE_KEY</dt> 
<dd>Specifies the key used to initiate user-specified completions. Defaults to &lt;TAB&gt;</dd> 
<dt>$IO_PROMPTER_HISTORY_KEY</dt> 
<dd>Specifies the key used to initiate history completions. Defaults to &lt;CTRL-R&gt;</dd> 
<dt>$IO_PROMPTER_COMPLETE_MODES</dt> 
<dd>Specifies the response sequence for user-defined completions. Defaults to 'list+longest full'</dd> 
<dt>$IO_PROMPTER_HISTORY_MODES</dt> 
<dd>Specifies the response sequence for history completions. Defaults to 'full'.</dd>
</dl> <h2>DEPENDENCIES</h2>
<p>Requires the Contextual::Return module.</p>
<p>The module also works much better if Term::ReadKey is available (though this is not essential).</p> <h2>INCOMPATIBILITIES</h2>
<p>This module does not play well with Moose (or more specifically, with Moose::Exporter) because both of them try to play sneaky games with Scalar::Util::blessed.</p>
<p>The current solution is to make sure that you load Moose before loading IO::Prompter. Even just doing this:</p>

<pre>    use Moose ();
    use IO::Prompter;
</pre>
<p>is sufficient.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>No unresolved bugs have been reported.</p>
<p>Please report any bugs or feature requests to &quot;bug-io-prompter@rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org&gt;.</p> <h2>AUTHOR</h2>
<p>Damian Conway &quot;&lt;DCONWAY@CPAN.org&gt;&quot;</p> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright (c) 2009, Damian Conway &quot;&lt;DCONWAY@CPAN.org&gt;&quot;. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENCE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>
