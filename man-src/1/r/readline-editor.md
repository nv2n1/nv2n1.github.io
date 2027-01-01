---
title: "readline-editor(1)"
name: "readline-editor"
section: "1"
letter: "r"
url: "/docs/linux/man/1-readline-editor/"
description: "rlwrap – readline wrapper"
---

<p>rlwrap – readline wrapper</p>

 <h2>SYNOPSIS</h2>
<pre><code>rlwrap [rlwrap-options] command ...</code></pre><h2>DESCRIPTION</h2>
<p><b>rlwrap</b> runs the specified <i>command</i>, intercepting user input in order to provide <b>readline</b>'s line editing, persistent history and completion.</p>
<p><b>rlwrap</b> tries (and <i>almost</i> succeeds) to be completely transparent - you (or your shell) shouldn't notice any difference between <b>command</b> and <b>rlwrap</b> <b>command</b> - except the added readline functionality, of course. This should even hold true when you are re-directing, piping and sending signals from and to <i>command</i>, and when <i>command</i> manipulates its terminal settings, working directory or (with the <b>-U</b> option) command line.</p>
<p>There are many options to add (programmable) completion, handle multi-line input, colour and re-write prompts. If you don't need them (and you probably don't), you can skip the rest of this manpage, although some of those options could make your command line quite a bit more comfortable...</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a[<i>password_prompt</i>], --always-readline[=<i>password_prompt</i>]</b></dt> 
<dd>Always remain in &quot;readline mode&quot; (see below), regardless of <i>command</i>'s terminal settings. If <b>rlwrap</b> &quot;does nothing&quot; this is the option to use, as <i>command</i> is apparently already doing its own line editing. <b>NB</b>: With this option, rlwrap will echo (and save) passwords, unless you give <i>command</i>'s password prompt as an argument. <p>The argument is optional; if given, it has to directly follow a short option without an intervening space (<b>-aPassword:</b>) and a long option with an equals sign (<b>--always-readline=Password:</b>).</p> <p>The <b>-N</b> (<b>--no-children</b>) option can be used to avoid wrapping pagers and editors called from <i>command</i>; this should make them much more usable</p>  </dd> 
<dt><b>-A[<i>!</i>], --ansi-colour-aware[=<i>!</i>]</b></dt> 
<dd>Prompts that use colour, or use other CSI codes to e.g. set window titles or enable bracketed-paste will confuse rlwrap, especially at the end of long input lines. This option will usually (but by no means always) make rlwrap better behaved in such cases. <p>Giving '!' as an argument will make <b>rlwrap</b> remove all color codes from the prompt.</p> <p>The argument is optional; if given, it has to directly follow a short option without an intervening space (<b>-A!</b>) and a long option with an equals sign (<b>--ansi-colour-aware=!</b>).</p>  </dd> 
<dt><b>-b, --break-chars <i>list_of_characters</i></b></dt> 
<dd>Consider the specified characters word-breaking (whitespace is always word-breaking). This determines what is considered a &quot;word&quot;, both when completing and when building a completion word list from files specified by <b>-f</b> options following (not preceding!) it. Default list (){}[],'+-=&amp;^%$#@&quot;;|\ Unless -c is specified, / and . (period) are included in the default list.  </dd> 
<dt><b>-c, --complete-filenames</b></dt> 
<dd>Complete filenames (filename completion is always case-sensitive, even with the -i option). On Linux, OS X, FreeBSD and Solaris <b>rlwrap</b> will keep track of <i>command</i>'s working directory, so that relative filenames will be completed as one would expect.  </dd> 
<dt><b>-C, --command-name <i>command_name|N</i></b></dt> 
<dd>Use <i>command_name</i> instead of <i>command</i> to determine the names of history and completion files, and to initialise readline (as specified in ~/.inputrc). A numeric argument N &gt; 0 means: use the Nth argument counting backwards from the end of the argument list  </dd> 
<dt><b>-D, --history-no-dupes <i>n</i></b></dt> 
<dd>How aggressively to weed out duplicate entries from the input history. If <i>n</i> = <b>0</b>, all inputs are kept in the history list, if <i>n</i> = <b>1</b> (this is the default) consecutive duplicates are dropped from the list, while <i>n</i> = <b>2</b> will make <b>rlwrap</b> drop all previous occurrences (in the current session) of the current input from the list.  </dd> 
<dt><b>-e, --extra-char-after-completion <i>char</i></b></dt> 
<dd>By default, rlwrap appends a space after any inserted completion text. Use this option to change this to '' (don't insert anything) or some other character.  </dd> 
<dt><b>-E, --always-echo</b></dt> 
<dd>By default, <b>rlwrap</b> avoids displaying passwords by echoing '***' whenever the client clears the ECHO flag on its input. This option will make <b>rlwrap</b> ignore this ECHO flag and always echo the user's input. (<b>-aPassword:</b> will still work as expected)   </dd> 
<dt><b>-f, --file <i>file</i></b></dt> 
<dd>Split <i>file</i> into words (using the default word-breaking characters, or those specified by --break-chars), and add them to the completion word list. This option can be given more than once, and <i>adds</i> to the default completion list in $RLWRAP_HOME or /usr/share/rlwrap/completions. <p>Specifying <b>-f .</b> will make <b>rlwrap</b> use the current history file as a completion word list.</p>  </dd> 
<dt><b>-g, --forget-matching <i>regexp</i></b></dt> 
<dd>Forget (i.e. never put into the history list) input lines that match the POSIX 1003.2 regular expression <i>regexp</i>. The match is always case-insensitive. <b>perl</b>-style character classes like '\d' are not recognised, use '[:digit:]'. For more about regular expressions, see <b>regex (7)</b>  </dd> 
<dt><b>-h, --help</b></dt> 
<dd>Print a short help message.  </dd> 
<dt><b>-H, --history-filename <i>file</i></b></dt> 
<dd>Read command history from <i>file</i> (and write it back there if --histsize &gt;= 0)  </dd> 
<dt><b>-i, --case-insensitive</b></dt> 
<dd>Ignore case when completing (filename completion remains case-sensitive). This option has to come before any -f options.  </dd> 
<dt><b>-I, --pass-sigint-as-sigterm</b></dt> 
<dd>Send a TERM signal to <i>command</i> when an INT is received (e.g. when you press CTRL-C).  </dd> 
<dt><b>-l, --logfile <i>file</i></b></dt> 
<dd>When in readline mode, append <i>command</i>'s output (including echo'ed user input) to <i>file</i> (creating <i>file</i> when it doesn't exist).  </dd> 
<dt><b>-m[<i>newline_substitute</i>], --multi-line[=<i>newline_substitute</i>]</b></dt> 
<dd>Enable multi-line input using a &quot;newline substitute&quot; character sequence (&quot; \ &quot;, [space-backslash-space] by default). Newline substitutes are translated to newlines before sending the input to <i>command</i>. With this option, you can call an external editor $RLWRAP_EDITOR on the (expanded) current input with the <i>rlwrap_call_editor</i> key (CTRL-^ by default) The argument is optional; if given, it has to directly follow a short option without an intervening space (<b>-m';;'</b>) and a long option with an equals sign (<b>--multi-line=';;'</b>).  </dd> 
<dt><b>-M, --multi-line-ext <i>.ext</i></b></dt> 
<dd>Call multi-line-editor on temporary files with filename extension <i>.ext</i> (useful for e.g. automatic syntax colouring)   </dd> 
<dt><b>-n, --no-warnings</b></dt> 
<dd>Don't print warnings.  </dd> 
<dt><b>-N, --no-children</b></dt> 
<dd>When <b>rlwrap</b> is invoked with the <b>--always-readline</b> option, editors and pagers that are called by the client will be pretty unusable, as they will see your keypresses only if you press ENTER. <b>rlwrap -N</b> will avoid this problem by switching to direct mode if it thinks <i>command</i> is waiting for one of its children.  </dd> 
<dt><b>-o, --one-shot</b></dt> 
<dd>Send an EOF to <i>command</i> after accepting the first line of input</dd> 
<dt><b>-O, --only-cook <i>regexp</i></b></dt> 
<dd>Only ever &quot;cook&quot; prompts that match <i>regexp</i>, which can be preceded by '!', meaning that <b>all</b> matching candidate prompts will be cooked immediately (&quot;confident mode&quot;).  </dd> 
<dt><b>-p[<i>colour</i>], --prompt-colour[=<i>colour</i>]</b></dt> 
<dd>Use one of the colour names <i>black, red, green, yellow, blue, cyan, purple (=magenta)</i> or <i>white</i>, or an ANSI-conformant &lt;colour_spec&gt; to colour any prompt displayed by <i>command</i>. An uppercase colour name (<i>Yellow</i> or <i>YELLOW</i> ) gives a bold prompt. Prompts that already contain (colour) escape sequences or one of the readline &quot;ignore markers&quot; (ASCII 0x01 and 0x02) are not coloured. This option implies --ansi-colour-aware. You can also use a <i>colour spec</i> of the form &lt;attr&gt;;&lt;fg&gt;[;&lt;bg&gt;], for example -p'1;31' will give a bold red prompt on the current background (this is the default when no argument is given). Google for 'ANSI color' to learn more about colour codes. The argument is optional; if given, it has to directly follow a short option without an intervening space (<b>-p'Red'</b>) and a long option with an equals sign (<b>--prompt-colour='Red'</b>).  </dd> 
<dt><b>-P, --pre-given <i>text</i></b></dt> 
<dd>Start <b>rlwrap</b> with <i>text</i> in its edit buffer (this will automatically set the --always-readline option).  </dd> 
<dt><b>-q, --quote-characters <i>list_of_characters</i></b></dt> 
<dd>Assume that the given characters act as quotes, e.g. when matching parentheses. Take care to escape the list properly for your shell (example: -q &quot;\&quot;'&quot;, which happens to be the default, or -q &quot;\&quot;&quot; which will be better for lisp-like input)  </dd> 
<dt><b>-r, --remember</b></dt> 
<dd>Put all words seen on in- and output on the completion list.  </dd> 
<dt><b>-R, --renice</b></dt> 
<dd>Make <b>rlwrap</b> nicer than <i>command</i> (cf <b>nice (1)</b>). This may prevent <b>rlwrap</b> from interrupting <i>command</i> to display a prompt when <i>command</i> is still &quot;thinking&quot; about what to output next.  </dd> 
<dt><b>-s, --histsize <i>N</i></b></dt> 
<dd>Limit the history list to N entries, truncating the history file (default: 300). A negative size -N (even -0) means the same as N, but treats the history file as read-only.  </dd> 
<dt><b>-S, --substitute-prompt <i>prompt</i></b></dt> 
<dd>Substitute the specified prompt for <i>command</i>'s own prompt. Mainly useful when <i>command</i> doesn't have a prompt.  </dd> 
<dt><b>-t, --set-terminal-name <i>name</i></b></dt> 
<dd>Set <i>command</i>'s TERM to <i>name</i>. Programs that confuse <b>rlwrap</b> with fancy screen control codes can sometimes be tamed by specifying <b>-t dumb</b>  </dd> 
<dt><b>-U, --mirror-arguments</b></dt> 
<dd>(linux only) Keep track of <i>command</i>'s arguments as seen by the <b>ps (1)</b> command, and mirror them in <b>rlwrap</b>'s own arguments This can be useful for commands that overwrite command-line password arguments that would be exposed by <b>rlwrap</b> without this option. The mirroring takes place after the first user input, or every few milliseconds, if you use the <b>--polling option.</b>  </dd> 
<dt><b>-v, --version</b></dt> 
<dd>Print rlwrap version.  </dd> 
<dt><b>-w, --wait-before-prompt <i>timeout</i></b></dt> 
<dd>In order to determine if <i>command</i>'s last output is a prompt, <b>rlwrap</b> waits <i>timeout</i> milliseconds after receiving it. Only when no more output has arrived, it is cooked (coloured, filtered and/or replaced by a substitute prompt) and displayed as a prompt. Before this the prompt is displayed &quot;uncooked&quot;. Most users won't notice, but heavy cookers can prepend the timeout with a minus sign, making rlwrap hold back the prompt until it has been cooked (&quot;patient mode&quot;). This will prevent flashing of the prompt, but it will also interfere with long output lines and make switches from direct to readline mode less reliable. Default timeout: 40 ms  </dd> 
<dt><b>-W, --polling</b></dt> 
<dd>EXPERIMENTAL: Wake up every <i>timeout</i> millisecs, where <i>timeout</i> is the same as for the -w (--wait-before-prompt) option, 40 ms by default. This is used to sense the slave's interrupt character and ISIG flag and to adjust stdin's terminal settings accordingly, even before you press a key. Try this option e.g. when CTRL-C acts differently on <i>command</i> with, and without, rlwrap.  </dd> 
<dt><b>-X, --skip_setctty</b></dt> 
<dd>Don't create a new session for <i>command</i>: <i>command</i> will inherit the controlling terminal of the process that invokes <b>rlwrap</b>. This can be useful to wrap commands that spawn children that are expected to stay running (in particular: not receive a SIGHUP) when the command itself exits.   </dd> 
<dt><b>-z, --filter <i>some_filter</i></b></dt> 
<dd>Use <i>some_filter</i> to change <b>rlwrap</b>'s behaviour. Filters can be used to keep certain input out of the history, to change the prompt, to implement simple macros, programmable hotkeys for e.g. fuzzy history search, and programmable completion. <b>rlwrap</b> comes with a <b>perl</b> and a <b>python</b> module to make filter writing easy. (cf. <b>RlwrapFilter(3pm)</b> for the perl module, the python one is very similar) A number of example filters are installed in the directory /usr/share/rlwrap/filters. <p> <br/> rlwrap -z listing</p> <p>lists all currently installed filters, while</p> <p> <br/> rlwrap -z some_filter</p> <p>displays information about <i>some_filter</i></p>  <p>If <i>some_filter</i> needs arguments, you should quote the whole filter command line:</p> <pre>    rlwrap -z 'some_filter args' command ...
    rlwrap -z 'pipeline filter1 ... : filter2 ... : ...' command ... 
    </pre> <p>If this command line contains shell metacharacters, <b>rlwrap</b> passes it to the system shell for parsing.</p> <p>As filters have to follow a special protocol, shell commands like <b>sed</b> and <b>grep</b> cannot be used as <b>rwlrap</b> filters. They can, however, be converted into filters by the <b>makefilter</b> filter:</p> <p> <br/> rlwrap -z 'makefilter egrep -i --color &quot;error|$&quot;' command</p> <p>will color all occurrences of &quot;error&quot; (or &quot;Error&quot;) in <i>command</i>'s output, while</p> <p> <br/> rlwrap -z 'makefilter --message-type history sed -e s&quot;/whisky/lemonade/&quot;' command</p> <p>sanitises your drinking history. Both filters can be combined using the <b>pipeline</b> filter, of course.</p>   </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Run <b>nc</b> (netcat) with command-line editing and history</dt> 
<dd><b>rlwrap nc</b></dd> 
<dt>Wrap <b>smbclient</b> (which uses readline itself), keep passwords out of the history and don't interfere with pagers (like <b>less</b>) called by smbclient.</dt> 
<dd><b>rlwrap -aPassword: -N smbclient //PEANUT/C</b></dd> 
<dt>Wrap <i>sensitive_app</i>, hide password from <b>ps</b> (if <i>sensitive_app</i> does so) and keep all input that starts with a space out of history:</dt> 
<dd><b>rlwrap -g '^ ' -U sensitive_app --password MySeCrEt</b></dd> 
<dt>Wrap <b>gauche</b> (a Scheme interpreter) with a bold blue prompt, enable multi-line editing (using .scm as filename extension) and don't consider single quotes as quotes (so that the parentheses in e.g. (print 'q) match)</dt> 
<dd><b>rlwrap -pBlue -m -M .scm -q'&quot;' gosh </b></dd> 
<dt>Wrap <b>sqlite3</b>, use the <b>pipeto</b> filter to be able to pipe the output of SQL commands through <b>grep</b> and/or <b>less</b>, complete (case-insensitively) on the SQL keywords in 'sql_words'</dt> 
<dd><b>rlwrap -a -z pipeto -i -f sql_words sqlite3 contacts.db</b></dd> 
<dt>In a shell script, use <b>rlwrap</b> in 'one-shot' mode as a replacement for <b>read</b></dt> 
<dd><b>order=$(rlwrap -pYellow -S 'Your pizza? ' -H past_orders -P Margherita -o cat)</b>  </dd>
</dl> <h2>DIRECT MODE AND READLINE MODE</h2>
<p>Most simple console commands put your terminal either in &quot;cooked&quot; or in &quot;raw&quot; mode. In cooked mode the terminal will wait until you press the ENTER key before handing the entire line to the program, in raw mode every key you press is handed down immediately. In cooked mode you generally can use the backspace key, but not the arrow keys, to edit your input.</p>
<p>When you <b>rlwrap</b> <i>command</i>, <b>rlwrap</b> will run it a in a separate session, under its own (controlling) &quot;pseudo-terminal&quot; (pty), and monitor this pty to see whether it is in raw, or in cooked mode. In the first case, <b>rlwrap</b> will copy all input and output directly between <i>command</i> and your terminal (&quot;direct mode&quot;). In the second case, <b>rlwrap</b> will use readline to edit your input (&quot;readline mode&quot;), and monitor <b>command</b>'s output - every last line that doesn't end with a newline is a potential prompt. How it handles such a candidate prompt depends on its being in &quot;patient&quot; or &quot;impatient&quot; mode, see below.</p>
<p>Simple console commands use cooked mode whenever they want whole input lines, and raw mode when they want single keypresses. Those are the progams for which <b>rlwrap</b> is most useful. More sophisticated commands have their own line editor and hence use raw mode all the time. With those commands, <b>rlwrap</b> will appear to &quot;do nothing&quot;. Therefore, if <b>rlwrap</b> is in direct mode when the user presses ENTER for the first time it will give a warning that it needs <b>--always-readline</b> to do anything at all (warnings can be suppressed with the <b>-n</b> option)</p>

 <h2>PATIENT, IMPATIENT AND CONFIDENT MODE</h2>
<p>If <i>command</i> writes a lot of output, it tends to be written (and read) in &quot;chunks&quot;. Not all chunks will end with a newline, and we need to distinguish their last lines (&quot;candidate prompts&quot;) from real prompts, especially if we want to re-write (&quot;cook&quot;) prompts. <b>rlwrap</b> solves this (almost) by waiting a little, to see if there is more to come. &quot;A little&quot; is 40 msec by default, but this can be changed with the <b>-w</b> option. Normally <b>rlwrap</b> writes the candidate prompt as soon as it is received, replacing it with a &quot;cooked&quot; version after the wait time. This is called &quot;impatient&quot; mode. If you don't like the flashing effect (which can become annoying when you &quot;cook&quot; the prompt heavily) you can put <b>rlwrap</b> in &quot;patient mode&quot; by specifying a negative value with <b>-w</b> (e.g. -w -40). Rlwrap will then hold back the prompt and only print if after cooking. If prompts always match some regular expression you can specify &quot;confident mode&quot; with <b>--only-cook='!&lt;regexp&gt;'</b> (note the exclamation mark). Then all candidate prompts that match (and only those) will be cooked immediately. They will, however, not be &quot;uncooked&quot; if more output arrives, which can happen if they weren't prompts after all. Confident mode doesn't work with a negative value for the <b>-w</b> option.</p>
 <h2>COOKING PROMPTS</h2>
<p>If and when <b>rlwrap</b> decides that it has a prompt, it will perform a number of actions on it, depending on the given options: filtering (<b>-z</b>), substituting (<b>-S</b>) and colouring (<b>-p</b>), in this order. The resulting &quot;cooked&quot; prompt is then printed (after erasing the &quot;raw&quot; prompt, if necessary)</p> <h2>SPECIAL KEYS AND BINDABLE COMMANDS</h2>
<dl> 
<dt><b>Control + O</b></dt> 
<dd>Accept the current line, but don't put it in the history list. This action has a <b>readline</b> command name <i>rlwrap-accept-line-and-forget</i></dd> 
<dt><b>Control + ^</b></dt> 
<dd>Use an external editor (see RLWRAP_EDITOR below) to edit the current input (this will only work if the -m option is set). This action has a <b>readline</b> command name <i>rlwrap-call-editor</i></dd> 
<dt><b>(Not currently bound)</b></dt> 
<dd>Any key (or key sequence, see below) can be bound to the <b>readline</b> command <i>rlwrap-direct-keypress</i>. This key (or keys) will then always be sent directly to <i>command</i>, even when <b>rlwrap</b> is not in direct mode.</dd> 
<dt><b>(Not currently bound)</b></dt> 
<dd>Any key or key combination can be bound to the <b>readline</b> command <i>rlwrap-direct-prefix</i>. This makes it possible to define multi-key direct keypresses by defining their first key(s) as a 'direct prefix'</dd> 
<dt><b>(Not currently bound)</b></dt> 
<dd>Any key can be bound to the <b>readline</b> command <i>rlwrap-hotkey</i>. This key will then cause the current input line and the current history to be filtered (cf. <b>RlwrapFilter(3pm)</b>) through the current filter (hence be a no-op when there is no filter), which then can re-write the input line, move the cursor and update the history. After that, the user can still edit the resulting input.</dd> 
<dt><b>(Not currently bound)</b></dt> 
<dd><i>rlwrap-hotkey-without-history</i> acts like <i>rlwrap-hotkey</i>, but the history (which can be quite large) is not passed to the filter. This is more efficient if the filter wouldn't do anything useful with the history anyway.</dd>
</dl>
<p>The special keys were chosen for no other reason than that they are not currently bound to any readline action. If you don't like them, (or your window manager swallows them) they (and the other 4 commands) can be re-bound more sensibly by including lines like the following in your <b>~/.inputrc</b>:</p>

<pre>   &quot;\M-\C-m&quot;:  rlwrap-accept-line-and-forget         # ESC-ENTER to accept but keep out of history
   &quot;\C-x&quot;:     rlwrap-call-editor                    # CTRL-x e to edit (multi-line) input in editor of your choice 
    $if erl                                          # (only) for the Erlang shell:
       &quot;\C-g&quot;: rlwrap-direct-keypress                # pass CTRL-g directly to enter 'user switch' command
    $endif 
    &quot;\C-t&quot;:    rlwrap-direct-prefix                  # make it possible to define direct keypresses that start with CTRL-t ...
    &quot;\C-tx&quot;:   rlwrap-direct-keypress                # ... in that case: pass CTRL-t + x directly.
    &quot;\C-y&quot;:    rlwrap-hotkey-without-history         # CTRL-y to filter input line (and e.g. insert X selection)</pre>
<p>cf. the <b><a href="/docs/linux/man/3-readline/">readline</a>(3)</b> manpage. (NB: take care to not use keys that are already caught by your window manager, or by the terminal driver, like CTRL+S, as <b>rlwrap</b> will never see those)</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>RLWRAP_HOME</b>:</dt> 
<dd>directory in which the history and completion files are kept.</dd> 
<dt><b>RLWRAP_EDITOR</b> (or else <b>EDITOR</b>, or else <b>VISUAL</b>):</dt> 
<dd>editor to use for multi-line input (and rlwrap-edit-history). Example:</dd>
</dl>

<pre>    export RLWRAP_EDITOR=&quot;vi +%L&quot;
    export RLWRAP_EDITOR=&quot;vim '+call cursor(%L,%C)'&quot;
    export RLWRAP_EDITOR=&quot;emacs +%L:%C %F&quot;</pre>
<p>The first example above is the default; %L and %C are replaced by line and column numbers corresponding to the cursor position in <b>rlwrap</b>'s edit buffer, %F is replaced by name of the (temporary) file. If %F is not used, this name is put after the (expanded) $RLWAP_EDITOR</p>
<dl> 
<dt><b>RLWRAP_FILTERDIR</b>:</dt> 
<dd>Any executable along your PATH can in theory be used as a filter, but because filters have to follow a rather outlandish protocol (cf. <b>RlwrapFilter (3)</b>) it is a good idea to keep them separate. This is why <b>rlwrap</b> adds a special filter directory in front of $PATH just before launching a filter. By default, this is /usr/share/rlwrap/filters, but $RLWRAP_FILTERDIR is used instead, if set.</dd>
</dl> <h2>SIGNALS</h2>
<p>A number of signals are forwarded to <i>command</i>: HUP INT QUIT USR1 USR2 TERM and (by way of resizing <i>command</i>'s terminal) WINCH. Some care is taken to handle TSTP (usually a result of a CTRL-Z from the terminal) sensibly - for example, after suspending <b>rlwrap</b> in the middle of a line edit, continuing (by typing 'fg') will land you at the exact spot where you suspended it.</p>
<p>A filter can be used to modify/ignore signals, or send output &quot;out of band&quot; to the rlwrapped command.</p>
<p>Filters (except those that filter signals) that take more than 1 second to respond can be interrupted by a CTRL-C from the terminal (although <b>rlwrap</b> will not survive this)</p>
<p>If <i>command</i> changes the keystrokes that send a particular signal from the keyboard (like emacs, which uses CTRL-G instead of CTRL-C) <b>rlwrap</b> will do the same (but only after the next keystroke - use the <b>--polling</b> option to make rlwrap more transparent in this respect)</p>
<p>When <i>command</i> is killed by a signal, <b>rlwrap</b> will clean up, reset its signal handlers an then commit suicide by sending the same signal to itself. This means that your shell sees the same exit status as it would have seen without <b>rlwrap</b>.</p>
 <h2>REDIRECTION</h2>
<p>When the standard input is not a terminal (or when run inside an emacs buffer), editing input doesn't make sense, so <b>rlwrap</b> will ignore all options and simply execute <i>command</i> in place of itself. When stdout (or stderr) is not a terminal, rlwrap will re-open it to /dev/tty (the users terminal) after it has started <i>command</i>, so that <i>command</i>'s output is redirected as expected, but keyboard input and <b>rlwrap</b> error messages are still visible.</p>
<p>The upshot of this is that <b>rlwrap</b> <i>command</i> behaves more or less like <i>command</i> when redirecting.</p>
 <h2>EXIT STATUS</h2>
<p>non-zero after a <b>rlwrap</b> error, or else <i>command</i>'s exit status. <b>rlwrap</b> will always leave the terminal in a tidy state, even after a crash.</p> <h2>FILES</h2>
<p><b>rlwrap</b> expects its history and completion files in $RLWRAP_HOME, but uses .dotfiles in the user's home directory if this variable is not set. This will quickly become messy if you use <b>rlwrap</b> for many different commands.</p>
<dl> 
<dt>$RLWRAP_HOME/<i>command</i>_history, ~/.<i>command</i>_history</dt> 
<dd>History for <i>command</i> (remember that <i>command</i> may be overridden by the <b>--command-name</b> (or <b>-C</b>) option)</dd> 
<dt>$RLWRAP_HOME/<i>command</i>_completions, ~/.<i>command</i>_completions</dt> 
<dd>Per-user completion word list for <i>command</i>. <b>rlwrap</b> never writes into this list, but one can use <b>-l</b> <i>logfile</i> and then <b>-f</b> <i>logfile</i> to simulate the effect of a <b>-r</b> option that works across invocations.</dd> 
<dt>/usr/share/rlwrap/completions/<i>command</i></dt> 
<dd>System-wide completion word list for <i>command</i>. This file is only consulted if the per-user completion word list is not found.</dd> 
<dt>$INPUTRC, ~/.inputrc</dt> 
<dd>Individual <b>readline</b> initialisation file (See <b>readline</b> (3) for its format). <b>rlwrap</b> sets its <i>application name</i> to <i>command</i> (this can be overridden by the <b>-C</b> option), enabling different behaviours for different commands. One could e.g. put the following lines in <b>~/.inputrc</b>:</dd>
</dl> <pre>   $if coqtop
       set show-all-if-ambiguous On
   $endif
</pre><p>making <b>rlwrap</b> show all completions whenever it runs <b>coqtop</b></p> <h2>BUGS and LIMITATIONS</h2>
<p>Though it is flexible, delivers the goods (readline functionality), and adheres to the Unix &quot;many small tools&quot; paradigm, <b>rlwrap</b> is a kludge. It doesn't know anything about <i>command</i>'s internal state, which makes context-sensitive completion impossible. Using the GNU Readline library from within <i>command</i> is still by far the best option.</p>
<p>Also, as &quot;it takes two to tango&quot; there is no way for <b>rlwrap</b> to synchronise its internal state with <i>command</i>, resulting in a number of subtle race conditions, where e.g. <i>command</i> may have changed the state of its terminal before <b>rlwrap</b> has read <i>command</i> output that was written before the state change. You will notice these races especially on a busy machine and with heavy &quot;cooking&quot; and filtering, when suddenly (and unpredictably) prompts or command output are garbled or incorrectly coloured.</p>
<p><b>rlwrap</b> can try, but often fails to, handle prompts that contain control characters (prompts, and the effect of <b>-A</b> and <b>-t</b>, can be analysed by the filter <b>dissect_prompt</b>). If <b>-A</b> (<b>--ansi-colour-aware</b>) doesn't help, a filter may be needed to clean up the prompt. Specifying <b>--set-term-name</b> with a simpler, of even dumb, terminal may also help.</p>

 <h2>VERSION</h2>
<p>This manpage documents rlwrap version 0.47</p> <h2>AUTHORS</h2>
<p>The GNU Readline library (written by Brian Fox and Chet Ramey) does all the hard work behind the scenes, the pty-handling code (written by Geoff C. Wing) was taken practically unchanged from <b>rxvt</b>, and completion word lists are managed by Damian Ivereigh's <b>libredblack</b> library. The rest was written by Hans Lub (hanslub42@gmail.com).</p> <h2>SEE ALSO</h2>
<dl> 
<dt><b><a href="/docs/linux/man/3-readline/">readline</a>(3), RlwrapFilter(3pm)</b></dt> 

</dl>
