---
title: "POE::Wheel::ReadLine(3)"
name: "poe-wheel-readline"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-wheel-readline/"
description: "POE::Wheel::ReadLine – non-blocking Term::ReadLine for POE"
---

<p>POE::Wheel::ReadLine – non-blocking Term::ReadLine for POE</p> <h2>SYNOPSIS</h2>
<pre><code>  #!perl
  use warnings;
  use strict;
  use POE qw(Wheel::ReadLine);
  POE::Session-&gt;create(
    inline_states=&gt; {
      _start =&gt; \&amp;setup_console,
      got_user_input =&gt; \&amp;handle_user_input,
    }
  );
  POE::Kernel-&gt;run();
  exit;
  sub handle_user_input {
    my ($input, $exception) = @_[ARG0, ARG1];
    my $console = $_[HEAP]{console};
    unless (defined $input) {
      $console-&gt;put("$exception caught.  B'bye!");
      $_[KERNEL]-&gt;signal($_[KERNEL], "UIDESTROY");
      $console-&gt;write_history("./test_history");
      return;
    }
    $console-&gt;put("  You entered: $input");
    $console-&gt;addhistory($input);
    $console-&gt;get("Go: ");
  }
  sub setup_console {
    $_[HEAP]{console} = POE::Wheel::ReadLine-&gt;new(
      InputEvent =&gt; 'got_user_input'
    );
    $_[HEAP]{console}-&gt;read_history("./test_history");
    $_[HEAP]{console}-&gt;clear();
    $_[HEAP]{console}-&gt;put(
      "Enter some text.",
      "Ctrl+C or Ctrl+D exits."
    );
    $_[HEAP]{console}-&gt;get("Go: ");
  }</code></pre><h2>DESCRIPTION</h2>
<p>POE::Wheel::ReadLine is a non-blocking form of Term::ReadLine that's compatible with POE. It uses Term::Cap to interact with the terminal display and Term::ReadKey to interact with the keyboard.</p>
<p>POE::Wheel::ReadLine handles almost all common input editing keys. It provides an input history list. It has both vi and emacs modes. It supports incremental input search. It's fully customizable, and it's compatible with standard <b><a href="/docs/linux/man/3-readline/">readline</a></b>(3) implementations such as Term::ReadLine::Gnu.</p>
<p>POE::Wheel::ReadLine is configured by placing commands in an &quot;inputrc&quot; initialization file. The file's name is taken from the &quot;INPUTRC&quot; environment variable, or ~/.inputrc by default. POE::Wheel::ReadLine will read the inputrc file and configure itself according to the commands and variables therein. See <b><a href="/docs/linux/man/3-readline/">readline</a></b>(3) for details about inputrc files.</p>
<p>The default editing mode will be emacs-style, although this can be configured by setting the 'editing-mode' variable within an inputrc file. If all else fails, POE::Wheel::ReadLine will determine the user's favorite editor by examining the EDITOR environment variable.</p> <h2>PUBLIC METHODS</h2> <h3>Constructor</h3>
<p>Most of POE::Wheel::ReadLine's interaction is through its constructor, <b>new()</b>.</p>
<p><i>new</i></p>
<p><b>new()</b> creates and returns a new POE::Wheel::ReadLine object. Be sure to instantiate only one, as multiple console readers would conflict.</p>
<p>InputEvent</p>
<p>&quot;InputEvent&quot; names the event that will indicate a new line of console input. See &quot;PUBLIC EVENTS&quot; for more details.</p>
<p>PutMode</p>
<p>&quot;PutMode&quot; controls how output is displayed when <b>put()</b> is called during user input.</p>
<p>When set to &quot;immediate&quot;, <b>put()</b> pre-empts the user immediately. The input prompt and user's input to date are redisplayed after <b>put()</b> is done.</p>
<p>The &quot;after&quot; &quot;PutMode&quot; tells <b>put()</b> to wait until after the user enters or cancels her input.</p>
<p>Finally, &quot;idle&quot; will allow <b>put()</b> to pre-empt user input if the user stops typing for &quot;IdleTime&quot; seconds. This mode behaves like &quot;after&quot; if the user can't stop typing long enough. This is POE::Wheel::ReadLine's default mode.</p>
<p>IdleTime</p>
<p>&quot;IdleTime&quot; tells POE::Wheel::ReadLine how long the keyboard must be idle before put() becomes immediate or buffered text is flushed to the display. It is only meaningful when &quot;PutMode&quot; is &quot;idle&quot;. &quot;IdleTime&quot; defaults to 2 seconds.</p>
<p>AppName</p>
<p>&quot;AppName&quot; registers an application name which is used to retrieve application-specific key bindings from the inputrc file. The default &quot;AppName&quot; is &quot;poe-readline&quot;.</p>

<pre>  # If using POE::Wheel::ReadLine, set
  # the key mapping to emacs mode and
  # trigger debugging output on a certain
  # key sequence.
  $if poe-readline
  set keymap emacs
  Control-xP: poe-wheel-debug
  $endif
</pre> <h3>History List Management</h3>
<p>POE::Wheel::ReadLine supports an input history, with searching.</p>
<p><i>add_history</i></p>
<p><b>add_history()</b> accepts a list of lines to add to the input history. Generally it's called with a single line: the last line of input received from the terminal. The &quot;SYNOPSIS&quot; shows <b>add_history()</b> in action.</p>
<p><i>get_history</i></p>
<p><b>get_history()</b> returns a list containing POE::Wheel::ReadLine's current input history. It may not contain everything entered into the wheel</p>
<p><i>write_history</i></p>
<p><b>write_history()</b> writes the current input history to a file. It accepts one optional parameter: the name of the file where the input history will be written. <b>write_history()</b> will write to ~/.history if no file name is specified.</p>
<p>Returns true on success, or false if not.</p>
<p>The &quot;SYNOPSIS&quot; shows an example of <b>write_history()</b> and the corresponding <b>read_history()</b>.</p>
<p><i>read_history</i></p>
<p>read_history(FILENAME, START, END) reads a previously saved input history from a named file, or from ~/.history if no file name is specified. It may also read a subset of the history file if it's given optional START and END parameters. The file will be read from the beginning if START is omitted or zero. It will be read to the end if END is omitted or earlier than START.</p>
<p>Returns true on success, or false if not.</p>
<p>The &quot;SYNOPSIS&quot; shows an example of <b>read_history()</b> and the corresponding <b>write_history()</b>.</p>
<p>Read the first ten history lines:</p>

<pre>  $_[HEAP]{console}-&gt;read_history(&quot;filename&quot;, 0, 9);
</pre>
<p><i>history_truncate_file</i></p>
<p><b>history_truncate_file()</b> truncates a history file to a certain number of lines. It accepts two parameters: the name of the file to truncate, and the maximum number of history lines to leave in the file. The history file will be cleared entirely if the line count is zero or omitted.</p>
<p>The file to be truncated defaults to ~/.history. So calling <b>history_truncate_file()</b> with no parameters clears ~/.history.</p>
<p>Returns true on success, or false if not.</p>
<p>Note that <b>history_trucate_file()</b> removes the earliest lines from the file. The later lines remain intact since they were the ones most recently entered.</p>
<p>Keep ~/.history down to a manageable 100 lines:</p>

<pre>  $_[HEAP]{console}-&gt;history_truncate_file(undef, 100);
</pre> <h3>Key Binding Methods</h3>
<p><i>bind_key</i></p>
<p>bind_key(KEYSTROKE, FUNCTION) binds a FUNCTION to a named KEYSTROKE sequence. The keystroke sequence can be in any of the forms defined within <b><a href="/docs/linux/man/3-readline/">readline</a></b>(3). The function should either be a pre-defined name, such as &quot;self-insert&quot; or a function reference. The binding is made in the current keymap. Use the <b>rl_set_keymap()</b> method to change keymaps, if desired.</p>
<p><i>add_defun NAME FN</i></p>
<p>add_defun(NAME, FUNCTION) defines a new global FUNCTION, giving it a specific NAME. The function may then be bound to keystrokes by that NAME.</p> <h3>Console I/O Methods</h3>
<p><i>clear</i></p>
<p>Clears the terminal.</p>
<p><i>terminal_size</i></p>
<p>Returns what POE::Wheel::ReadLine thinks are the current dimensions of the terminal. Returns a list of two values: the number of columns and number of rows, respectively.</p>

<pre>  sub some_event_handler {
    my ($columns, $rows) = $_[HEAP]{console}-&gt;terminal_size;
    $_[HEAP]{console}-&gt;put(
      &quot;Terminal columns: $columns&quot;,
      &quot;Terminal rows: $rows&quot;,
    );
  }
</pre>
<p><i>get</i></p>
<p><b>get()</b> causes POE::Wheel::ReadLine to display a prompt and then wait for input. Input is not noticed unless <b>get()</b> has enabled the wheel's internal I/O watcher.</p>
<p>After <b>get()</b> is called, the next line of input or exception on the console will trigger an &quot;InputEvent&quot; with the appropriate parameters. POE::Wheel::ReadLine will then enter an inactive state until <b>get()</b> is called again.</p>
<p>Calls to <b>get()</b> without an argument will preserve the current prompt. Calling <b>get()</b> with an argument before a whole line of input is received will change the prompt on the fly.</p>
<p>See the &quot;SYNOPSIS&quot; for sample usage.</p>
<p><i>put</i></p>
<p><b>put()</b> accepts a list of lines to put on the terminal. POE::Wheel::ReadLine is line-based. See POE::Wheel::Curses for more funky display options.</p>
<p>Please do not use <b>print()</b> with POE::Wheel::ReadLine. <b>print()</b> invariably gets the newline wrong, leaving an application's output to stairstep down the terminal. Also, <b>put()</b> understands when a user is entering text, and &quot;PutMode&quot; may be used to avoid interrupting the user.</p> <h3>ReadLine Option Methods</h3>
<p><i>attribs</i></p>
<p><b>attribs()</b> returns a reference to a hash of readline options. The returned hash may be used to query or modify POE::Wheel::ReadLine's behavior.</p>
<p><i>option</i></p>
<p>option(NAME) returns a specific member of the hash returned by <b>attribs()</b>. It's a more convenient way to query POE::Wheel::ReadLine options.</p> <h2>PUBLIC EVENTS</h2>
<p>POE::Wheel::ReadLine emits only a single event.</p> <h3>InputEvent</h3>
<p>&quot;InputEvent&quot; names the event that will be emitted upon any kind of complete terminal input. Every &quot;InputEvent&quot; handler receives three parameters:</p>
<p>$_[ARG0] contains a line of input. It may be an empty string if the user entered an empty line. An undefined $_[ARG0] indicates some exception such as end-of-input or the fact that the user canceled their input or pressed C-c (^C).</p>
<p>$_[ARG1] describes an exception, if one occurred. It may contain one of the following strings:</p>
<dl> 
<dt>cancel</dt> 
<dd>The &quot;cancel&quot; exception indicates when a user has canceled a line of input. It's sent when the user triggers the &quot;abort&quot; function, which is bound to C-g (^G) by default.</dd> 
<dt>eot</dt> 
<dd>&quot;eot&quot; is the ASCII code for &quot;end of tape&quot;. It's emitted when the user requests that the terminal be closed. By default, it's triggered when the user presses C-d (^D) on an empty line.</dd> 
<dt>interrupt</dt> 
<dd>&quot;interrupt&quot; is sent as a result of the user pressing C-c (^C) or otherwise triggering the &quot;interrupt&quot; function.</dd>
</dl>
<p>Finally, $_[ARG2] contains the ID for the POE::Wheel::ReadLine object that sent the &quot;InputEvent&quot;.</p> <h2>CUSTOM BINDINGS</h2>
<p>POE::Wheel::ReadLine allows custom functions to be bound to keystrokes. The function must be made visible to the wheel before it can be bound. To register a function, use POE::Wheel::ReadLine's <b>add_defun()</b> method:</p>

<pre>  POE::Wheel::ReadLine-&gt;add_defun('reverse-line', \&amp;reverse_line);
</pre>
<p>When adding a new defun, an optional third parameter may be provided which is a key sequence to bind to. This should be in the same format as that understood by the inputrc parsing.</p>
<p>Bound functions receive three parameters: A reference to the wheel object itself, the key sequence that triggered the function (in printable form), and the raw key sequence. The bound function is expected to dig into the POE::Wheel::ReadLine data members to do its work and display the new line contents itself.</p>
<p>This is less than ideal, and it may change in the future.</p> <h2>CUSTOM COMPLETION</h2>
<p>An application may modify POE::Wheel::ReadLine's &quot;completion_function&quot; in order to customize how input should be completed. The new completion function must accept three scalar parameters: the word being completed, the entire input text, and the position within the input text of the word being completed.</p>
<p>The completion function should return a list of possible matches. For example:</p>

<pre>  my $attribs = $wheel-&gt;attribs();
  $attribs-&gt;{completion_function} = sub {
    my ($text, $line, $start) = @_;
    return qw(a list of candidates to complete);
  }
</pre>
<p>This is the only form of completion currently supported.</p> <h2>IMPLEMENTATION DIFFERENCES</h2>
<p>Although POE::Wheel::ReadLine is modeled after the <b><a href="/docs/linux/man/3-readline/">readline</a></b>(3) library, there are some areas which have not been implemented. The only option settings which have effect in this implementation are: bell-style, editing-mode, isearch-terminators, comment-begin, print-completions-horizontally, show-all-if-ambiguous and completion_function.</p>
<p>The function 'tab-insert' is not implemented, nor are tabs displayed properly.</p> <h2>SEE ALSO</h2>
<p>POE::Wheel describes the basic operations of all wheels in more depth. You need to know this.</p>
<p><b><a href="/docs/linux/man/3-readline/">readline</a></b>(3), Term::Cap, Term::ReadKey.</p>
<p>The SEE ALSO section in POE contains a table of contents covering the entire POE distribution.</p>
<p>Term::Visual is an alternative to POE::Wheel::ReadLine. It provides scrollback and a status bar in addition to editable user input. Term::Visual supports POE despite the lack of &quot;POE&quot; in its name.</p> <h2>BUGS</h2>
<p>POE::Wheel::ReadLine has some known issues:</p> <h3>Perl 5.8.0 is Broken</h3>
<p>Non-blocking input with Term::ReadKey does not work with Perl 5.8.0, especially on Linux systems for some reason. Upgrading Perl will fix things. If you can't upgrade Perl, consider alternative input methods, such as Term::Visual.</p>
<p>&lt;http://rt.cpan.org/Ticket/Display.html?id=4524&gt; and related tickets explain the issue in detail. If you suspect your system is one where Term::ReadKey fails, you can run this test program to be sure.</p>

<pre>  #!/usr/bin/perl
  use Term::ReadKey;
  print &quot;Press 'q' to quit this test.\n&quot;;
  ReadMode 5; # Turns off controls keys
  while (1) {
    while (not defined ($key = ReadKey(-1))) {
      print &quot;Didn't get a key.  Sleeping 1 second.\015\012&quot;;
      sleep (1);
    }
    print &quot;Got key: $key\015\012&quot;;
    ($key eq 'q') and last;
  }
  ReadMode 0; # Reset tty mode before exiting
  exit;
</pre> <h3>Non-Optimal Code</h3>
<p>Dissociating the input and display cursors introduced a lot of code. Much of this code was thrown in hastily, and things can probably be done with less work.</p> <h3>Unimplemented Features</h3>
<p>Input editing is not kept on one line. If it wraps, and a terminal cannot wrap back through a line division, the cursor will become lost.</p>
<p>Unicode support. I feel real bad about throwing away native representation of all the 8th-bit-set characters. I also have no idea how to do this, and I don't have a system to test this. Patches are very much welcome.</p> <h2>GOTCHAS / FAQ</h2> <h3>Lost Prompts</h3>
<p>Q: Why do I lose my prompt every time I send output to the screen?</p>
<p>A: You probably are using print or printf to write screen output. ReadLine doesn't track STDOUT itself, so it doesn't know when to refresh the prompt after you do this. Use ReadLine's <b>put()</b> method to write lines to the console.</p> <h3>Edit Keystrokes Display as ^C</h3>
<p>Q: None of the editing keystrokes work. Ctrl-C displays &quot;^c&quot; rather than generating an interrupt. The arrow keys don't scroll through my input history. It's generally a bad experience.</p>
<p>A: You're probably a vi/vim user. In the absence of a ~/.inputrc file, POE::Wheel::ReadLine checks your EDITOR environment variable for clues about your editing preference. If it sees /vi/ in there, it starts in vi mode. You can override this by creating a ~/.inputrc file containing the line &quot;set editing-mode emacs&quot;, or adding that line to your existing ~/.inputrc. While you're in there, you should totally get acquainted with all the other cool stuff you can do with .inputrc files.</p> <h3>Lack of Windows Support</h3>
<p>Q: Why doesn't POE::Wheel::ReadLine work on Windows? Term::ReadLine does.</p>
<p>A: POE::Wheel::ReadLine requires <b>select()</b>, because that's what POE uses by default to detect keystrokes without blocking. About half the flavors of Perl on Windows implement <b>select()</b> in terms of the same function in the WinSock library, which limits <b>select()</b> to working only with sockets. Your console isn't a socket, so <b>select()</b> doesn't work with your version of Perl on Windows.</p>
<p>Really good workarounds are possible but don't exist as of this writing. They involve writing a special POE::Loop for Windows that either uses a Win32-specific module for better multiplexing, that polls for input, or that uses blocking I/O watchers in separate threads.</p> <h3>Cygwin Support</h3>
<p>Q: Why does POE::Wheel::ReadLine complain about my &quot;dumb&quot; terminal?</p>
<p>A: Do you have Strawberry Perl installed? Due to the way it works, on installation it sets a global environment variable in MSWin32 for TERM=dumb. ( it may be fixed in a future version, but it's here to stay for now, ha! ) In this case, logging into the Cygwin shell via the cygwin.bat launcher results in a nonfunctional readline.</p>
<p>Normally, Cygwin will set TERM=cygwin in the launcher. However, if the TERM was already set it will not alter the value. Hence, the &quot;bug&quot; appears! What you can do is to hack the cygwin.bat file to add this line:</p>

<pre>  SET TERM=cygwin
</pre>
<p>Other users reported that you can have better results by editing the ~/.bash_profile file to set TERM=cygwin because on a Cygwin upgrade it overwrites the cygwin.bat file.</p>
<p>Alternatively, you could install different terminals like &quot;xterm&quot; or &quot;rxvt&quot; as shown here: &lt;http://c2.com/cgi/wiki?BetterCygwinTerminal&gt;. Please let us know if you encounter problems using any terminal other than &quot;dumb&quot;.</p>
<p>If you feel brave, you can peruse the RT ticket at &lt;http://rt.cpan.org/Ticket/Display.html?id=55365&gt; for more information on this problem.</p> <h2>AUTHORS &amp; COPYRIGHTS</h2>
<p>POE::Wheel::ReadLine was originally written by Rocco Caputo.</p>
<p>Nick Williams virtually rewrote it to support a larger subset of GNU readline.</p>
<p>Please see POE for more information about other authors and contributors.</p>
