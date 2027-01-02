---
title: "Term::Prompt(3)"
name: "term-prompt"
section: "3"
letter: "t"
url: "/docs/linux/man/3-term-prompt/"
description: "Term::Prompt – Perl extension for prompting a user for information"
---

<p>Term::Prompt – Perl extension for prompting a user for information</p> <h2>SYNOPSIS</h2>
<pre><code>    use Term::Prompt;
    $value = prompt(...);
    use Term::Prompt qw(termwrap);
    print termwrap(...);
    $Term::Prompt::MULTILINE_INDENT = '';</code></pre><h2>PREREQUISITES</h2>
<p>You must have Text::Wrap and Term::ReadKey available on your system.</p> <h2>DESCRIPTION</h2>
<p>This main function of this module is to accept interactive input. You specify the type of inputs allowed, a prompt, help text and defaults and it will deal with the user interface, (and the user!), by displaying the prompt, showing the default, and checking to be sure that the response is one of the legal choices. Additional 'types' that could be added would be a phone type, a social security type, a generic numeric pattern type...</p> <h2>FUNCTIONS</h2> <h3>prompt</h3>
<p>This is the main function of the module. Its first argument determines its usage and is one of the following single characters:</p>

<pre> x: do not care
 a: alpha-only
 n: numeric-only
 i: ignore case
 c: case sensitive
 r: ranged by the low and high values
 f: floating-point
 y: yes/no
 e: regular expression
 s: sub (actually, a code ref, but 'c' was taken)
 p: password (keystrokes not echoed)
 m: menu
</pre>
<dl> 
<dt>x: do not care</dt> 
<dd> <pre> $result = prompt('x', 'text prompt', 'help prompt', 'default' );
    </pre> <p>$result is whatever the user types.</p> </dd> 
<dt>a: alpha-only</dt> 
<dd> <pre> $result = prompt('a', 'text prompt', 'help prompt', 'default' );
    </pre> <p>$result is a single 'word' consisting of [A-Za-z] only. The response is rejected until it conforms.</p> </dd> 
<dt>n: numeric-only</dt> 
<dd> <pre> $result = prompt('n', 'text prompt', 'help prompt', 'default' );
    </pre> <p>The result will be a positive integer or 0.</p>  <pre> $result = prompt('-n', 'text prompt', 'help prompt', 'default' );
    </pre> <p>The result will be a negative integer or 0.</p>  <pre> $result = prompt('+-n', 'text prompt', 'help prompt', 'default' );
    </pre> <p>The result will be a any integer or 0.</p> </dd> 
<dt>i: ignore case</dt> 
<dd> <pre> $result = prompt('i', 'text prompt', 'help prompt', 'default',
                      'legal_options-ignore-case-list');
    </pre> </dd> 
<dt>c: case sensitive</dt> 
<dd> <pre> $result = prompt('c', 'text prompt', 'help prompt', 'default',
                      'legal_options-case-sensitive-list');
    </pre> </dd> 
<dt>r: ranged by the low and high values</dt> 
<dd> <pre> $result = prompt('r', 'text prompt', 'help prompt', 'default',
                  'low', 'high');
    </pre> </dd> 
<dt>f: floating-point</dt> 
<dd> <pre> $result = prompt('f', 'text prompt', 'help prompt', 'default');
    </pre> <p>The result will be a floating-point number.</p> </dd> 
<dt>y: yes/no</dt> 
<dd> <pre> $result = prompt('y', 'text prompt', 'help prompt', 'default')
    </pre> <p>The result will be 1 for y, 0 for n. A default not starting with y, Y, n or N will be treated as y for positive, n for negative.</p> </dd> 
<dt>e: regular expression</dt> 
<dd> <pre> $result = prompt('e', 'text prompt', 'help prompt', 'default',
                  'regular expression');
    </pre> <p>The regular expression has and implicit ^ and $ surrounding it; just put in .* before or after if you need to free it up before or after.</p> </dd> 
<dt>s: sub</dt> 
<dd> <pre> $result = prompt('s', 'text prompt', 'help prompt', 'default',
                  sub { warn 'Your input was ' . shift; 1 });
 $result = prompt('s', 'text prompt', 'help prompt', 'default',
                  \&amp;my_custom_validation_handler);
    </pre> <p>User reply is passed to given code reference as first and only argument. If code returns true, input is accepted.</p> </dd> 
<dt>p: password</dt> 
<dd> <pre> $result = prompt('p', 'text prompt', 'help prompt', 'default' );
    </pre> <p>$result is whatever the user types, but the characters are not echoed to the screen.</p> </dd> 
<dt>m: menu</dt> 
<dd> <pre> @results = prompt(
                        'm',
                        {
                        prompt           =&gt; 'text prompt',
                        title            =&gt; 'My Silly Menu',
            items            =&gt; [ qw (foo bar baz biff spork boof akak) ],
                        order            =&gt; 'across',
                        rows             =&gt; 1,
                        cols             =&gt; 1,
                        display_base     =&gt; 1,
                        return_base      =&gt; 0,
                        accept_multiple_selections =&gt; 0,
                        accept_empty_selection     =&gt; 0,
            ignore_whitespace =&gt; 0,
            separator         =&gt; '[^0-9]+'
                        },
                    'help prompt',
                        'default');
    </pre> <p>This will create a menu with numbered items to select. You replace the normal <i>prompt</i> argument with a hash reference containing this information:</p> </dd>
</dl> <dl> 
<dt>prompt</dt> 
<dd>The prompt string.</dd> 
<dt>title</dt> 
<dd>Text printed above the menu.</dd> 
<dt>items</dt> 
<dd>An array reference to the list of text items to display. They will be numbered ascending in the order presented.</dd> 
<dt>order</dt> 
<dd>If set to 'across', the item numbers run across the menu:  <pre> 1) foo    2) bar    3) baz
 4) biff   5) spork  6) boof
 7) akak
    </pre> <p>If set to 'down', the item numbers run down the menu:</p>  <pre> 1) foo    4) biff   7) akak
 2) bar    5) spork
 3) baz    6) boof
    </pre> <p>'down' is the default.</p> </dd> 
<dt>rows,cols</dt> 
<dd>Forces the number of rows and columns. Otherwise, the number of rows and columns is determined from the number of items and the maximum length of an item with its number. <p>Usually, you would set rows = 1 or cols = 1 to force a non-wrapped layout. Setting both in tandem is untested. Cavet programmer.</p> </dd> 
<dt>display_base,return_base</dt> 
<dd>Internally, the items are indexed the 'Perl' way, from 0 to scalar -1. The display_base is the number added to the index on the menu display. The return_base is the number added to the index before the reply is returned to the programmer. <p>The defaults are 1 and 0, respectively.</p> </dd> 
<dt>accept_multiple_selections</dt> 
<dd>When set to logical true (1 will suffice), more than one menu item may be selected. The return from <i></i><b><i>prompt()</i></b><i></i> will be an array or array ref, depending on how it is called. <p>The default is 0. The return value is a single scalar containing the selection.</p> </dd> 
<dt>accept_empty_selection</dt> 
<dd>When set to logical true (1 will suffice), if no items are selected, the menu will not be repeated and the 'empty' selection will be returned. The value of an 'empty' selection is an empty array or a reference to same, if <i>accept_multiple_selections</i> is in effect, or <i>undef</i> if not.</dd> 
<dt>separator</dt> 
<dd>A regular expression that defines what characters are allowed between multiple responses. The default is to allow all non-numeric characters to be separators. That can cause problems when a user mistakenly enters the lead letter of the menu item instead of the item number. You are better off replacing the default with something more reasonable, such as:  <pre> [,]    ## Commas
 [,/]   ## Commas or slashes
 [,/\s] ## Commas or slashes or whitespace
    </pre> </dd> 
<dt>ignore_whitespace</dt> 
<dd>When set, allows spaces between menu responses to be ignored, so that  <pre> 1, 5, 6
    </pre> <p>is collapsed to</p>  <pre> 1,5,6
    </pre> <p>before parsing. <b>NOTE:</b> Do not set this option if you are including whitespace as a legal separator.</p> </dd> 
<dt>ignore_empties</dt> 
<dd>When set, consecutive separators will not result in an empty entry. For example, without setting this option:  <pre> 1,,8,9
    </pre> <p>will result in a return of</p>  <pre> (1,'',8,9)
    </pre> <p>When set, the return will be:</p>  <pre> (1,8,9)
    </pre> <p>which is probably what you want.</p> </dd>
</dl>  <h3>Other Functions and Variables</h3>
<dl> 
<dt>termwrap</dt> 
<dd>Part of Term::Prompt is the optionally exported function termwrap, which is used to wrap lines to the width of the currently selected filehandle (or to STDOUT or STDERR if the width of the current filehandle cannot be determined). It uses the GetTerminalSize function from Term::ReadKey then Text::Wrap.</dd> 
<dt>MULTILINE_INDENT</dt> 
<dd>This package variable holds the string to be used to indent lines of a multiline prompt, after the first line. The default is &quot;\t&quot;, which is how the module worked before the variable was exposed. If you do not want ANY indentation:  <pre> $Term::Prompt::MULTILINE_INDENT = '';
    </pre> </dd>
</dl> <h3>Text and Help Prompts</h3>
<p>What, you might ask, is the difference between a 'text prompt' and a 'help prompt'? Think about the case where the 'legal_options' look something like: '1-1000'. Now consider what happens when you tell someone that '0' is not between 1-1000 and that the possible choices are: :) 1 2 3 4 5 ..... This is what the 'help prompt' is for.</p>
<p>It will work off of unique parts of 'legal_options'.</p>
<p>Changed by Allen - if you capitalize the type of prompt, it will be treated as a true 'help prompt'; that is, it will be printed ONLY if the menu has to be redisplayed due to and entry error. Otherwise, it will be treated as a list of options and displayed only the first time the menu is displayed.</p>
<p>Capitalizing the type of prompt will also mean that a return may be accepted as a response, even if there is no default; whether it actually is will depend on the type of prompt. Menus, for example, do not do this.</p> <h2>AUTHOR</h2>
<p>Original Author: Mark Henderson (henderson@mcs.anl.gov or systems@mcs.anl.gov). Derived from im_prompt2.pl, from anlpasswd (see ftp://info.mcs.anl.gov/pub/systems/), with permission.</p>
<p>Contributors:</p>
<p>E. Allen Smith (easmith@beatrice.rutgers.edu): Revisions for Perl 5, additions of alternative help text presentation, floating point type, regular expression type, yes/no type, line wrapping and regular expression functionality added by E. Allen Smith.</p>
<p>Matthew O. Persico (persicom@cpan.org): Addition of menu functionality and $Term::Prompt::MULTILINE_INDENT.</p>
<p>Tuomas Jormola (tjormola@cc.hut.fi): Addition of code refs.</p>
<p>Current maintainer: Matthew O. Persico (persicom@cpan.org)</p> <h2>SEE ALSO</h2>
<p>perl, Term::ReadKey, and Text::Wrap.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2004 by Matthew O. Persico</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.6.1 or, at your option, any later version of Perl 5 you may have available.</p>
