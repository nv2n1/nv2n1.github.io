---
title: "Shell::POSIX::Select(3)"
name: "shell-posix-select"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shell-posix-select/"
description: "Shell::POSIX::Select – The POSIX Shell's \"select\" loop for Perl"
---

<p>Shell::POSIX::Select – The POSIX Shell's &quot;select&quot; loop for Perl</p> <h2>PURPOSE</h2>
<p>This module implements the &quot;select&quot; loop of the &quot;POSIX&quot; shells (Bash, Korn, and derivatives) for Perl. That loop is unique in two ways: it's by far the friendliest feature of any UNIX shell, and it's the <i>only</i> UNIX shell loop that's missing from the Perl language. Until now!</p>
<p>What's so great about this loop? It automates the generation of a numbered menu of choices, prompts for a choice, proofreads that choice and complains if it's invalid (at least in this enhanced implementation), and executes a code-block with a variable set to the chosen value. That saves a lot of coding for interactive programs -- especially if the menu consists of many values!</p>
<p>The benefit of bringing this loop to Perl is that it obviates the need for future programmers to reinvent the <i>Choose-From-A-Menu</i> wheel.</p> <h2>SYNOPSIS</h2>
<p>select [ [my|local|our] scalar_var ] ( [LIST] ) { [CODE] }</p><p>In the above, the enclosing square brackets (not typed) identify optional elements, and vertical bars separate mutually-exclusive choices:</p><p>The required elements are the keyword "select", the parentheses, and the curly braces. See "SYNTAX" for details.</p><h2>ELEMENTARY EXAMPLES</h2>
<p>NOTE: All non-trivial programming examples shown in this document are distributed with this module, in the <b>Scripts</b> directory. &quot;ADDITIONAL EXAMPLES&quot;, covering more features, are shown below.</p> <h3>ship2me.plx</h3>
<pre>    use Shell::POSIX::Select;
    select $shipper ( 'UPS', 'FedEx' ) {
        print &quot;\nYou chose: $shipper\n&quot;;
        last;
    }
    ship ($shipper, $ARGV[0]);  # prints confirmation message
</pre>
<p><b>Screen</b></p>

<pre>    ship2me.plx  '42 hemp toothbrushes'  # program invocation
    
    1) UPS   2) FedEx
    
    Enter number of choice: 2
    
    You chose: FedEx
    Your order has been processed.  Thanks for your business!
</pre> <h3>ship2me2.plx</h3>
<p>This variation on the preceding example shows how to use a custom menu-heading and interactive prompt. It also presents all menus in one column.</p>

<pre>    use Shell::POSIX::Select qw($Heading $Prompt $MaxColumns);
    $Heading = 'Select a Shipper' ;
    $Prompt = 'Enter Vendor Number: ' ;
    $MaxColumns = 1;
    select $shipper ( 'UPS', 'FedEx' ) {
      print &quot;\nYou chose: $shipper\n&quot;;
      last;
    }
    ship ($shipper, $ARGV[0]);  # prints confirmation message
</pre>
<p><b>Screen</b></p>

<pre>    ship2me2.plx '42 hemp toothbrushes'
    Select a Shipper
    1) UPS   2) FedEx
    Enter Vendor Number: 2
    You chose: FedEx
    Your order has been processed.  Thanks for your business!
</pre> <h2>SYNTAX</h2> <h3>Loop Structure</h3>
<p>Supported invocation formats include the following:</p>

<pre> use Shell::POSIX::Select ;
 select                 ()      { }         # Form 0
 select                 ()      { CODE }    # Form 1
 select                 (LIST)  { CODE }    # Form 2
 select         $var    (LIST)  { CODE }    # Form 3
 select my      $var    (LIST)  { CODE }    # Form 4
 select our     $var    (LIST)  { CODE }    # Form 5
 select local   $var    (LIST)  { CODE }    # Form 6
</pre>
<p>If the loop variable is omitted (as in <i>Forms</i> <i>0</i>, <i>1</i> and <i>2</i> above), it defaults to $_, &quot;local&quot;ized to the loop's scope. If the LIST is omitted (as in <i>Forms</i> <i>0</i> and <i>1</i>), @ARGV is used by default, unless the loop occurs within a subroutine, in which case @_ is used instead. If CODE is omitted (as in <i>Form</i> <i>0</i>, it defaults to a statement that <b>prints</b> the loop variable.</p>
<p>The cases shown above are merely examples; all reasonable permutations are permitted, including:</p>

<pre> select       $var    (    )  { CODE }        
 select local $var    (LIST)  {      }
</pre>
<p>The only form that's <i>not</i> allowed is one that specifies the loop-variable's declarator without naming the loop variable, as in:</p>

<pre> select our () { } # WRONG!  Must name variable with declarator!
</pre> <h3>The Loop variable</h3>
<p>See &quot;SCOPING ISSUES&quot; for full details about the implications of different types of declarations for the loop variable.</p> <h3>The $Reply Variable</h3>
<p>When the interactive user responds to the &quot;select&quot; loop's prompt with a valid input (i.e., a number in the correct range), the variable $Reply is set within the loop to that number. Of course, the actual item selected is usually of great interest than its number in the menu, but there are cases in which access to this number is useful (see &quot;menu_ls.plx&quot; for an example).</p> <h2>OVERVIEW</h2>
<p>This loop is syntactically similar to Perl's &quot;foreach&quot; loop, and functionally related, so we'll describe it in those terms.</p>

<pre> foreach $var  ( LIST ) { CODE }
</pre>
<p>The job of &quot;foreach&quot; is to run one iteration of CODE for each LIST-item, with the current item's value placed in &quot;local&quot;ized $var (or if the variable is missing, &quot;local&quot;ized $_).</p>

<pre> select  $var  ( LIST ) { CODE }
</pre>
<p>In contrast, the &quot;select&quot; loop displays a numbered menu of LIST-items on the screen, prompts for (numerical) input, and then runs an iteration with $var being set that number's LIST-item.</p>
<p>In other words, &quot;select&quot; is like an interactive, multiple-choice version of a &quot;foreach&quot; loop. And that's cool! What's <i>not</i> so cool is that &quot;select&quot; is also the <i>only</i> UNIX shell loop that's been left out of the Perl language. <i>Until now!</i></p>
<p>This module implements the &quot;select&quot; loop of the Korn and Bash (&quot;POSIX&quot;) shells for Perl. It accomplishes this through Filter::Simple's <i>Source Code Filtering</i> service, allowing the programmer to blithely proceed as if this control feature existed natively in Perl.</p>
<p>The Bash and Korn shells differ slightly in their handling of &quot;select&quot; loops, primarily with respect to the layout of the on-screen menu. This implementation currently follows the Korn shell version most closely (but see &quot;TODO-LIST&quot; for notes on planned enhancements).</p> <h2>ENHANCEMENTS</h2>
<p>Although the shell doesn't allow the loop variable to be omitted, for compliance with Perlish expectations, the &quot;select&quot; loop uses &quot;local&quot;ized $_ by default (as does the native &quot;foreach&quot; loop). See &quot;SYNTAX&quot; for details.</p>
<p>The interface and behavior of the Shell versions has been retained where deemed desirable, and sensibly modified along Perlish lines elsewhere. Accordingly, the (primary) default LIST is <b></b><b>@ARGV</b><b></b> (paralleling the Shell's <b>&quot;$@&quot;</b>), menu prompts can be customized by having the script import and set <b></b><b>$Prompt</b><b></b> (paralleling the Shell's <b></b><b>$PS3</b><b></b>), and the user's response to the prompt appears in the variable <b></b><b>$Reply</b><b></b> (paralleling the Shell's <b></b><b>$REPLY</b><b></b>), &quot;local&quot;ized to the loop.</p>
<p>A deficiency of the shell implementation is the inability of the user to provide a <i>heading</i> for each &quot;select&quot; menu. Sure, the shell programmer can <b>echo</b> a heading before the loop is entered and the menu is displayed, but that approach doesn't help when an <i>Outer loop</i> is reentered on departure from an <i>Inner loop</i>, because the <b>echo</b> preceding the <i>Outer loop</i> won't be re-executed.</p>
<p>A similar deficiency surrounds the handling of a custom prompt string, and the need to automatically display it on moving from an inner loop to an outer one.</p>
<p>To address these deficiencies, this implementation provides the option of having a heading and prompt bound to each &quot;select&quot; loop. See &quot;IMPORTS AND OPTIONS&quot; for details.</p>
<p>Headings and prompts are displayed in reverse video on the terminal, if possible, to make them more visually distinct.</p>
<p>Some shell versions simply ignore bad input, such as the entry of a number outside the menu's valid range, or alphabetic input. I can't imagine any argument in favor of this behavior being desirable when input is coming from a terminal, so this implementation gives clear warning messages for such cases by default (see &quot;Warnings&quot; for details).</p>
<p>After a menu's initial prompt is issued, some shell versions don't show it again unless the user enters an empty line. This is desirable in cases where the menu is sufficiently large as to cause preceding output to scroll off the screen, and undesirable otherwise. Accordingly, an option is provided to enable or disable automatic prompting (see &quot;Prompts&quot;).</p>
<p>This implementation always issues a fresh prompt when a terminal user submits EOF as input to a nested &quot;select&quot; loop. In such cases, experience shows it's critical to reissue the menu of the outer loop before accepting any more input.</p> <h2>SCOPING ISSUES</h2>
<p>If the loop variable is named and provided with a <i>declarator</i> (&quot;my&quot;, &quot;our&quot;, or &quot;local&quot;), the variable is scoped within the loop using that type of declaration. But if the variable is named but lacks a declarator, no declaration is applied to the variable.</p>
<p>This allows, for example, a variable declared as private <i>above the loop</i> to be accessible from within the loop, and beyond it, and one declared as private <i>for the loop</i> to be confined to it:</p>

<pre>    select my $loopvar ( ) { }
    print &quot;$loopvar DOES NOT RETAIN last value from loop here\n&quot;;
    -------------------------------------------------------------
    my $loopvar;
    select $loopvar ( ) { }
    print &quot;$loopvar RETAINS last value from loop here\n&quot;;
</pre>
<p>With this design, &quot;select&quot; behaves differently than the native &quot;foreach&quot; loop, which nowadays employs automatic localization.</p>

<pre>    foreach $othervar ( ) { } # variable localized automatically
    print &quot;$othervar DOES NOT RETAIN last value from loop here\n&quot;;
    select $othervar ( ) { } # variable in scope, or global
    print &quot;$othervar RETAINS last value from loop here\n&quot;;
</pre>
<p>This difference in the treatment of variables is intentional, and appropriate. That's because the whole point of &quot;select&quot; is to let the user choose a value from a list, so it's often critically important to be able to see, even outside the loop, the value assigned to the loop variable.</p>
<p>In contrast, it's usually considered undesirable and unnecessary for the value of the &quot;foreach&quot; loop's variable to be visible outside the loop, because in most cases it will simply be that of the last element in the list.</p>
<p>Of course, in situations where the &quot;foreach&quot;-like behavior of implicit &quot;local&quot;ization is desired, the programmer has the option of declaring the &quot;select&quot; loop's variable as &quot;local&quot;.</p>
<p>Another deficiency of the Shell versions is that it's difficult for the programmer to differentiate between a &quot;select&quot; loop being exited via &quot;last&quot;, versus the loop detecting EOF on input. To correct this situation, the variable $Eof can be imported and checked for a <i>TRUE</i> value upon exit from a &quot;select&quot; loop (see &quot;Eof Detection&quot;).</p> <h2>IMPORTS AND OPTIONS</h2> <h3>Syntax</h3>
<pre> use Shell::POSIX::Select (
     '$Prompt',      # to customize per-menu prompt
     '$Heading',     # to customize per-menu heading
     '$MaxColumns',  # to limit visual number of columns of choices
     '$Eof',         # T/F for Eof detection
  # Variables must come first, then key/value options
     prompt   =&gt; 'Enter number of choice:',  # or 'whatever:'
     style    =&gt; 'Bash',     # or 'Korn'
     warnings =&gt; 1,          # or 0
     debug    =&gt; 0,          # or 1-5
     logging  =&gt; 0,          # or 1
     testmode =&gt; &lt;unset&gt;,    # or 'make', or 'foreach'
 );
</pre>
<p><i>NOTE:</i> The values shown for options are the defaults, except for &quot;testmode&quot;, which doesn't have one.</p> <h3>Prompts</h3>
<p>There are two ways to customize the prompt used to solicit choices from &quot;select&quot; menus; through use of the prompt <i>option</i>, which applies to all loops, or the $Prompt variable, which can be set independently for each loop.</p>
<p><i>The prompt option</i></p>
<p>The &quot;prompt&quot; option is intended for use in programs that either contain a single &quot;select&quot; loop, or are content to use the same prompt for every loop. It allows a custom interactive prompt to be set in the <b>use</b> statement.</p>
<p>The prompt string should not end in a whitespace character, because that doesn't look nice when the prompt is highlighted for display (usually in <i>reverse video</i>). To offset the cursor from the prompt's end, <i>one space</i> is inserted automatically after display highlighting has been turned off.</p>
<p>If the environment variable $ENV{Shell_POSIX_Select_prompt} is present, its value overrides the one in the <b>use</b> statement.</p>
<p>The default prompt is &quot;Enter number of choice:&quot;. To get the same prompt as provided by the Korn or Bash shell, use &quot;prompt =&gt;&gt; Korn&quot; or &quot;prompt =&gt; Bash&quot;.</p>
<p><i>The </i><i>$Prompt</i><i> variable</i></p>
<p>The programmer may also modify the prompt during execution, which may be desirable with nested loops that require different user instructions. This is accomplished by importing the $Prompt variable, and setting it to the desired prompt string before entering the loop. Note that imported variables have to be listed as the initial arguments to the &quot;use&quot; directive, and properly quoted. See &quot;order.plx&quot; for an example.</p>
<p>NOTE: If the program's input channel is not connected to a terminal, prompting is automatically disabled (since there's no point in soliciting input from a <i>pipe</i>!).</p> <h3>$Heading</h3>
<p>The programmer has the option of binding a heading to each loop's menu, by importing $Heading and setting it just before entering the associated loop. See &quot;order.plx&quot; for an example.</p> <h3>$Eof</h3>
<p>A common concern with the Shell's &quot;select&quot; loop is distinguishing between cases where a loop ends due to EOF detection, versus the execution of &quot;break&quot; (like Perl's &quot;last&quot;). Although the Shell programmer can check the $REPLY variable to make this distinction, this implementation localizes its version of that variable ($Reply) to the loop, obviating that possibility.</p>
<p>Therefore, to make EOF detection as convenient and easy as possible, the programmer may import $Eof and check it for a <i>TRUE</i> value after a &quot;select&quot; loop. See &quot;lc_filename.plx&quot; for a programming example.</p> <h3>Number of Columns</h3>
<p>By default, the visual length of each option is examined, and the list is spread across as many columns as will reasonably fit in the terminal. You can override this behavior by importing and setting $MaxColumns to the maximum number of columns you wish to display. See Scripts/max_columns_1.plx in the distribution as an example.</p> <h3>Styles</h3>
<p>The &quot;style&quot; options <i>Korn</i> and <i>Bash</i> can be used to request a more Kornish or Bashlike style of behavior. Currently, the only difference is that the former disables, and the latter enables, prompting for every input. A value can be provided for the &quot;style&quot; option using an argument of the form &quot;style =&gt; 'Korn'&quot; to the &quot;use&quot; directive. The default setting is &quot;Bash&quot;. If the environment variable $ENV{Shell_POSIX_Select_style} is set to &quot;Korn&quot; or &quot;Bash&quot;, its value overrides the one provided with the <b>use</b> statement.</p> <h3>Warnings</h3>
<p>The &quot;warnings&quot; option, whose values range from 0 to 1, enables informational messages meant to help the interactive user provide correct inputs. The default setting is 1, which provides warnings about incorrect responses to menu prompts (<i>non-numeric</i>, <i>out of range</i>, etc.). Level 0 turns these off.</p>
<p>If the environment variable $ENV{Shell_POSIX_Select_warnings} is present, its value takes precedence.</p> <h3>Logging</h3>
<p>The &quot;logging&quot; option, whose value ranges from 0 to 1, causes informational messages and source code to be saved in temporary files (primarily for debugging purposes).</p>
<p>The default setting is 0, which disables logging.</p>
<p>If the environment variable $ENV{Shell_POSIX_Select_logging} is present, its value takes precedence.</p> <h3>Debug</h3>
<p>The &quot;debug&quot; option, whose values range from 0 to 9, enables informational messages to aid in identifying bugs. If the environment variable $ENV{Shell_POSIX_Select_debug} is present, and set to one of the acceptable values, it takes precedence.</p>
<p>This option is primarly intended for the author's use, but users who find bugs may want to enable it and email the output to &quot;AUTHOR&quot;. But before concluding that the problem is truly a bug in this module, please confirm that the program runs correctly with the option &quot;testmode =&gt; foreach&quot; enabled (see &quot;Testmode&quot;).</p> <h3>Testmode</h3>
<p>The &quot;testmode&quot; option, whose values are 'make' and 'foreach', changes the way the program is executed. The 'make' option is used during the module's installation, and causes the program to dump the modified source code and screen display to files, and then stop (rather than interacting with the user).</p>
<p>If the environment variable $ENV{Shell_POSIX_Select_testmode} is present, and set to one of the acceptable values, it takes precedence.</p>
<p>With the &quot;foreach&quot; option enabled, the program simply translates occurrences of &quot;select&quot; into &quot;foreach&quot;, which provides a useful method for checking that the program is syntactically correct before any serious filtering has been applied (which can introduce syntax errors). This works because the two loops, in their <i>full forms</i>, have identical syntax.</p>
<p>Note that before you use &quot;testmode =&gt; foreach&quot;, you <i>must</i> fill in any missing parts that are required by &quot;foreach&quot;.</p>
<p>For instance,</p>
<p>&quot;	select () {}&quot;</p>
<p>must be rewritten as follows, to explicitly show &quot;@ARGV&quot; (assuming it's not in a subroutine) and &quot;print&quot;:</p>
<p>&quot;	foreach (@ARGV) { print; }&quot;</p> <h2>ADDITIONAL EXAMPLES</h2>
<p>NOTE: All non-trivial programming examples shown in this document are distributed with this module, in the <b>Scripts</b> directory. See &quot;ELEMENTARY EXAMPLES&quot; for simpler uses of &quot;select&quot;.</p> <h3>pick_file.plx</h3>
<p>This program lets the user choose filenames to be sent to the output. It's sort of like an interactive Perl &quot;grep&quot; function, with a live user providing the filtering service. As illustrated below, it could be used with Shell command substitution to provide selected arguments to a command.</p>

<pre>    use Shell::POSIX::Select  (
        prompt =&gt; 'Pick File(s):' ,
        style =&gt; 'Korn'  # for automatic prompting
    );
    select ( &lt;*&gt; ) { }
</pre>
<p><b>Screen</b></p>

<pre>    lp `pick_file`&gt;   # Using UNIX-like OS
    1) memo1.txt   2) memo2.txt   3) memo3.txt
    4) junk1.txt   5) junk2.txt   6) junk3.txt
    Pick File(s): 4
    Pick File(s): 2
    Pick File(s): ^D
    request id is yumpy@guru+587
</pre> <h3>browse_images.plx</h3>
<p>Here's a simple yet highly useful script. It displays a menu of all the image files in the current directory, and then displays the chosen ones on-screen using a backgrounded image viewer. It uses Perl's &quot;grep&quot; to filter-out filenames that don't end in the desired extensions.</p>

<pre>    use Shell::POSIX::Select ;
    $viewer='xv';  # Popular image viewer
    select ( grep /\.(jpg|gif|tif|png)$/i, &lt;*&gt; ) {
        system &quot;$viewer $_ &amp;&quot; ;     # run viewer in background
    }
</pre> <h3>perl_man.plx</h3>
<p>Back in the olden days, we only had one Perl man-page. It was voluminous, but at least you knew what argument to give the <b>man</b> command to get the documentaton.</p>
<p>Now we have over a hundred Perl man pages, with unpredictable names that are difficult to remember. Here's the program I use that allows me to select the man-page of interest from a menu.</p>

<pre> use Shell::POSIX::Select ;
 # Extract man-page names from the TOC portion of the output of &quot;perldoc perl&quot;
 select $manpage ( sort ( `perldoc perl` =~ /^\s+(perl\w+)\s/mg) ) {
     system &quot;perldoc $manpage&quot; ;
 }
</pre>
<p><b>Screen</b></p>

<pre>  1) perl5004delta     2) perl5005delta     3) perl561delta    
  4) perl56delta       5) perl570delta      6) perl571delta    
 . . .
</pre>
<p><i>(This large menu spans multiple screens, but all parts can be accessed</i> <br/> <i> using your normal terminal scrolling facility.)</i></p>

<pre> Enter number of choice: 6
 
 PERL571DELTA(1)       Perl Programmers Reference Guide 
 NAME
        perl571delta - what's new for perl v5.7.1
 DESCRIPTION
        This document describes differences between the 5.7.0
        release and the 5.7.1 release.
 . . .
</pre> <h3>pick.plx</h3>
<p>This more general &quot;pick&quot;-ing program lets the user make selections from <i>arguments</i>, if they're present, or else <i>input</i>, in the spirit of Perl's &quot;-n&quot; invocation option and &quot;&lt;&gt;&quot; input operator.</p>

<pre> use Shell::POSIX::Select ;
 BEGIN {
     if (@ARGV) {
         @choices=@ARGV ;
     }
     else { # if no args, get choices from input
         @choices=&lt;STDIN&gt;  or  die &quot;$0: No data\n&quot;;
         chomp @choices ;
         # STDIN already returned EOF, so must reopen
         # for terminal before menu interaction
         open STDIN, &quot;/dev/tty&quot;  or
             die &quot;$0: Failed to open STDIN, $!&quot; ;  # UNIX example
     }
 }
 select ( @choices ) { }   # prints selections to output
</pre>
<p><b>Sample invocations (UNIX-like system)</b></p>

<pre>    lp `pick *.txt`    # same output as shown for &quot;pick_file&quot;
    find . -name '*.plx' -print | pick | xargs lp  # includes sub-dirs
    who |
        awk '{ print $1 }' |        # isolate user names
            pick |                  # select user names
                Mail -s 'Promote these people!'  boss
</pre> <h3>delete_file.plx</h3>
<p>In this program, the user selects a filename to be deleted. The outer loop is used to refresh the list, so the file deleted on the previous iteration gets removed from the next menu. The outer loop is <i>labeled</i> (as &quot;OUTER&quot;), so that the inner loop can refer to it when necessary.</p>

<pre> use Shell::POSIX::Select (
     '$Eof',   # for ^D detection
     prompt=&gt;'Choose file for deletion:'
 ) ;
 OUTER:
     while ( @files=&lt;*.py&gt; ) { # collect serpentine files
         select ( @files ) {   # prompt for deletions
             print STDERR  &quot;Really delete $_? [y/n]: &quot; ;
             my $answer = &lt;STDIN&gt; ;     # ^D sets $Eof below
             defined $answer  or  last OUTER ;  # exit on ^D
             $answer eq &quot;y\n&quot;  and  unlink  and  last ;
         }
         $Eof and last;
 }
</pre> <h3>lc_filename.plx</h3>
<p>This example shows the benefit of importing $Eof, so the outer loop can be exited when the user supplies &quot;^D&quot; to the inner one.</p>
<p>Here's how it works. If the rename succeeds in the inner loop, execution of &quot;last&quot; breaks out of the &quot;select&quot; loop; $Eof will then be evaluated as <i>FALSE</i>, and the &quot;while&quot; loop will start a new &quot;select&quot; loop, with a (depleted) filename menu. But if the user presses &quot;^D&quot; to the menu prompt, $Eof will test as <i>TRUE</i>, triggering the exit from the &quot;while&quot; loop.</p>

<pre> use Shell::POSIX::Select (
     '$Eof' ,
     prompt =&gt; 'Enter number (^D to exit):'
     style =&gt; 'Korn'  # for automatic prompting
 );
 # Rename selected files from current dir to lowercase
 while ( @files=&lt;*[A-Z]*&gt; ) {   # refreshes select's menu
     select ( @files ) { # skip fully lower-case names
         if (rename $_, &quot;\L$_&quot;) {
             last ;
         }
         else {
             warn &quot;$0: rename failed for $_: $!\n&quot;;
         }
     }
     $Eof  and  last ;   # Handle ^D to menu prompt
 }
</pre>
<p><b>Screen</b></p>

<pre> lc_filename.plx
 1) Abe.memo   2) Zeke.memo
 Enter number (^D to exit): 1
 1) Zeke.memo
 Enter number (^D to exit): ^D
</pre> <h3>order.plx</h3>
<p>This program sets a custom prompt and heading for each of its two loops, and shows the use of a label on the outer loop.</p>

<pre> use Shell::POSIX::Select qw($Prompt $Heading);
 
 $Heading=&quot;\n\nQuantity Menu:&quot;;
 $Prompt=&quot;Choose Quantity:&quot;;
 
 OUTER:
   select my $quantity (1..4) {
      $Heading=&quot;\nSize Menu:&quot; ;
      $Prompt='Choose Size:' ;
  
      select my $size ( qw (L XL) ) {
          print &quot;You chose $quantity units of size $size\n&quot; ;
          last OUTER ;    # Order is complete
      }
   }
</pre>
<p><b>Screen</b></p>

<pre> order.plx
 Quantity Menu:
 1)  1    2)  2    3)  3    4)  4
 Choose Quantity: 4
 Size Menu:
 1) L   2) XL
 Choose Size: ^D       (changed my mind about the quantity)
 Quantity Menu:
 1)  1    2)  2    3)  3    4)  4
 Choose Quantity: 2
 Size Menu:
 1)  L    2)  XL
 Choose Size: 2
 You chose 2 units of size XL
</pre> <h3>browse_records.plx</h3>
<p>This program shows how you can implement a &quot;record browser&quot;, that builds a menu from the designated field of each record, and then shows the record associated with the selected field.</p>
<p>To use a familiar example, we'll browse the UNIX password file by user-name.</p>

<pre> use Shell::POSIX::Select ( style =&gt; 'Korn' );
 
 if (@ARGV != 2  and  @ARGV != 3) {
     die &quot;Usage: $0 fieldnum filename [delimiter]&quot; ;
 }
 
 # Could also use Getopt:* module for option parsing
 ( $field, $file, $delim) = @ARGV ;
 if ( ! defined $delim ) {
     $delim='[\040\t]+' # SP/TAB sequences
 }
 
 $field-- ;  # 2-&gt;1, 1-&gt;0, etc., for 0-based indexing
 
 foreach ( `cat &quot;$file&quot;` ) {
     # field is the key in the hash, value is entire record
     $f2r{ (split /$delim/, $_)[ $field ] } = $_ ;
 }
 
 # Show specified fields in menu, and display associated records
 select $record ( sort keys %f2r ) {
     print &quot;$f2r{$record}\n&quot; ;
 }
</pre>
<p><b>Screen</b></p>

<pre> browsrec.plx  '1'  /etc/passwd  ':'
  1) at     2) bin       3) contix   4) daemon  5) ftp     6) games
  7) lp     8) mail      9) man     10) named  11) news   12) nobody
 13) pop   14) postfix  15) root    16) spug   17) sshd   18) tim
 Enter number of choice: 18
 tim:x:213:100:Tim Maher:/home/tim:/bin/bash
 Enter number of choice: ^D
</pre> <h3>menu_ls.plx</h3>
<p>This program shows a prototype for a menu-oriented front end to a UNIX command, that prompts the user for command-option choices, assembles the requested command, and then runs it.</p>
<p>It employs the user's numeric choice, stored in the $Reply variable, to extract from an array the command option associated with each option description.</p>

<pre> use Shell::POSIX::Select qw($Heading $Prompt $Eof) ;
 # following avoids used-only once warning
 my ($type, $format) ;
 
 # Would be more Perlish to associate choices with options
 # via a Hash, but this approach demonstrates $Reply variable
 
 @formats = ( 'regular', 'long' ) ;
 @fmt_opt = ( '',        '-l'   ) ;
 
 @types   = ( 'only non-hidden', 'all files' ) ;
 @typ_opt = ( '',                '-a' ,      ) ;
 
 print &quot;** LS-Command Composer **\n\n&quot; ;
 
 $Heading=&quot;\n**** Style Menu ****&quot; ;
 $Prompt= &quot;Choose listing style:&quot; ;
 OUTER:
   select $format ( @formats ) {
       $user_format=$fmt_opt[ $Reply - 1 ] ;
   
       $Heading=&quot;\n**** File Menu ****&quot; ;
       $Prompt=&quot;Choose files to list:&quot; ;
       select $type ( @types ) {   # ^D restarts OUTER
           $user_type=$typ_opt[ $Reply - 1 ] ;
           last OUTER ;    # leave loops once final choice obtained
       }
   }
 $Eof  and  exit ;   # handle ^D to OUTER
 
 # Now construct user's command
 $command=&quot;ls  $user_format  $user_type&quot; ;
 
 # Show command, for educational value
 warn &quot;\nPress &lt;ENTER&gt; to execute \&quot;$command\&quot;\n&quot; ;
 # Now wait for input, then run command
 defined &lt;&gt;  or  print &quot;\n&quot;  and  exit ;    
 
 system $command ;    # finally, run the command
</pre>
<p><b>Screen</b></p>

<pre> menu_ls.plx
 
 ** LS-Command Composer **
 
 1) regular    2) long
 Choose listing format: 2
 
 1) only non-hidden   2) all files
 Choose files to list:  2 
 
 Press &lt;ENTER&gt; to execute &quot;ls -l -a&quot; &lt;ENTER&gt;
 total 13439
 -rw-r--r--    1 yumpy   gurus    1083 Feb  4 15:41 README
 -rw-rw-r--    6 yumpy   gurus     277 Dec 17 14:36 .exrc.mmkeys
 -rw-rw-r--    7 yumpy   gurus     285 Jan 16 18:45 .exrc.podkeys
 $
</pre> <h2>BUGS</h2> <h3>UNIX Orientation</h3>
<p>I've been a UNIX programmer since 1976, and a Linux proponent since 1992, so it's most natural for me to program for those platforms. Accordingly, this early release has some minor features that are only allowed, or perhaps only entirely functional, on UNIX-like systems. I'm open to suggestions on how to implement some of these features in a more portable manner.</p>
<p>Some of the programming examples are also UNIX oriented, but it should be easy enough for those specializing on other platforms to make the necessary adapations. 8-}</p> <h3>Terminal Display Modes</h3>
<p>These have been tested under UNIX/Linux, and work as expected, using <b>tput</b>. When time permits, I'll convert to a portable implementation that will support other OSs.</p> <h3>Incorrect Line Numbers in Warnings</h3>
<p>Because this module inserts new source code into your program, Perl messages that reference line numbers will refer to a different source file than you wrote. For this reason, only messages referring to lines before the first &quot;select&quot; loop in your program will be correct.</p>
<p>If you're on a UNIX-like system, by enabling the &quot;debugging&quot; and &quot;logging&quot; options (see &quot;Debug&quot; and &quot;Logging&quot;), you can get an on-screen report of the proper offset to apply to interpret the line numbers of the source code that gets dumped to the <i>/tmp/SELECT_source</i> file. Of course, if everything works correctly, you'll have little reason to look at the source. 8-}</p> <h3>Please Report Bugs!</h3>
<p>This is a non-trivial program, that does some fairly complex parsing and data munging, so I'm sure there are some latent bugs awaiting your discovery. Please share them with me, by emailing the offending code, and/or the diagnostic messages enabled by the <i>debug</i> option setting (see &quot;IMPORTS AND OPTIONS&quot;).</p> <h2>TODO-LIST</h2> <h3>More Shell-like Menus</h3>
<p>In a future release, there could be options for more accurately emulating Bash and Korn-style behavior, if anybody cares (the main difference is in how the items are ordered in the menus).</p> <h3>More Extensive Test Suite</h3>
<p>More tests are needed, especially for the complex and tricky cases.</p> <h2>MODULE DEPENDENCIES</h2>
<pre> File::Spec::Functions
 Text::Balanced
 Filter::Simple
</pre> <h2>EXPORTS: Default</h2>
<pre> $Reply
</pre>
<p>This variable is &quot;local&quot;ized to each &quot;select&quot; loop, and provides the menu-number of the most recent valid selection. For an example of its use, see &quot;menu_ls.plx&quot;.</p> <h2>EXPORTS: Optional</h2>
<pre> $Heading
 $Prompt
 $MaxColumns
 $Eof
</pre>
<p>See &quot;IMPORTS AND OPTIONS&quot; for details.</p> <h2>SCRIPTS</h2>
<pre> browse_images
 browse_jpeg
 browse_records
 delete_file
 lc_filename
 long_listem
 menu_ls
 order
 perl_man
 pick
 pick_file
</pre> <h2>AUTHOR</h2>
<pre>  Tim Maher
</pre> <h2>MAINTAINER</h2>
<pre>  Martin Thurn
  mthurn@cpan.org
</pre> <h2>ACKNOWLEDGEMENTS</h2>
<p>I probably never would have even attempted to write this module if it weren't for the provision of Filter::Simple by Damian Conway, which I ruthlessly exploited to make a hard job easy.</p>
<p><i>The Damian</i> also gave useful tips during the module's development, for which I'm grateful.</p>
<p>I <i>definitely</i> wouldn't have ever written this module, if I hadn't found myself writing a chapter on <i>Looping</i> for my upcoming <b>Manning Publications</b> book, and once again lamenting the fact that the most friendly Shell loop was still missing from Perl. So in a fit of zeal, I vowed to rectify that oversight!</p>
<p>I hope you find this module as useful as I do! 8-}</p>
<p>For more examples of how this loop can be used in Perl programs, watch for my upcoming book, <i>Minimal Perl: for Shell Users and Programmers</i> (see &lt;http://teachmeperl.com/mp4sh.html&gt;) in early fall, 2003.</p> <h2>SEE ALSO</h2>
<pre> man ksh     # on UNIX or UNIX-like systems
 man bash    # on UNIX or UNIX-like systems
</pre> <h2>DON'T SEE ALSO</h2>
<p><b>perldoc -f select</b>, which has nothing to do with this module (the names just happen to match up).</p> <h2>VERSION</h2>
<p>This document describes version 0.08.</p> <h2>LICENSE</h2>
<p>Copyright (C) 2002-2003, Timothy F. Maher. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
