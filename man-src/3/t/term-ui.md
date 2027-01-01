---
title: "Term::UI(3)"
name: "term-ui"
section: "3"
letter: "t"
url: "/docs/linux/man/3-term-ui/"
description: "Term::UI – Term::ReadLine UI made easy"
---

<p>Term::UI – Term::ReadLine UI made easy</p> <h2>SYNOPSIS</h2>
<pre><code>    use Term::UI;
    use Term::ReadLine;
    my $term = Term::ReadLine-&gt;new('brand');
    my $reply = $term-&gt;get_reply(
                    prompt =&gt; 'What is your favourite colour?',
                    choices =&gt; [qw|blue red green|],
                    default =&gt; 'blue',
    );
    my $bool = $term-&gt;ask_yn(
                        prompt =&gt; 'Do you like cookies?',
                        default =&gt; 'y',
                );
    my $string = q[some_command -option --no-foo --quux='this thing'];
    my ($options,$munged_input) = $term-&gt;parse_options($string);
    ### don't have Term::UI issue warnings -- default is '1'
    $Term::UI::VERBOSE = 0;
    ### always pick the default (good for non-interactive terms)
    ### -- default is '0'
    $Term::UI::AUTOREPLY = 1;
    ### Retrieve the entire session as a printable string:
    $hist = Term::UI::History-&gt;history_as_string;
    $hist = $term-&gt;history_as_string;</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Term::UI&quot; is a transparent way of eliminating the overhead of having to format a question and then validate the reply, informing the user if the answer was not proper and re-issuing the question.</p>
<p>Simply give it the question you want to ask, optionally with choices the user can pick from and a default and &quot;Term::UI&quot; will DWYM.</p>
<p>For asking a yes or no question, there's even a shortcut.</p> <h2>HOW IT WORKS</h2>
<p>&quot;Term::UI&quot; places itself at the back of the &quot;Term::ReadLine&quot; @ISA array, so you can call its functions through your term object.</p>
<p>&quot;Term::UI&quot; uses &quot;Term::UI::History&quot; to record all interactions with the commandline. You can retrieve this history, or alter the filehandle the interaction is printed to. See the &quot;Term::UI::History&quot; manpage or the &quot;SYNOPSIS&quot; for details.</p> <h2>METHODS</h2> <h3>$reply = $term-&gt;get_reply( prompt =&gt; 'question?', [choices =&gt; \@list, default =&gt; $list[0], preput =&gt; &quot;text to put as default user input&quot;, multi =&gt; BOOL, print_me =&gt; &quot;extra text to print &amp; record&quot;, allow =&gt; $ref] );</h3>
<p>&quot;get_reply&quot; asks a user a question, and then returns the reply to the caller. If the answer is invalid (more on that below), the question will be reposed, until a satisfactory answer has been entered.</p>
<p>You have the option of providing a list of choices the user can pick from using the &quot;choices&quot; argument. If the answer is not in the list of choices presented, the question will be reposed.</p>
<p>If you provide a &quot;default&quot; answer, this will be returned when either $AUTOREPLY is set to true, (see the &quot;GLOBAL VARIABLES&quot; section further below), or when the user just hits &quot;enter&quot;.</p>
<p>The &quot;preput&quot; argument allows to specify a text that will be inserted to the prompt line as the initial input which may be edited, deleted or accepted by the user. If you supply the empty string as the &quot;preput&quot; argument then the &quot;default&quot; value will be preputted. It will only work if the underlying readline module provide support for it (now it is supported only by the &quot;Term::Readline::Gnu&quot;).</p>
<p>You can indicate that the user is allowed to enter multiple answers by toggling the &quot;multi&quot; flag. Note that a list of answers will then be returned to you, rather than a simple string.</p>
<p>By specifying an &quot;allow&quot; handler, you can yourself validate the answer a user gives. This can be any of the types that the Params::Check &quot;allow&quot; function allows, so please refer to that manpage for details.</p>
<p>Finally, you have the option of adding a &quot;print_me&quot; argument, which is simply printed before the prompt. It's printed to the same file handle as the rest of the questions, so you can use this to keep track of a full session of Q&amp;A with the user, and retrieve it later using the &quot;Term::UI-&gt;history_as_string&quot; function.</p>
<p>See the &quot;EXAMPLES&quot; section for samples of how to use this function.</p> <h3>$bool = $term-&gt;ask_yn( prompt =&gt; &quot;your question&quot;, [default =&gt; (y|1,n|0), print_me =&gt; &quot;extra text to print &amp; record&quot;] )</h3>
<p>Asks a simple &quot;yes&quot; or &quot;no&quot; question to the user, returning a boolean indicating &quot;true&quot; or &quot;false&quot; to the caller.</p>
<p>The &quot;default&quot; answer will automatically returned, if the user hits &quot;enter&quot; or if $AUTOREPLY is set to true. See the &quot;GLOBAL VARIABLES&quot; section further below.</p>
<p>Also, you have the option of adding a &quot;print_me&quot; argument, which is simply printed before the prompt. It's printed to the same file handle as the rest of the questions, so you can use this to keep track of a full session of Q&amp;A with the user, and retrieve it later using the &quot;Term::UI-&gt;history_as_string&quot; function.</p>
<p>See the &quot;EXAMPLES&quot; section for samples of how to use this function.</p> <h3>($opts, $munged) = $term-&gt;parse_options( STRING );</h3>
<p>&quot;parse_options&quot; will convert all options given from an input string to a hash reference. If called in list context it will also return the part of the input string that it found no options in.</p>
<p>Consider this example:</p>

<pre>    my $str =   q[command --no-foo --baz --bar=0 --quux=bleh ] .
                q[--option=&quot;some'thing&quot; -one-dash -single=blah' arg];
    my ($options,$munged) =  $term-&gt;parse_options($str);
    ### $options would contain: ###
    $options = {
                'foo'       =&gt; 0,
                'bar'       =&gt; 0,
                'one-dash'  =&gt; 1,
                'baz'       =&gt; 1,
                'quux'      =&gt; 'bleh',
                'single'    =&gt; 'blah\'',
                'option'    =&gt; 'some\'thing'
    };
    ### and this is the munged version of the input string,
    ### ie what's left of the input minus the options
    $munged = 'command arg';
</pre>
<p>As you can see, you can either use a single or a double &quot;-&quot; to indicate an option. If you prefix an option with &quot;no-&quot; and do not give it a value, it will be set to 0. If it has no prefix and no value, it will be set to 1. Otherwise, it will be set to its value. Note also that it can deal fine with single/double quoting issues.</p> <h3>$str = $term-&gt;history_as_string</h3>
<p>Convenience wrapper around &quot;Term::UI::History-&gt;history_as_string&quot;.</p>
<p>Consult the &quot;Term::UI::History&quot; man page for details.</p> <h2>GLOBAL VARIABLES</h2>
<p>The behaviour of Term::UI can be altered by changing the following global variables:</p> <h3>$Term::UI::VERBOSE</h3>
<p>This controls whether Term::UI will issue warnings and explanations as to why certain things may have failed. If you set it to 0, Term::UI will not output any warnings. The default is 1;</p> <h3>$Term::UI::AUTOREPLY</h3>
<p>This will make every question be answered by the default, and warn if there was no default provided. This is particularly useful if your program is run in non-interactive mode. The default is 0;</p> <h3>$Term::UI::INVALID</h3>
<p>This holds the string that will be printed when the user makes an invalid choice. You can override this string from your program if you, for example, wish to do localization. The default is &quot;Invalid selection, please try again: &quot;</p> <h3>$Term::UI::History::HISTORY_FH</h3>
<p>This is the filehandle all the print statements from this module are being sent to. Please consult the &quot;Term::UI::History&quot; manpage for details.</p>
<p>This defaults to *STDOUT.</p> <h2>EXAMPLES</h2> <h3>Basic get_reply sample</h3>
<pre>    ### ask a user (with an open question) for their favourite colour
    $reply = $term-&gt;get_reply( prompt =&gt; 'Your favourite colour? );
</pre>
<p>which would look like:</p>

<pre>    Your favourite colour?
</pre>
<p>and $reply would hold the text the user typed.</p> <h3>get_reply with choices</h3>
<pre>    ### now provide a list of choices, so the user has to pick one
    $reply = $term-&gt;get_reply(
                prompt  =&gt; 'Your favourite colour?',
                choices =&gt; [qw|red green blue|] );
</pre>
<p>which would look like:</p>

<pre>      1&gt; red
      2&gt; green
      3&gt; blue
    Your favourite colour?
</pre>
<p>$reply will hold one of the choices presented. &quot;Term::UI&quot; will repose the question if the user attempts to enter an answer that's not in the list of choices. The string presented is held in the $Term::UI::INVALID variable (see the &quot;GLOBAL VARIABLES&quot; section for details.</p> <h3>get_reply with choices and default</h3>
<pre>    ### provide a sensible default option -- everyone loves blue!
    $reply = $term-&gt;get_reply(
                prompt  =&gt; 'Your favourite colour?',
                choices =&gt; [qw|red green blue|],
                default =&gt; 'blue' );
</pre>
<p>which would look like:</p>

<pre>      1&gt; red
      2&gt; green
      3&gt; blue
    Your favourite colour? [3]:
</pre>
<p>Note the default answer after the prompt. A user can now just hit &quot;enter&quot; (or set $Term::UI::AUTOREPLY -- see the &quot;GLOBAL VARIABLES&quot; section) and the sensible answer 'blue' will be returned.</p> <h3>get_reply using print_me &amp; multi</h3>
<pre>    ### allow the user to pick more than one colour and add an
    ### introduction text
    @reply = $term-&gt;get_reply(
                print_me    =&gt; 'Tell us what colours you like',
                prompt      =&gt; 'Your favourite colours?',
                choices     =&gt; [qw|red green blue|],
                multi       =&gt; 1 );
</pre>
<p>which would look like:</p>

<pre>    Tell us what colours you like
      1&gt; red
      2&gt; green
      3&gt; blue
    Your favourite colours?
</pre>
<p>An answer of &quot;3 2 1&quot; would fill @reply with &quot;blue green red&quot;</p> <h3>get_reply &amp; allow</h3>
<pre>    ### pose an open question, but do a custom verification on
    ### the answer, which will only exit the question loop, if
    ### the answer matches the allow handler.
    $reply = $term-&gt;get_reply(
                prompt  =&gt; &quot;What is the magic number?&quot;,
                allow   =&gt; 42 );
</pre>
<p>Unless the user now enters 42, the question will be reposed over and over again. You can use more sophisticated &quot;allow&quot; handlers (even subroutines can be used). The &quot;allow&quot; handler is implemented using &quot;Params::Check&quot;'s &quot;allow&quot; function. Check its manpage for details.</p> <h3>an elaborate ask_yn sample</h3>
<pre>    ### ask a user if he likes cookies. Default to a sensible 'yes'
    ### and inform him first what cookies are.
    $bool = $term-&gt;ask_yn( prompt   =&gt; 'Do you like cookies?',
                           default  =&gt; 'y',
                           print_me =&gt; 'Cookies are LOVELY!!!' );
</pre>
<p>would print:</p>

<pre>    Cookies are LOVELY!!!
    Do you like cookies? [Y/n]:
</pre>
<p>If a user then simply hits &quot;enter&quot;, agreeing with the default, $bool would be set to &quot;true&quot;. (Simply hitting 'y' would also return &quot;true&quot;. Hitting 'n' would return &quot;false&quot;)</p>
<p>We could later retrieve this interaction by printing out the Q&amp;A history as follows:</p>

<pre>    print $term-&gt;history_as_string;
</pre>
<p>which would then print:</p>

<pre>    Cookies are LOVELY!!!
    Do you like cookies? [Y/n]:  y
</pre>
<p>There's a chance we're doing this non-interactively, because a console is missing, the user indicated he just wanted the defaults, etc.</p>
<p>In this case, simply setting $Term::UI::AUTOREPLY to true, will return from every question with the default answer set for the question. Do note that if &quot;AUTOREPLY&quot; is true, and no default is set, &quot;Term::UI&quot; will warn about this and return &quot;undef&quot;.</p> <h2>See Also</h2>
<p>&quot;Params::Check&quot;, &quot;Term::ReadLine&quot;, &quot;Term::UI::History&quot;</p> <h2>BUG REPORTS</h2>
<p>Please report bugs or other issues to &lt;bug-term-ui@rt.cpan.org&lt;gt&gt;.</p> <h2>AUTHOR</h2>
<p>This module by Jos Boumans &lt;kane@cpan.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>This library is free software; you may redistribute and/or modify it under the same terms as Perl itself.</p>
