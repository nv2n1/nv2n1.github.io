---
title: "Term::Clui(3)"
name: "term-clui"
section: "3"
letter: "t"
url: "/docs/linux/man/3-term-clui/"
description: "Term::Clui.pm – Perl module offering a Command-Line User Interface"
---

<p>Term::Clui.pm – Perl module offering a Command-Line User Interface</p> <h2>SYNOPSIS</h2>
<pre><code> use Term::Clui;
 $chosen = choose("A Title", @a_list);  # single choice
 @chosen = choose("A Title", @a_list);  # multiple choice
 # multi-line question-texts are possible...
 $x = choose("Which ?\n(Mouse, or Arrow-keys and Return)", @w);
 $x = choose("Which ?\n".help_text(), @w);
 if (confirm($text)) { do_something(); };
 $answer = ask($question);
 $answer = ask($question,$suggestion);
 $password = ask_password("Enter password:");
 $filename = ask_filename("Which file ?");  # with Tab-completion
 $newtext = edit($title, $oldtext);
 edit($filename);
 view($title, $text)  # if $title is not a filename
 view($textfile)  # if $textfile _is_ a filename
 edit(choose("Edit which file ?", grep(-T, readdir D)));</code></pre><h2>DESCRIPTION</h2>
<p>Term::Clui offers a high-level user interface to give the user of command-line applications a consistent &quot;look and feel&quot;. Its metaphor for the computer is as a human-like conversation-partner, and as each question/response is completed it is summarised onto one line, and remains on screen, so that the history of the session gradually accumulates on the screen and is available for review, or for cut/paste. This user interface can therefore be intermixed with standard applications which write to STDOUT or STDERR, such as <i>make</i>, <i>pgp</i>, <i>rcs</i> etc.</p>
<p>For the user, <b><i>choose()</i></b><i></i> uses either (since 1.50) the mouse; or arrow keys (or hjkl) and Return; also <b>q</b> to quit, and SpaceBar or Button3 to highlight multiple choices. <i></i><b><i>confirm()</i></b><i></i> expects y, Y, n or N. In general, ctrl-L redraws the (currently active bit of the) screen. <i></i><b><i>edit()</i></b><i></i> and <i></i><b><i>view()</i></b><i></i> use the default EDITOR and PAGER if possible.</p>
<p>It's fast, simple, and has few external dependencies. It doesn't use <i>curses</i> (which is a whole-of-screen interface); it uses a small subset of vt100 sequences (up down left right normal and reverse) which are very portable, and also (since 1.50) the <i>SET_ANY_EVENT_MOUSE</i> and <i>kmous</i> (terminfo) sequences, which are supported by all <i>xterm</i>, <i>rxvt</i>, <i>konsole</i>, <i>screen</i>, <i>linux</i>, <i>gnome</i> and <i>putty</i> terminals.</p>
<p>There is an associated file selector, Term::Clui::FileSelect</p>
<p>Since version 1.60, a speaking interface is provided for the visually-impaired user; it employs <i>eflite</i> or <i>espeak</i>. Speech is turned on if the <i>CLUI_SPEAK</i> environment variable is set to any non-empty string. Since version 1.62, if <i>speakup</i> is running, it is silenced while Term::Clui runs, and then restored. Because Term::Clui's metaphor for the computer is a human-like conversation-partner, this works very naturally. The application needs no modification.</p>
<p>There is an equivalent Python3 module, with (as far as possible) the same calling interface, at http://cpansearch.perl.org/src/PJB/Term-Clui-1.71/py/TermClui.py</p>
<p>This is Term::Clui.pm version 1.71</p> <h2>WINDOW-SIZE</h2>
<p>Term::Clui attempts to handle the WINCH signal. If the window size is changed, then as soon as the user enters the next keystroke (such as ctrl-L) the current question/response will be redisplayed to fit the new size.</p>
<p>The first line of the question, the one which will remain on-screen, is not re-formatted, but is left to be dealt with by the width of the window. Subsequent lines are split into blank-separated words which are filled into the available width; lines beginning with white-space are treated as the beginning of a new indented paragraph, individual words which will not fit onto one line are truncated, and successive blank lines are collapsed into one. If the question will not fit within the available rows, it is truncated.</p>
<p>If the available choice items in a <b><i>choose()</i></b><i></i> overflow the screen, the user is asked to enter &quot;clue&quot; letters, and as soon as the items matching them will fit onto the screen they are displayed as a choice.</p> <h2>SUBROUTINES</h2>
<dl> 
<dt><i>ask</i>( $question ); OR <i>ask</i>( $question, $default );</dt> 
<dd>Asks the user the question and returns a string answer, with no newline character at the end. If the optional second argument is present, it is offered to the user as a default. If the <i>$question</i><i></i> is multi-line, the entry-field is at the top to the right of the first line, and the subsequent lines are formatted within the screen width and displayed beneath, as with <i>choose</i>. <p>For the user, left and right arrow keys move backward and forward through the string, delete and backspace erase the previous character, ctrl-A moves to the beginning, ctrl-E to the end, and ctrl-D or ctrl-X clear the current string.</p> </dd> 
<dt><i>ask_password</i>( $question );</dt> 
<dd>Does the same with no echo, as used for password entry.</dd> 
<dt><i>ask_filename</i>( $question );</dt> 
<dd>Uses <i>Term::ReadLine::Gnu</i> to provide filename-completion with the <i>Tab</i> key, but also displays multi-line questions in the same way as <i>ask</i> and <i>choose</i> do. This function was introduced in version 1.65.</dd> 
<dt><i>choose</i>( $question, @list );</dt> 
<dd>Displays the question, and formats the list items onto the lines beneath it. <p>If <i>choose</i> is called in a scalar context, the user can choose an item using arrow keys (or hjkl) and Return, or cancel the choice with a &quot;q&quot;. <i>choose</i> then returns the chosen item, or <i>undefined</i> if the choice was cancelled.</p> <p>If <i>choose</i> is called in an array context, the user can also mark an item with the SpaceBar. <i>choose</i> then returns the list of marked items, (including the item highlit when Return was pressed), or an empty array if the choice was cancelled.</p> <p>A DBM database is maintained of the question and its chosen response. The next time the user is offered a choice with the same question, if that response is still in the list it is highlighted as the default; otherwise the first item is highlighted. Different parts of the code, or different applications using <i>Term::Clui.pm</i> can therefore exchange defaults simply by using the same question words, such as &quot;Which printer ?&quot;. Multiple choices are not remembered, as the danger exists that the user might fail to notice some of the highlit items (for example, all the items might not fit onto one screen).</p> <p>The database <i>~/.clui_dir/choices</i> or <i>$ENV</i><i>{CLUI_DIR}/choices</i> is available to be read or written if lower-level manipulation is needed, and the <i>EXPORT_OK</i> routines <i>get_default</i>($question) and <i>set_default</i>($question, $choice) should be used for this purpose, as they handle DBM's problem with concurrent accesses. The whole default database mechanism can be disabled by <i>CLUI_DIR=OFF</i> if you really want to :-(</p> <p>If the items won't fit on the screen, the user is asked to enter a substring as a clue. As soon as the matching items will fit, they are displayed to be chosen as normal. If the user pressed &quot;q&quot; at this choice, they are asked if they wish to change their substring clue; if they reply &quot;n&quot; to this, choose quits and returns <i>undefined</i>.</p> <p>If the $question is multi-line, The first line is put at the top as usual with the choices arranged beneath it; the subsequent lines are formatted within the screen width and displayed at the bottom. After the choice is made all but the first line is erased, and the first line remains on-screen with the choice appended after it. You should therefore try to arrange multi-line questions so that the first line is the question in short form, and subsequent lines are explanation and elaboration.</p> </dd> 
<dt><i>confirm</i>( $question );</dt> 
<dd>Asks the question, takes &quot;y&quot;, &quot;n&quot;, &quot;Y&quot; or &quot;N&quot; as a response. If the $question is multi-line, after the response, all but the first line is erased, and the first line remains on-screen with <i>Yes</i> or <i>No</i> appended after it; you should therefore try to arrange multi-line questions so that the first line is the question in short form, and subsequent lines are explanation and elaboration. Returns true or false.</dd> 
<dt><i>edit</i>( $title, $text ); OR <i>edit</i>( $filename );</dt> 
<dd>Uses the environment variable EDITOR ( or <i>vi</i> :-) Uses RCS if directory RCS/ exists</dd> 
<dt><i>sorry</i>( $message );</dt> 
<dd>Similar to <i>warn &quot;Sorry, </i><i>$message</i><i>\n&quot;;</i></dd> 
<dt><i>inform</i>( $message );</dt> 
<dd>Similar to <i>warn &quot;$message\n&quot;;</i> except that it doesn't add the newline at the end if there already is one, and it uses <i>/dev/tty</i> rather than <i>STDERR</i> if it can.</dd> 
<dt><i>view</i>( $title, $text ); OR <i>view</i>( $filename );</dt> 
<dd>If the <i>$text</i><i></i> is longer than a screenful, uses the environment variable PAGER ( or <i>less</i> ) to display it. If it is one or two lines it just omits the title and displays it. Otherwise it uses a simple built-in routine which expects either &quot;q&quot; or <i>Return</i> from the user; if the user presses <i>Return</i> the displayed text remains on the screen and the dialogue continues after it, if the user presses &quot;q&quot; the text is erased. <p>If there is only one argument and it's a filename, then the user's PAGER displays it, except (since 1.65) if it's a <i>.doc</i> file, when either <i>wvText</i>, <i>antiword</i> or <i>catdoc</i> is used to extract its contents first.</p> </dd> 
<dt><i>help_text</i>( $mode );</dt> 
<dd>This returns a short help message for the user. If <i>mode</i> is &quot;ask&quot; then the text describes the keys the user has available when responding to an <i>&amp;ask</i> question; If <i>mode</i> is &quot;multi&quot; then the text describes the keys and mouse actions the user has available when responding to a multiple-choice <i>&amp;choose</i> question; otherwise, the text describes the keys and mouse actions the user has available when responding to a single-choice <i>&amp;choose</i>.</dd>
</dl> <h2>EXPORT_OK SUBROUTINES</h2>
<p>The following routines are not exported by default, but are exported under the <i>ALL</i> tag, so if you need them you should:</p>

<pre> import Term::Clui qw(:ALL);
</pre>
<dl> 
<dt><i>beep</i>()</dt> 
<dd>Beeps.</dd> 
<dt><i>timestamp</i>()</dt> 
<dd>Returns a sortable timestamp string in &quot;YYYYMMDD hhmmss&quot; form.</dd> 
<dt><i>get_default</i>( $question )</dt> 
<dd>Consults the database <i>~/.clui_dir/choices</i> or <i>$ENV</i><i>{CLUI_DIR}/choices</i> and returns the choice that the user made the last time this question was asked. This is better than opening the database directly as it handles DBM's problem with concurrent accesses.</dd> 
<dt><i>set_default</i>( $question, $new_default )</dt> 
<dd>Opens the database <i>~/.clui_dir/choices</i> or <i>$ENV</i><i>{CLUI_DIR}/choices</i> and sets the default response which will be offered to the user made the next time this question is asked. This is better than opening the database directly as it handles DBM's problem with concurrent accesses.</dd>
</dl> <h2>DEPENDENCIES</h2>
<p>It requires Exporter, which is core Perl. It uses Term::ReadKey if it's available; and uses Term::Size if it's available; if not, it tries <i>tput</i> before guessing 80x24.</p> <h2>ENVIRONMENT</h2>
<p>The environment variable <i>CLUI_DIR</i> can be used (by programmer or user) to override <i>~/.clui_dir</i> as the directory in which <b><i>choose()</i></b><i></i> keeps its database of previous choices. The whole default database mechanism can be disabled by <i>CLUI_DIR = OFF</i> if you really want to :-(</p>
<p>If either the LANG or the LC_TYPE environment variables contain the string <i>utf8</i> or <i>utf-8</i> (case insensitive), then <b><i>choose()</i></b><i></i> and <i></i><b><i>inform()</i></b><i></i> open <i>/dev/tty</i> with a <i>utf8</i> encoding.</p>
<p>If the environment variable <i>CLUI_SPEAK</i> is set or if <i>EDITOR</i> is set to <i>emacspeak</i>, and if <i>flite</i> is installed, then <i>Term::Clui</i> will use <i>flite</i> to speak its questions and choices out loud.</p>
<p>If the environment variable <i>CLUI_MOUSE</i> is set to <i>OFF</i> then <b><i>choose()</i></b><i></i> will not interpret mouse-clicks as making a choice. The advantage of this is that the mouse can then be used to highlight and paste text from this window as usual.</p>
<p><i>Term::Clui</i> also consults the environment variables HOME, LOGDIR, EDITOR and PAGER, if they are set.</p> <h2>EXAMPLES</h2>
<p>These scripts using Term::Clui and Term::Clui::FileSelect are to be found in the <i>examples</i> subdirectory of the build directory.</p>
<dl> 
<dt><i>linux_admin</i></dt> 
<dd>I use this script a lot at work, for routine system administration of linux boxes, particularly Fedora and Debian. It includes crontab, chkconfig, update-rc.d, visudo, vipw, starting and stopping daemons, reconfiguring squid samba or apache, editing sysconfig or running any of the system-config-* utilities, and much else.</dd> 
<dt><i>audio_stuff</i></dt> 
<dd>This script offers an arrow-key-and-return interface integrating aplaymidi, cdrecord, cdda2wav, icedax, lame, mkisofs, muscript, normalize, normalize-audio, mpg123, sndfile-play, timidity, wodim and so on, allowing audio files to be ripped, burned, played, or converted between Muscript, MIDI, WAV and MP3 formats.</dd> 
<dt><i>login_shell</i></dt> 
<dd>This script offers the naive user arrow-key-and-return access to a text-based browser, a mail client, a news client, ssh and ftp and various other stuff.</dd> 
<dt><i>test_script</i></dt> 
<dd>This is the test script, as used during development.</dd> 
<dt><i>choose</i></dt> 
<dd>This is a script which wraps Term::Clui::choose for use at the shell-script level. It can either choose between command-line arguments, or, with the <b>-f</b> (filter) option, between lines of STDIN, like grep. A <b>-m</b> (multiple) option allows multiple-choice. This can be a very useful script, and you may want to copy it into <i>/usr/local/bin/</i> or elsewhere in your PATH.</dd>
</dl> <h2>AUTHOR</h2>
<p>Original author:</p>
<p>Peter J Billam www.pjb.com.au/comp/contact.html</p>
<p>Current maintainer:</p>
<p>Graham Ollis</p>
<p>Contributors:</p>
<p>Peter Scott</p> <h2>CREDITS</h2>
<p>Based on some old perl 4 libraries, <i>ask.pl</i>, <i>choose.pl</i>, <i>confirm.pl</i>, <i>edit.pl</i>, <i>sorry.pl</i>, <i>inform.pl</i> and <i>view.pl</i>, which were in turn based on some even older curses-based programs in <i>C</i>.</p> <h2>SEE ALSO</h2>
<pre> Term::Clui::FileSelect
 Term::ReadKey
 Term::Size
 http://www.pjb.com.au/
 http://invisible-island.net/xterm/ctlseqs/ctlseqs.html
 http://search.cpan.org/~pjb
 festival(1)
 eflite(1)
 espeak(1)
 espeakup(1)
 edbrowse(1)
 emacspeak(1)
 perl(1)
</pre>
<p>There is an equivalent Python3 module, with (as far as possible) the same calling interface, at https://fastapi.metacpan.org/source/PJB/Term-Clui-1.71/py/TermClui.py</p>
