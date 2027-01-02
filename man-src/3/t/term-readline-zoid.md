---
title: "Term::ReadLine::Zoid(3)"
name: "term-readline-zoid"
section: "3"
letter: "t"
url: "/docs/linux/man/3-term-readline-zoid/"
description: "Term::ReadLine::Zoid – another ReadLine package"
---

<p>Term::ReadLine::Zoid – another ReadLine package</p> <h2>SYNOPSIS</h2>
<pre><code>        # In your app:
        use Term::ReadLine;
        my $term = Term::ReadLine-&gt;new("my app");
        
        my $prompt = "eval: ";
        my $OUT = $term-&gt;OUT || \*STDOUT;
        while ( defined ($_ = $term-&gt;readline($prompt)) ) {
                # Think while (&lt;STDIN&gt;) {}
                my $res = eval($_);
                warn $@ if $@;
                print $OUT $res, "\n" unless $@;
        }
        
        # In some rc file
        export PERL_RL=Zoid</code></pre><h2>DESCRIPTION</h2>
<p>This package provides a set of modules that form an interactive input buffer written in plain perl with minimal dependencies. It features almost all key-bindings described in the posix spec for the <b><a href="/docs/linux/man/1-sh/">sh</a></b>(1) utility with some extensions like multiline editing; this includes a vi-command mode with a save-buffer (for copy-pasting) and an undo-stack.</p>
<p>Historically this code was part of the Zoidberg shell, but this implementation is complete independent from zoid and uses the Term::ReadLine interface, so it can be used with other perl programs.</p>
<p>( The documentation sometimes referes to 'the application', this is the program using the ReadLine module for input. )</p> <h2>ENVIRONMENT</h2>
<p>The Term::ReadLine interface module uses the &quot;PERL_RL&quot; variable to decide which module to load; so if you want to use this module for all your perl applications, try something like:</p>

<pre>        export PERL_RL=Zoid
</pre> <h2>KEY MAPPING</h2>
<p>The function name is given between parenthesis, these can be used for privat key maps.</p> <h3>Default keymap</h3>
<p>The default key mapping is as follows:</p>
<dl> 
<dt>escape, ^[ (<i>switch_mode_command</i>)</dt> 
<dd>Place the line editor in command mode, see Term::ReadLine::Zoid::ViCommand.</dd> 
<dt>^C (<i>return_empty_string</i>)</dt> 
<dd>End editing and return an empty string.</dd> 
<dt>^D (<i>delete_char_or_eof</i>)</dt> 
<dd>For a single line buffer ends editing and returns &quot;undef&quot; if the line is empty, else it deletes a char. For a multiline buffer, ends editing and returns the lines to the application if the cursor is on the last line and this line is empty, else it deletes a char. <p>Note that the <i>delete_char_or_eof</i> function does what <i>delete_char</i> should do to be compatible with GNU readline lib.</p> </dd> 
<dt>delete (<i>delete_char</i>)</dt> 
 
<dt>backspace, ^H, ^? (<i>backward_delete_char</i>)</dt> 
<dd>Delete and backspace kill the current or previous character. The key '^?' is by default considered a backspace because most modern keyboards use this key for the &quot;backspace&quot; key and an escape sequence for the &quot;delete&quot; key. Of course '^H' is also considered a backspace.</dd> 
<dt>tab, ^I (<i>complete</i>)</dt> 
<dd>Try to complete the bigword on left of the cursor. <p>There is no default completion included in this package, so unless you define a custom expansion it doesn't do anything. See the &quot;completion_function&quot; option.</p> <p>Uses the PAGER environment variable to find a suitable pager when there are more completions to be shown then would fit on the screen.</p> <p>See also the &quot;autolist&quot; and &quot;maxcomplete&quot; options.</p> </dd> 
<dt>return, ^J (<i>accept_line</i>)</dt> 
<dd>End editing and return the edit line to the application unless the newline is escaped. <p>If _all_ lines in the buffer end with a single '\', the newline is considered escaped you can continue typing on the next line. This behaviour can be a bit unexpected because this module has multiline support which historic readline implementations have not, historically the escaping of a newline is done by the application not by the library. The suppress this behaviour, and let the application do it's thing, disable the &quot;automultiline&quot; option.</p> <p>To enter the real multiline editing mode, press 'escape m', see Term::ReadLine::Zoid::MultiLine.</p> </dd> 
<dt>^O (<i>operate_and_get_next</i>)</dt> 
<dd>Return the current buffer to the application but remember where we are in history. This can be used to quickly (re-)execute series of commands from history.</dd> 
<dt>^K (<i>kill_line</i>)</dt> 
<dd>Delete from cursor to the end of the line.</dd> 
<dt>^L (<i>clear_screen</i>)</dt> 
<dd>Clear entire screen. In contrast with other readline libraries, the prompt will remain at the bottom of the screen.</dd> 
<dt>^R (<i>switch_mode_isearch</i>)</dt> 
<dd>Enter incremental search mode, see Term::ReadLine::Zoid::ISearch.</dd> 
<dt>^U (<i>unix_line_discard</i>)</dt> 
<dd>This is also known as the &quot;kill&quot; char. It deletes all characters on the edit line and puts them in the save buffer. You can paste them back in later with 'escape-p'.</dd> 
<dt>^V (<i>quoted_insert</i>)</dt> 
<dd>Insert next key literally, ignoring any key-bindings. <p>WARNING: control or escape chars in the editline can cause unexpected results</p> </dd> 
<dt>^W (<i>unix_word_rubout</i>)</dt> 
<dd>Delete the word before the cursor.</dd> 
<dt>insert (<i>overwrite_mode</i>)</dt> 
<dd>Toggle replace bit.</dd> 
<dt>home, ^A (<i>beginning_of_line</i>)</dt> 
<dd>Move cursor to the begin of the edit line.</dd> 
<dt>end, ^E (<i>end_of_line</i>)</dt> 
<dd>Move cursor to the end of the edit line.</dd> 
<dt>left, ^B (<i>backward_char</i>)</dt> 
 
<dt>right, ^F (<i>forward_char</i>)</dt> 
<dd>These keys can be used to move the cursor in the edit line.</dd> 
<dt>up, page_up, ^P (<i>previous_history</i>)</dt> 
 
<dt>down, page_down, ^N (<i>next_history</i>)</dt> 
<dd>These keys are used to rotate the history.</dd>
</dl> <h3>Multi-line keymap</h3>
<p>The following keys are different in mutline mode, the others fall back to the default behaviour.</p>
<dl> 
<dt>return (<i>insert_line</i>)</dt> 
<dd>Insert a newline at the current cursor position.</dd> 
<dt>up (<i>backward_line</i>)</dt> 
<dd>Move the cursor one line up.</dd> 
<dt>down (<i>forward_line</i>)</dt> 
<dd>Move the cursor one line down.</dd> 
<dt>page_up (<i>page_up</i>)</dt> 
<dd>Move the cursor one screen down, or to the bottom of the buffer.</dd> 
<dt>page_down (<i>page_down</i>)</dt> 
<dd>Move the cursor one screen up, or to the top of the buffer.</dd>
</dl> <h3>Unmapped functions</h3>
<dl> 
<dt><i>return_eof</i></dt> 
<dd>End editing and return &quot;undef&quot;.</dd> 
<dt><i>return_eof_maybe</i></dt> 
<dd>End editing and return &quot;undef&quot; if the buffer is completely empty.</dd> 
<dt><i>possible_completions</i></dt> 
<dd>Like <i>complete</i> but only shows the completions without actually doing them.</dd> 
<dt><i>redraw_current_line</i></dt> 
<dd>Redraw the current line. This is done all the time automatically so you'll almost never need to call this one explicitly.</dd>
</dl> <h2>ATTRIBS</h2>
<p>The hash with options can be accessed with the &quot;Attribs&quot; method. These can be modified from the rc-file (see &quot;FILES&quot;) or can be set from the &quot;PERL_RL&quot; environment variable. For example to disable the &quot;autolist&quot; feature you can set &quot;PERL_RL='Zoid autolist=0'&quot; before you start the application.</p>
<p>( Also they can be altered interactively using the mini-buffer of the command mode, see Term::ReadLine::Zoid::ViCommand. )</p>
<dl> 
<dt>autohistory</dt> 
<dd>If enabled lines are added to the history automatically, subject to &quot;MinLine&quot;. By default enabled.</dd> 
<dt>autoenv</dt> 
<dd>If enabled the environment variables &quot;COLUMNS&quot; and &quot;LINES&quot; are kept up to date. By default enabled.</dd> 
<dt>autolist</dt> 
<dd>If set completions are listed directly when a completion fails, if not set you need to press &quot;tab&quot; twice to see a list of possible completions. By default enabled.</dd> 
<dt>automultiline</dt> 
<dd>See &quot;return&quot; for a description. By default enabled.</dd> 
<dt>beat</dt> 
<dd>This option can contain a CODE reference. It is called on the heartbeat event.</dd> 
<dt>bell</dt> 
<dd>This option can contain a CODE reference. The default is &quot;print &quot;\cG&quot;&quot;, which makes the terminal ring a bell.</dd> 
<dt>comment_begin</dt> 
<dd>This option can be set to a string, if the edit line starts with this string the line is regarded to be a comment and is not returned to the application, but it will appear in the history if 'autohistory' is also set. Defaults to &quot;#&quot;. <p>When there are multiple lines in the buffer they all need to start with the comment string for the buffer to be regarded as a comment.</p> </dd> 
<dt>completion_function</dt> 
<dd>This option can contain either a code ref or the name of a function to perform completion. For compatibility with Term::ReadLine::Perl the global scalar $readline::rl_completion_function will be checked if this option isn't defined. <p>The function will get the following arguments: $word, $buffer, $start. Where $word is the word before the cursor, while $buffer is the complete text on the command line; $start is the offset of $word in $buffer.</p> <p>The function should return a list of possible completions of $word. The completion list is checked for double entries.</p> <p>There is <b>no</b> default.</p> <p>FIXME tell about the meta fields for advanced completion</p> </dd> 
<dt>default_mode</dt> 
<dd>Specifies the mode the buffer starts in when you do a &quot;readline()&quot;, also other modes return to this mode if you exit them. The default is 'insert' which is the single-line insert mode. If you always want to edit in multiline mode set this option to 'multiline'.</dd> 
<dt>maxcomplete</dt> 
<dd>Maximum number of completions to be displayed, when the number of completions is bigger the user is asked before displaying them. If set to zero completions are always displayed. <p>If this option is set to the string 'pager' the user is asked when the number of completions is to big to fit on screen and a pager would be used.</p> </dd> 
<dt>minline</dt> 
<dd>This option controls which lines are included in the history, lines shorter then this number are ignored. When set to &quot;0&quot; all lines are included in the history, when set to &quot;undef&quot; all lines are ignored. Defaults to &quot;0&quot;.</dd> 
<dt>PS2</dt> 
<dd>This option can contain the prompt to be used for extra buffer lines. It defaults to &quot;&gt; &quot;. <p>Although the &quot;PS1&quot; prompt (as specified as an argument to the &quot;readline()&quot; method) can contain newlines, the PS2 prompt can't.</p> </dd> 
<dt>RPS1</dt> 
<dd>This option can contain a string that will be shown on the right side of the screen. This is known as the &quot;right prompt&quot; and the idea is stolen from <b><a href="/docs/linux/man/1-zsh/">zsh</a></b>(1).</dd> 
<dt>title</dt> 
<dd>Used to set the terminal title, defaults to the appname.</dd> 
<dt>low_latency</dt> 
<dd>Changes the escape sequences are read from input. If true delays evalution of the escape key till the next char is known. By default disabled.</dd>
</dl> <h2>FILES</h2>
<p>This module reads a rc-file on initialisation, either <i></i><i>$HOME</i><i>/.perl_rl_zoid_rc</i>, <i></i><i>$HOME</i><i>/.zoid/perl_rl_zoid_rc</i> or <i>/etc/perl_rl_zoid_rc</i>. The rc-file is a perl script with access to the Term::ReadLine::Zoid object through the method &quot;current()&quot;. If you want to have different behaviour for different applications, try to check for &quot;$rl-&gt;{appname}&quot;.</p>

<pre>        # in for example ~/.perl_rl_zoid_rc
        my $rl = Term::ReadLine::Zoid-&gt;current();
        
        # set low latency
        $rl-&gt;Attribs()-&gt;{low_latency} = 1;
        
        # alias control-space to escape
        $rl-&gt;bindchr( chr(0), 'escape' );
        
        # create an ad hoc macro
        $rl-&gt;bindkey('^P', sub { $rl-&gt;press('mplayer -vo sdl ') } );
</pre> <h2>METHODS</h2> <h3>ReadLine api</h3>
<p>Functions specified by the Term::ReadLine documentation.</p>
<dl> 
<dt>&quot;new($appname, $IN, $OUT)&quot;</dt> 
<dd>Simple constructor. Arguments are the application name (used for default prompt and title string) and optional filehandles for input and output.</dd> 
<dt>&quot;ReadLine()&quot;</dt> 
<dd>Returns the name of the current ReadLine module actually used.</dd> 
<dt>&quot;readline($prompt, $preput)&quot;</dt> 
<dd>Returns a string entered by the user. The final newline is stripped, though the string might contain newlines elsewhere. <p>The prompt only supports the escape &quot;!&quot; for the history number of the current line, use &quot;!!&quot; for a literal &quot;!&quot;. All other escapes you need to parse yourself, before supplying the prompt. The prompt defaults to &quot;$appname !&gt; &quot;.</p> <p>If you want to do more with your prompt see Env::PS1.</p> <p>$preput can be used to set some text on the edit line already.</p> </dd> 
<dt>&quot;addhistory($line)&quot;</dt> 
 
<dt>&quot;AddHistory($line)&quot;</dt> 
<dd>Add a command to the history (subject to the &quot;minline&quot; option). <p>If &quot;autohistory&quot; is set this method will be called automatically by &quot;readline&quot;.</p> </dd> 
<dt>&quot;IN()&quot;</dt> 
<dd>Returns the filehandle used for input.</dd> 
<dt>&quot;OUT()&quot;</dt> 
<dd>Returns the filehandle used for output.</dd> 
<dt>&quot;MinLine($value)&quot;</dt> 
<dd>Sets &quot;minline&quot; option to $value and returns old value.</dd> 
<dt>&quot;findConsole()&quot;</dt> 
<dd>TODO - what uses does this have ?</dd> 
<dt>&quot;Attribs()&quot;</dt> 
<dd>Returns a reference to the options hash.</dd> 
<dt>&quot;Features()&quot;</dt> 
<dd>Returns a reference to a hash with names of implemented features. <p>Be aware that the naming scheme is quite arbitrary, this module uses the same names as Term::ReadLine::Gnu for common features.</p> </dd>
</dl> <h3>Extended api</h3>
<dl> 
<dt>&quot;SetHistory(@hist)&quot;</dt> 
 
<dt>&quot;GetHistory()&quot;</dt> 
<dd>Simple acces to the history arry, the &quot;set&quot; function supports both a list and a reference, the &quot;get&quot; function uses &quot;wantarray&quot;. Not sure which behaviour is compatible with T:RL::Gnu.</dd> 
<dt>&quot;TermSize()&quot;</dt> 
<dd>Returns number of columns and lines on the terminal.</dd> 
<dt>&quot;continue()&quot;</dt> 
<dd>This method can be called to continue the previous &quot;readline()&quot; call. Can be used to build a custom auto-mulitline feature.</dd> 
<dt>&quot;current()&quot;</dt> 
<dd>Returns the current T:RL::Zoid object, for use in rc files, see &quot;FILES&quot;.</dd> 
<dt>&quot;bindkey($key, $sub, $map)&quot;</dt> 
<dd>Bind a CODE reference to a key, the function gets called when the key is typed with the key name as an argument. The $map argument is optional and can be either &quot;default&quot;, &quot;command&quot;, &quot;isearch&quot; or &quot;multiline&quot;. <p>If $sub is not a reference it is considered an alias; these aliases are not recursive.</p> <p>For alphanumeric characters the name is the character itself, special characters have long speaking names and control characters are prefixed with a '^'.</p> <p>Binding combination with the meta- or alt-key is not supported (see &quot;NOTES&quot;).</p> </dd>
</dl> <h3>Private api</h3>
<p>Methods for use in overload classes.</p>
<p><i>Avoid using these methods from the application.</i></p>
<dl> 
<dt>&quot;switch_mode($mode)&quot;</dt> 
<dd>Switch to input mode $mode; changes the key map and reblesses the object if the &quot;_on_switch&quot; key returns a class name.</dd> 
<dt>&quot;reset()&quot;</dt> 
<dd>Reset all temporary attributes.</dd> 
<dt>&quot;save()&quot;</dt> 
<dd>Returns a ref with a copy of some temporary attributes. Can be used to switch between multiple edit lines in combination with &quot;restore&quot;.</dd> 
<dt>&quot;restore($save)&quot;</dt> 
<dd>Restores saved attributes.</dd> 
<dt>&quot;set_history($int)&quot;</dt> 
<dd>Sets history entry $int in the buffer.</dd> 
<dt>&quot;longest_match(@completion)&quot;</dt> 
<dd>Returns the longest match among the completions followed by the completions itself. Used for completion functions.</dd>
</dl> <h2>DEVELOPMENT</h2>
<p>FIXME minimum subroutines new mode-class</p>
<p>FIXME how to set up a keymap</p>
<p>FIXME how to add a keymap/mode</p> <h2>NOTES</h2>
<p>With most modern keymappings the combination of the meta key (alt) with a letter is identical with an escape character followed by that letter.</p>
<p>Some functioality may in time be moved to the ::Base package.</p> <h2>TODO</h2>
<p>UTF8 support, or general charset support, would be nice but at the moment I lack the means to test these things. If anyone has ideas or suggestions about this please contact me.</p> <h2>BUGS</h2>
<p>Line wrap doesn't always displays the last character on the line right, no functional bug though.</p>
<p>If the buffer size exceeds the screen size some bugs appear in the rendering.</p>
<p>Please mail the author if you find any other bugs.</p> <h2>AUTHOR</h2>
<p>Jaap Karssenberg || Pardus [Larus] &lt;pardus@cpan.org&gt;</p>
<p>Copyright (c) 2004 Jaap G Karssenberg. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Term::ReadLine::Zoid::ViCommand, Term::ReadLine::Zoid::MultiLine, Term::ReadLine::Zoid::ISearch, Term::ReadLine::Zoid::FileBrowse, Term::ReadLine::Zoid::Base, Term::ReadLine, Env::PS1, Zoidberg</p>
