---

title: "perlform(1)"
name: "perlform"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perlform/"
description: "perlform – Perl formats"
---

<p>perlform – Perl formats</p> <h2>DESCRIPTION</h2>
<p>Perl has a mechanism to help you generate simple reports and charts. To facilitate this, Perl helps you code up your output page close to how it will look when it's printed. It can keep track of things like how many lines are on a page, what page you're on, when to print page headers, etc. Keywords are borrowed from FORTRAN: <b>format()</b> to declare and <b>write()</b> to execute; see their entries in perlfunc. Fortunately, the layout is much more legible, more like BASIC's PRINT USING statement. Think of it as a poor man's <b><a href="/docs/linux/man/1-nroff/">nroff</a></b>(1).</p>
<p>Formats, like packages and subroutines, are declared rather than executed, so they may occur at any point in your program. (Usually it's best to keep them all together though.) They have their own namespace apart from all the other &quot;types&quot; in Perl. This means that if you have a function named &quot;Foo&quot;, it is not the same thing as having a format named &quot;Foo&quot;. However, the default name for the format associated with a given filehandle is the same as the name of the filehandle. Thus, the default format for STDOUT is named &quot;STDOUT&quot;, and the default format for filehandle TEMP is named &quot;TEMP&quot;. They just look the same. They aren't.</p>
<p>Output record formats are declared as follows:</p>

<pre>    format NAME =
    FORMLIST
    .
</pre>
<p>If the name is omitted, format &quot;STDOUT&quot; is defined. A single &quot;.&quot; in column 1 is used to terminate a format. FORMLIST consists of a sequence of lines, each of which may be one of three types:</p>
<dl> 
<dt>1.</dt> 
<dd>A comment, indicated by putting a '#' in the first column.</dd> 
<dt>2.</dt> 
<dd>A &quot;picture&quot; line giving the format for one output line.</dd> 
<dt>3.</dt> 
<dd>An argument line supplying values to plug into the previous picture line.</dd>
</dl>
<p>Picture lines contain output field definitions, intermingled with literal text. These lines do not undergo any kind of variable interpolation. Field definitions are made up from a set of characters, for starting and extending a field to its desired width. This is the complete set of characters for field definitions:</p>

<pre>   @    start of regular field
   ^    start of special field
   &lt;    pad character for left justification
   |    pad character for centering
   &gt;    pad character for right justification
   #    pad character for a right-justified numeric field
   0    instead of first #: pad number with leading zeroes
   .    decimal point within a numeric field
   ...  terminate a text field, show &quot;...&quot; as truncation evidence
   @*   variable width field for a multi-line value
   ^*   variable width field for next line of a multi-line value
   ~    suppress line with all fields empty
   ~~   repeat line until all fields are exhausted
</pre>
<p>Each field in a picture line starts with either &quot;@&quot; (at) or &quot;^&quot; (caret), indicating what we'll call, respectively, a &quot;regular&quot; or &quot;special&quot; field. The choice of pad characters determines whether a field is textual or numeric. The tilde operators are not part of a field. Let's look at the various possibilities in detail.</p> <h3>Text Fields</h3>
<p>The length of the field is supplied by padding out the field with multiple &quot;&lt;&quot;, &quot;&gt;&quot;, or &quot;|&quot; characters to specify a non-numeric field with, respectively, left justification, right justification, or centering. For a regular field, the value (up to the first newline) is taken and printed according to the selected justification, truncating excess characters. If you terminate a text field with &quot;...&quot;, three dots will be shown if the value is truncated. A special text field may be used to do rudimentary multi-line text block filling; see &quot;Using Fill Mode&quot; for details.</p>

<pre>   Example:
      format STDOUT =
      @&lt;&lt;&lt;&lt;&lt;&lt;   @||||||   @&gt;&gt;&gt;&gt;&gt;&gt;
      &quot;left&quot;,   &quot;middle&quot;, &quot;right&quot;
      .
   Output:
      left      middle    right
</pre> <h3>Numeric Fields</h3>
<p>Using &quot;#&quot; as a padding character specifies a numeric field, with right justification. An optional &quot;.&quot; defines the position of the decimal point. With a &quot;0&quot; (zero) instead of the first &quot;#&quot;, the formatted number will be padded with leading zeroes if necessary. A special numeric field is blanked out if the value is undefined. If the resulting value would exceed the width specified the field is filled with &quot;#&quot; as overflow evidence.</p>

<pre>   Example:
      format STDOUT =
      @###   @.###   @##.###  @###   @###   ^####
       42,   3.1415,  undef,    0, 10000,   undef
      .
   Output:
        42   3.142     0.000     0   ####
</pre> <h3>The Field @* for Variable-Width Multi-Line Text</h3>
<p>The field &quot;@*&quot; can be used for printing multi-line, nontruncated values; it should (but need not) appear by itself on a line. A final line feed is chomped off, but all other characters are emitted verbatim.</p> <h3>The Field ^* for Variable-Width One-line-at-a-time Text</h3>
<p>Like &quot;@*&quot;, this is a variable-width field. The value supplied must be a scalar variable. Perl puts the first line (up to the first &quot;\n&quot;) of the text into the field, and then chops off the front of the string so that the next time the variable is referenced, more of the text can be printed. The variable will <i>not</i> be restored.</p>

<pre>   Example:
      $text = &quot;line 1\nline 2\nline 3&quot;;
      format STDOUT =
      Text: ^*
            $text
      ~~    ^*
            $text
      .
   Output:
      Text: line 1
            line 2
            line 3
</pre> <h3>Specifying Values</h3>
<p>The values are specified on the following format line in the same order as the picture fields. The expressions providing the values must be separated by commas. They are all evaluated in a list context before the line is processed, so a single list expression could produce multiple list elements. The expressions may be spread out to more than one line if enclosed in braces. If so, the opening brace must be the first token on the first line. If an expression evaluates to a number with a decimal part, and if the corresponding picture specifies that the decimal part should appear in the output (that is, any picture except multiple &quot;#&quot; characters <b>without</b> an embedded &quot;.&quot;), the character used for the decimal point is determined by the current LC_NUMERIC locale if &quot;use locale&quot; is in effect. This means that, if, for example, the run-time environment happens to specify a German locale, &quot;,&quot; will be used instead of the default &quot;.&quot;. See perllocale and &quot;WARNINGS&quot; for more information.</p> <h3>Using Fill Mode</h3>
<p>On text fields the caret enables a kind of fill mode. Instead of an arbitrary expression, the value supplied must be a scalar variable that contains a text string. Perl puts the next portion of the text into the field, and then chops off the front of the string so that the next time the variable is referenced, more of the text can be printed. (Yes, this means that the variable itself is altered during execution of the <b>write()</b> call, and is not restored.) The next portion of text is determined by a crude line-breaking algorithm. You may use the carriage return character (&quot;\r&quot;) to force a line break. You can change which characters are legal to break on by changing the variable $: (that's $FORMAT_LINE_BREAK_CHARACTERS if you're using the English module) to a list of the desired characters.</p>
<p>Normally you would use a sequence of fields in a vertical stack associated with the same scalar variable to print out a block of text. You might wish to end the final field with the text &quot;...&quot;, which will appear in the output if the text was too long to appear in its entirety.</p> <h3>Suppressing Lines Where All Fields Are Void</h3>
<p>Using caret fields can produce lines where all fields are blank. You can suppress such lines by putting a &quot;~&quot; (tilde) character anywhere in the line. The tilde will be translated to a space upon output.</p> <h3>Repeating Format Lines</h3>
<p>If you put two contiguous tilde characters &quot;~~&quot; anywhere into a line, then in addition to suppressing the line if all fields are blank, the line will be repeated until all the fields on the line are exhausted, i.e. undefined. For special (caret) text fields this will occur sooner or later, but if you use a text field of the at variety, the expression you supply had better not give the same value every time forever! (shift(@f) is a simple example that would work.) Don't use a regular (at) numeric field in such lines, because it will never go blank.</p> <h3>Top of Form Processing</h3>
<p>Top-of-form processing is by default handled by a format with the same name as the current filehandle with &quot;_TOP&quot; concatenated to it. It's triggered at the top of each page. See &quot;write&quot; in perlfunc.</p>
<p>Examples:</p>

<pre> # a report on the /etc/passwd file
 format STDOUT_TOP =
                         Passwd File
 Name                Login    Office   Uid   Gid Home
 ------------------------------------------------------------------
 .
 format STDOUT =
 @&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt; @||||||| @&lt;&lt;&lt;&lt;&lt;&lt;@&gt;&gt;&gt;&gt; @&gt;&gt;&gt;&gt; @&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;
 $name,              $login,  $office,$uid,$gid, $home
 .
 # a report from a bug report form
 format STDOUT_TOP =
                         Bug Reports
 @&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;     @|||         @&gt;&gt;&gt;&gt;&gt;&gt;&gt;&gt;&gt;&gt;&gt;&gt;&gt;&gt;&gt;&gt;&gt;&gt;&gt;&gt;&gt;&gt;&gt;
 $system,                      $%,         $date
 ------------------------------------------------------------------
 .
 format STDOUT =
 Subject: @&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;
          $subject
 Index: @&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt; ^&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;
        $index,                       $description
 Priority: @&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt; Date: @&lt;&lt;&lt;&lt;&lt;&lt;&lt; ^&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;
           $priority,        $date,   $description
 From: @&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt; ^&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;
       $from,                         $description
 Assigned to: @&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt; ^&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;
              $programmer,            $description
 ~                                    ^&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;
                                      $description
 ~                                    ^&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;
                                      $description
 ~                                    ^&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;
                                      $description
 ~                                    ^&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;
                                      $description
 ~                                    ^&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;...
                                      $description
 .
</pre>
<p>It is possible to intermix <b>print()</b>s with <b>write()</b>s on the same output channel, but you'll have to handle &quot;$-&quot; ($FORMAT_LINES_LEFT) yourself.</p> <h3>Format Variables</h3>
<p>The current format name is stored in the variable $~ ($FORMAT_NAME), and the current top of form format name is in $^ ($FORMAT_TOP_NAME). The current output page number is stored in $% ($FORMAT_PAGE_NUMBER), and the number of lines on the page is in $= ($FORMAT_LINES_PER_PAGE). Whether to autoflush output on this handle is stored in $| ($OUTPUT_AUTOFLUSH). The string output before each top of page (except the first) is stored in $^L ($FORMAT_FORMFEED). These variables are set on a per-filehandle basis, so you'll need to <b>select()</b> into a different one to affect them:</p>

<pre>    select((select(OUTF),
            $~ = &quot;My_Other_Format&quot;,
            $^ = &quot;My_Top_Format&quot;
           )[0]);
</pre>
<p>Pretty ugly, eh? It's a common idiom though, so don't be too surprised when you see it. You can at least use a temporary variable to hold the previous filehandle: (this is a much better approach in general, because not only does legibility improve, you now have an intermediary stage in the expression to single-step the debugger through):</p>

<pre>    $ofh = select(OUTF);
    $~ = &quot;My_Other_Format&quot;;
    $^ = &quot;My_Top_Format&quot;;
    select($ofh);
</pre>
<p>If you use the English module, you can even read the variable names:</p>

<pre>    use English;
    $ofh = select(OUTF);
    $FORMAT_NAME     = &quot;My_Other_Format&quot;;
    $FORMAT_TOP_NAME = &quot;My_Top_Format&quot;;
    select($ofh);
</pre>
<p>But you still have those funny <b>select()</b>s. So just use the FileHandle module. Now, you can access these special variables using lowercase method names instead:</p>

<pre>    use FileHandle;
    format_name     OUTF &quot;My_Other_Format&quot;;
    format_top_name OUTF &quot;My_Top_Format&quot;;
</pre>
<p>Much better!</p> <h2>NOTES</h2>
<p>Because the values line may contain arbitrary expressions (for at fields, not caret fields), you can farm out more sophisticated processing to other functions, like <b>sprintf()</b> or one of your own. For example:</p>

<pre>    format Ident =
        @&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;
        &amp;commify($n)
    .
</pre>
<p>To get a real at or caret into the field, do this:</p>

<pre>    format Ident =
    I have an @ here.
            &quot;@&quot;
    .
</pre>
<p>To center a whole line of text, do something like this:</p>

<pre>    format Ident =
    @|||||||||||||||||||||||||||||||||||||||||||||||
            &quot;Some text line&quot;
    .
</pre>
<p>There is no builtin way to say &quot;float this to the right hand side of the page, however wide it is.&quot; You have to specify where it goes. The truly desperate can generate their own format on the fly, based on the current number of columns, and then <b>eval()</b> it:</p>

<pre>    $format  = &quot;format STDOUT = \n&quot;
             . '^' . '&lt;' x $cols . &quot;\n&quot;
             . '$entry' . &quot;\n&quot;
             . &quot;\t^&quot; . &quot;&lt;&quot; x ($cols-8) . &quot;~~\n&quot;
             . '$entry' . &quot;\n&quot;
             . &quot;.\n&quot;;
    print $format if $Debugging;
    eval $format;
    die $@ if $@;
</pre>
<p>Which would generate a format looking something like this:</p>

<pre> format STDOUT =
 ^&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;
 $entry
         ^&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;~~
 $entry
 .
</pre>
<p>Here's a little program that's somewhat like <b><a href="/docs/linux/man/1-fmt/">fmt</a></b>(1):</p>

<pre> format =
 ^&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt; ~~
 $_
 .
 $/ = '';
 while (&lt;&gt;) {
     s/\s*\n\s*/ /g;
     write;
 }
</pre> <h3>Footers</h3>
<p>While $FORMAT_TOP_NAME contains the name of the current header format, there is no corresponding mechanism to automatically do the same thing for a footer. Not knowing how big a format is going to be until you evaluate it is one of the major problems. It's on the TODO list.</p>
<p>Here's one strategy: If you have a fixed-size footer, you can get footers by checking $FORMAT_LINES_LEFT before each <b>write()</b> and print the footer yourself if necessary.</p>
<p>Here's another strategy: Open a pipe to yourself, using &quot;open(MYSELF, &quot;|-&quot;)&quot; (see &quot;open&quot; in perlfunc) and always <b>write()</b> to MYSELF instead of STDOUT. Have your child process massage its STDIN to rearrange headers and footers however you like. Not very convenient, but doable.</p> <h3>Accessing Formatting Internals</h3>
<p>For low-level access to the formatting mechanism, you may use <b>formline()</b> and access $^A (the $ACCUMULATOR variable) directly.</p>
<p>For example:</p>

<pre>    $str = formline &lt;&lt;'END', 1,2,3;
    @&lt;&lt;&lt;  @|||  @&gt;&gt;&gt;
    END
    print &quot;Wow, I just stored '$^A' in the accumulator!\n&quot;;
</pre>
<p>Or to make an <b>swrite()</b> subroutine, which is to <b>write()</b> what <b>sprintf()</b> is to <b>printf()</b>, do this:</p>

<pre>    use Carp;
    sub swrite {
        croak &quot;usage: swrite PICTURE ARGS&quot; unless @_;
        my $format = shift;
        $^A = &quot;&quot;;
        formline($format,@_);
        return $^A;
    }
    $string = swrite(&lt;&lt;'END', 1, 2, 3);
 Check me out
 @&lt;&lt;&lt;  @|||  @&gt;&gt;&gt;
 END
    print $string;
</pre> <h2>WARNINGS</h2>
<p>The lone dot that ends a format can also prematurely end a mail message passing through a misconfigured Internet mailer (and based on experience, such misconfiguration is the rule, not the exception). So when sending format code through mail, you should indent it so that the format-ending dot is not on the left margin; this will prevent SMTP cutoff.</p>
<p>Lexical variables (declared with &quot;my&quot;) are not visible within a format unless the format is declared within the scope of the lexical variable.</p>
<p>If a program's environment specifies an LC_NUMERIC locale and &quot;use locale&quot; is in effect when the format is declared, the locale is used to specify the decimal point character in formatted output. Formatted output cannot be controlled by &quot;use locale&quot; at the time when <b>write()</b> is called. See perllocale for further discussion of locale handling.</p>
<p>Within strings that are to be displayed in a fixed-length text field, each control character is substituted by a space. (But remember the special meaning of &quot;\r&quot; when using fill mode.) This is done to avoid misalignment when control characters &quot;disappear&quot; on some output media.</p>
