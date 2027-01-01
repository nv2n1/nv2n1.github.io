---

title: "mcabber(1)"
name: "mcabber"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mcabber/"
description: "mcabber – a simple Jabber (XMPP) console client"
---

<p>mcabber – a simple Jabber (XMPP) console client</p> <h2>SYNOPSIS</h2>
<pre><code>mcabber [ -h | -V | -f configfile ]</code></pre><h2>DESCRIPTION</h2>
<p><a href="/docs/linux/man/1-mcabber/">mcabber</a>(1) is a small Jabber (XMPP) console client. For now it needs a configuration file to start, so please copy the sample mcabberrc file and adapt your connection settings.</p>
<p>You also need to have an existing Jabber account to use this software, as it cannot (un)register accounts yet.</p>
<p>Here are some of the features of mcabber:</p>

<p>•<i>SASL/SSL/TLS support</i>.</p>

<p>•<i>MUC support</i> (Multi-User Chat).</p>

<p>•<i>PGP, OTR support</i></p>

<p>•<i>Chat States</i> support (typing notifications)</p>

<p>•<i>History logging:</i> If enabled (see the CONFIGURATION FILE section), mcabber can save discussions to text history log files.</p>

<p>•<i>Commands completion:</i> If possible, mcabber will try to complete your command line if you hit the Tab key.</p>

<p>•<i>Input line history:</i> Any message or command entered is in the input line history and can be reused easily.</p>

<p>•<i>External actions:</i> Some events (like receiving a message) can trigger an external action such as a shell script if you enable it in your configuration file. A sample events script (&quot;eventcmd&quot;) is provided with mcabber source code, in the contrib directory.</p>

<p>•<i>Modules:</i>mcabber can load modules (a.k.a. plugins) at runtime that extend its features.</p> <h2>OPTIONS</h2>
<p>-h</p>
<p>Quick help usage message</p>
<p>-V</p>
<p>Displays mcabber version and compile-time definitions.</p>
<p>-f configfile</p>
<p>Use configuration file <i>configfile</i></p> <h2>WINDOWS/PANES</h2>
<p>The <a href="/docs/linux/man/1-mcabber/">mcabber</a>(1) screen is divided into 4 regions. The <i>roster</i>, alias <i>buddylist</i>, is on the left. The <i>chat window</i>, or chat buffer, is on the right. The <i>input line</i> lies at the bottom of the screen, under a small <i>log window</i>.</p>
<p>Two status lines surround the log window. The bottom status line is the &quot;main status line&quot; and reflects mcabber general status. The other line is the &quot;chat status line&quot; and shows the status of the currently selected buddy.</p>
<p>To display buddies chat buffers, you will have to enter <i>chat mode</i>. You can enter chat mode by pressing enter (unless <i>vi mode</i> is enabled), and leave chat mode with the ESC key. Simply sending a message will also enable chat mode (unless <i>vi mode</i> is enabled).</p>
<p>There are several advantages to the two-mode implementation: first, it allows accurate &quot;unread&quot; message functionality, as described in the next section; without this, merely scrolling to a specific buddy will &quot;read&quot; the new messages of all buddies in-between. Second, it allows quickly hiding the conversation with a single keystroke. Third, it allows jumping between the few buddies with whom you are conversing with the <i>/roster alternate</i> command described in another section, without having to manually scroll back and forth.</p> <h2>KEYS</h2>
<p>Text typing occurs in the <i>input line</i>; basic operations are supported (left arrow, right arrow, home/end keys, insert, delete, backspace...).</p>
<p>PageUp and PageDown keys are used to move in the roster.</p>
<p>Up and Down arrow keys can be used to move in the input line history; they jump to the previous/next line from the history beginning with the same string (from first column to the cursor column).</p>
<p>To send a message, move to the chosen buddy in the buddylist, type your message and hit enter. If the line begins with a slash, this will be interpreted as a command (see the COMMAND section below). Hit escape to leave the chat mode.</p>
<p>Here is a quick description of the default key bindings:</p>
<p>Esc</p>
<p>Disable chat mode</p>
<p>Ctrl-a</p>
<p>Go to the beginning of the input line</p>
<p>Ctrl-e</p>
<p>Go to the end of the input line</p>
<p>Ctrl-l</p>
<p>Force a refresh</p>
<p>Up/Down</p>
<p>Move in the input line history</p>
<p>PgUp/PgDown</p>
<p>Move inside the roster (buddylist)</p>
<p>Tab</p>
<p>Complete current word, in the input line</p>
<p>Ctrl-g</p>
<p>Cancel completion</p>
<p>Ctrl-c</p>
<p>Abort multi-line messages and completions</p>
<p>Ctrl-d</p>
<p>Send/terminate a multi-line message</p>
<p>Ctrl-p/Ctrl-n</p>
<p>Scroll up/down half a screen in the buffer window (chat mode)</p>
<p>Ctrl-Left</p>
<p>Move the cursor back to the start of the current or previous word</p>
<p>Ctrl-Right</p>
<p>Move the cursor forward to the end of the current or next word</p>
<p>Ctrl-u</p>
<p>Delete from beginning of the line to the cursor</p>
<p>Ctrl-k</p>
<p>Delete from the cursor to the end of line</p>
<p>Ctrl-w</p>
<p>Backward kill word</p>
<p>Ctrl-t</p>
<p>Transpose chars</p>
<p>Ctrl-o</p>
<p>Accept line and put the next history line in the input line (accept-line-and-down-history)</p>
<p>Additional key bindings may be specified using the <i>/bind</i> command described in the COMMANDS section.</p> <h2>VI MODE</h2>
<p>If the &quot;vi_mode&quot; option is set to 1, <a href="/docs/linux/man/1-mcabber/">mcabber</a>(1) accepts a few commands loosely based on those available in <a href="/docs/linux/man/1-vi/">vi</a>(1)'s normal mode. In this case, chat mode is not entered by pressing enter, and messages cannot be composed outside of the chat mode. The following commands are accepted:</p>
<p>A</p>
<p>Call &quot;/roster unread_first&quot;.</p>
<p>a</p>
<p>Call &quot;/roster unread_next&quot;.</p>
<p>F</p>
<p>Call &quot;/roster group_prev&quot;.</p>
<p>f</p>
<p>Call &quot;/roster group_next&quot;.</p>
<p>G</p>
<p>Call &quot;/roster bottom&quot;.</p>
<p>gg</p>
<p>Call &quot;/roster top&quot;.</p>
<p>i</p>
<p>Enter chat mode.</p>
<p>[N]j</p>
<p>Call &quot;/roster down [N]&quot;.</p>
<p>[N]k</p>
<p>Call &quot;/roster up [N]&quot;.</p>
<p>n</p>
<p>Repeat the previous search (if any).</p>
<p>O</p>
<p>Call &quot;/roster unread_first&quot; and open chat window.</p>
<p>o</p>
<p>Call &quot;/roster unread_next&quot; and open chat window.</p>
<p>ZZ</p>
<p>Call &quot;/quit&quot;.</p>
<p>zM</p>
<p>Call &quot;/group fold&quot; for all groups.</p>
<p>zR</p>
<p>Call &quot;/group unfold&quot; for all groups.</p>
<p>''</p>
<p>Call &quot;/roster alternate&quot;.</p>
<p>!</p>
<p>Toggle attention flag for current buddy.</p>
<p>#</p>
<p>Toggle unread messages flag for current buddy.</p>
<p>&lt;Space&gt;</p>
<p>Call &quot;/group toggle&quot; for the current group.</p>
<p>A leading slash enables search mode:</p>
<p>/string</p>
<p>Call &quot;/roster search string&quot;.</p>
<p>A leading colon enabled command-line mode:</p>
 <pre>above commands).</pre> <p>Commands entered with a leading colon and searches are either submitted by pressing enter or aborted by hitting escape. In either case, <a href="/docs/linux/man/1-mcabber/">mcabber</a>(1) returns to the normal (non-chat) mode. History editing is supported in command-line mode and in search mode. In command-line mode, tab completion is supported as well.</p> <h2>MCABBER’S ROSTER</h2>
<p>The first listed item on the roster is <i>[status]</i>, which keeps a log of everything that appears in the short log window below the main chat area. While the log window was designed for showing the latest few elements, the dedicated <i>[status]</i> buffer allows more comfortable viewing of the log, as well as scrolling it in a standard manner.</p>
<p>Group names are displayed above the items that are within them, and are indicated by <i>---</i> to the left of the name.</p>
<p>For every real Jabber contact, the roster displays four pieces of information: the buddy’s name or alias, its online status, its authorization status, and whether there are unread messages from the buddy waiting for you.</p>
<p>The online status is one of the following:</p>
<p><i>o</i></p>
<p>online</p>
<p><i>f</i></p>
<p>free for chat</p>
<p><i>a</i></p>
<p>away</p>
<p><i>n</i></p>
<p>not available (labeled <i>extended away</i> in some clients)</p>
<p><i>d</i></p>
<p>do not disturb</p>
<p><i>_</i></p>
<p>offline (or invisible to you)</p>
<p><i>?</i></p>
<p>unknown, usually meaning you are not authorized to see this buddy’s status</p>
<p><i>x</i></p>
<p>a conference room in which you are not participating</p>
<p><i>C</i></p>
<p>a conference room in which you are participating</p>
<p>The authorization status indicates whether a buddy is authorized to receive your online status updates, and is displayed by the brackets surrounding the buddy’s online status. Square brackets, like <i>[o]</i>, indicate that this buddy is authorized to receive your status. Curly braces, like <i>{o}</i>, indicate that they are not authorized to receive your status.</p>
<p>When there are unread messages from a buddy which you have not looked at, a hash mark (<i>#</i>) appears in the leftmost section of the roster for that buddy. The hash mark disappears once you view that buddy’s message buffer. When the user attention is requested (or when you receive a message containing your nickname in a MUC room), the hash mark is replaced with the <i>attention sign</i>, an exclamation mark (<i>!</i>).</p>
<p>Examples:</p>
<p>' --- Buds'</p>
<p>This is a group named <i>Buds</i></p>
<p><i>#[o] John</i></p>
<p>John is online, can see your status, and sent you a message that you did not read yet</p>
<p>' {?} Sally'</p>
<p>Neither you nor Sally have authorized each other to see your online status</p>
<p>' {a} Jane'</p>
<p>Jane is away, but she cannot see your online status</p>
<p><i>#[C] x@y.c</i></p>
<p>You are participating in x@y.c conference room, and there are unread messages</p> <h2>COMMANDS</h2>
<p>Please refer to the online help (command /help), it is probably more up-to-date than this manpage. Furthermore, help files have been translated into several languages. You will find an overview of the mcabber commands in this manual.</p> <h2>COMMANDS RELATED TO MCABBER</h2>
<p>/add [jid [nickname]]</p>
<p>Add the &quot;jid&quot; Jabber user to our roster (default group), and send a notification request to this buddy. If no nickname is specified, the jid is used. If no jid (or an empty string &quot;&quot;) is provided or if jid is &quot;.&quot;, the current buddy is used.</p><p>[<i>jid</i> [nickname]]</p>
<p>Add to our roster &quot;jid&quot; as &quot;nickname&quot;</p> <pre>Example: &quot;/add somebody@jabber.server.com Somebody&quot;</pre> <p>/alias [name [= command line]]</p>
<p>This command let you to add aliases which can simplify sophisticated commands.</p><p>You can manage your aliases by:</p>
<p>(without arguments)</p>
<p>Print list of currently defined aliases</p>
<p><i>name</i></p>
<p>Print the value of alias called &quot;name&quot;</p>
<p><i>name</i>=</p>
<p>Unset alias called &quot;name&quot;</p>
<p><i>name</i> = command line</p>
<p>Set alias called &quot;name&quot; with value &quot;command line&quot;</p> <pre>Example: &quot;/alias away = status away&quot;</pre> <p>/authorization allow|cancel|request|request_unsubscribe [jid]</p>
<p>This command manages presence subscriptions: it allows you to request presence subscriptions from others on your roster, and allows you to control who receives your presence notifications.</p><p>If no JID is provided, the currently-selected buddy is used.</p>
<p><i>allow</i></p>
<p>Allow the buddy to receive your presence updates</p>
<p><i>cancel</i></p>
<p>Cancel the buddy’s subscription to your presence updates</p>
<p><i>request</i></p>
<p>Request a subscription to the buddy’s presence updates</p>
<p><i>request_unsubscribe</i></p>
<p>Request unsubscription from the buddy’s presence updates</p> <p>/bind [keycode [= command line]]</p>
<p>Bind the command to the key given as &quot;keycode&quot;. To examine which keys are currently not used look at mcabber log window and press examined key. For example: &quot;Unknown key=265&quot; means that you can bind some command to key #265.</p><p>(without arguments)</p>
<p>Display list of current bindings</p>
<p><i>keycode</i></p>
<p>Display the command line bound to this key</p>
<p><i>keycode</i>=</p>
<p>Unbind key with code &quot;keycode&quot;</p>
<p><i>keycode</i> = command line</p>
<p>Bind &quot;command line&quot; to the key with code &quot;keycode&quot;</p> <pre>Example: &quot;/bind 265 = status away&quot; (265 is F1). +
Note: keycodes can be different depending on your ncurses configuration. +
Tip: aliases also can be used instead of commands.</pre> <p>/buffer clear|close|close_all|purge|list, /buffer top|bottom|date|%|search_backward|search_forward, /buffer scroll_lock|scroll_unlock|scroll_toggle, /buffer save filename</p>
<p>Buddy’s buffer manipulation command. E.g. you can search through buffer for &quot;text&quot;, clear chat window etc.</p><p><i>clear</i></p>
<p>Clear the current buddy chat window</p>
<p><i>close</i> [jid]</p>
<p>Empty all contents of the buffer and close the current buddy chat window</p>
<p><i>close_all</i></p>
<p>Empty all contents of the chat buffers and close the chat windows</p>
<p><i>purge</i> [jid]</p>
<p>Clear the current buddy chat window and empty all contents of the chat buffer</p>
<p><i>list</i></p>
<p>Display the list of existing buffers, with their length (lines/blocks)</p>
<p><i>top</i></p>
<p>Jump to the top of the current buddy chat buffer</p>
<p><i>bottom</i></p>
<p>Jump to the bottom of the current buddy chat buffer</p>
<p><i>up</i> [n]</p>
<p>Scroll the buffer up [n] lines (default: half a screen)</p>
<p><i>down</i> [n]</p>
<p>Scroll the buffer down [n] lines (default: half a screen)</p>
<p><i>date</i> [date]</p>
<p>Jump to the first line after the specified [date] in the chat buffer (date format: &quot;YYYY-mm-dd&quot;)</p>
<p>% n</p>
<p>Jump to position %n of the buddy chat buffer</p>
<p><i>search_backward</i> text</p>
<p>Search for [text] in the current buddy chat buffer</p>
<p><i>search_forward</i> text</p>
<p>Search for [text] in the current buddy chat buffer</p>
<p><i>scroll_lock</i></p>
<p>Lock buffer scrolling</p>
<p><i>scroll_unlock</i></p>
<p>Unlock buffer scrolling</p>
<p><i>scroll_toggle</i></p>
<p>Toggle buffer scrolling (lock/unlock)</p>
<p><i>save</i> filename</p>
<p>Save the contents of the current buffer to the file &quot;filename&quot;</p> <p>/chat_disable [--show-roster]</p>
<p>Disable chat mode.</p><p>With --show-roster, the fullscreen mode will be disabled.</p> <p>/clear</p>
<p>This command is actually an alias for &quot;/buffer clear&quot;. It clears the current buddy chat window.</p>
<p>/color roster (status wildcard (color|-)|clear), /color mucnick nick (color|-), /color muc (jid|.|*) [on|preset|off|-]</p>
<p>The <i>color</i> command allows setting dynamic color properties of the screen.</p><p><i>roster</i> clear</p>
<p>Remove all color rules for the roster. All roster items will get its default color.</p>
<p><i>roster</i> status wildcard color</p>
<p>Set a color rule (or overwrite, if it already exists). The status is string containing all statuses the roster item can have for the rule to match, or * if any status is OK. Wildcard is the file-matching wildcard that will be applied to JID. Color is the wanted color. If color is -, the rule is removed. If more than one rule matches, the color from the last created (not overwritten) is used.</p>
<p><i>mucnick</i> nick (color|-)</p>
<p>Marks the nick to be colored by given color. If a MUC has colored nicks, this one will be used. If color is -, the color is marked as chosen automatically, which means it will not be used in <i>preset</i> coloring mode, but will stay the same in <i>on</i> coloring mode.</p>
<p><i>muc</i> (jid|.|*) [on|preset|off|-]</p>
<p>Sets a MUC nick coloring mode. If a jid (. means currently selected jid) is provided, the mode will apply to this specific MUC. If * is used, it will be applied to all MUCs, except the ones set by their jid. Mode <i>on</i> colors all nicks, <i>preset</i> only the ones manually set by /color mucnick command and <i>off</i> colors none. If not specified, defaults to <i>on</i>. Mode <i>-</i> removes the mode from given JID, which means the global one will apply. You can not remove the global mode. Default global coloring mode is <i>off</i>.</p> <p>/connect</p>
<p>Establish connection to the Jabber server.</p>
<p>/del</p>
<p>Delete the current buddy from our roster, unsubscribe from its presence notification and unsubscribe it from ours.</p>
<p>/disconnect</p>
<p>Terminate the connection to the Jabber server.</p><p>Note: the roster is only available when the connection to the server is active, so the buddylist is empty when disconnected.</p> <p>/echo message</p>
<p>Display &quot;message&quot; in the log window.</p>
<p>/event #n|* accept|ignore|reject [event-specific arguments], /event list</p>
<p>Tell mcabber what to do about pending events.</p><p>If the first parameter is <i>*</i>, the command will apply to all queued events.</p>
<p>Event-specific arguments will be interpreted on event-to event basis. The only built-in case, when argument is used is MUC invitation reject - argument, if present, will be interpreted as reject reason.</p>
<p>#N|* accept [event-specific arguments]</p>
<p>Event number #N/All events will be accepted</p>
<p>#N|* ignore [event-specific arguments]</p>
<p>Event number #N/All events will be ignored</p>
<p>#N|* reject [event-specific arguments]</p>
<p>Event number #N/All events will be rejected</p>
<p><i>list</i></p>
<p>List all pending events</p> <p>/group fold|unfold|toggle [groupname]</p>
<p>This command changes the current group display.</p><p><i>fold</i> [groupname]</p>
<p>Fold (shrink) the current/specified group tree in the roster</p>
<p><i>unfold</i> [groupname]</p>
<p>Unfold (expand) the current/specified group tree in the roster</p>
<p><i>toggle</i> [groupname]</p>
<p>Toggle the state (fold/unfold) of the current/specified tree</p> <p>/help [command|+topic]</p>
<p>Display help for command &quot;command&quot; or topic &quot;topic&quot;.</p><p>Example: &quot;/help buffer&quot;</p> <p>/iline fchar|bchar|char_fdel|char_bdel|char_swap, /iline fword|bword|word_bdel|word_fdel, /iline word_upcase|word_downcase|word_capit, /iline hist_beginning_search_bwd|hist_beginning_search_fwd, /iline hist_prev|hist_next, /iline iline_start|iline_end|iline_fdel|iline_bdel, /iline iline_accept|iline_accept_down_hist, /iline compl_do|compl_cancel, /iline send_multiline</p>
<p>Input line commands</p><p><i>fchar</i></p>
<p>Move to the next letter</p>
<p><i>bchar</i></p>
<p>Move to the previous letter</p>
<p><i>char_fdel</i></p>
<p>Delete the letter at cursor position</p>
<p><i>char_bdel</i></p>
<p>Delete the letter before cursor position</p>
<p><i>char_swap</i></p>
<p>Transpose chars</p>
<p><i>fword</i></p>
<p>Move the cursor forward to the end of the current or next word</p>
<p><i>bword</i></p>
<p>Move the cursor back to the start of the current or previous word</p>
<p><i>word_bdel</i></p>
<p>Delete the word from cursor position to its start</p>
<p><i>word_fdel</i></p>
<p>Delete the word from cursor position to its end</p>
<p><i>word_upcase</i></p>
<p>Convert the word from cursor position to its end to upper case</p>
<p><i>word_downcase</i></p>
<p>Convert the word from cursor position to its end to down case</p>
<p><i>word_capit</i></p>
<p>Capitalize the word from cursor position to its end</p>
<p><i>hist_beginning_search_bwd</i></p>
<p>Search backward in the history for a line beginning with the current line up to the cursor (this leaves the cursor in its original position)</p>
<p><i>hist_beginning_search_fwd</i></p>
<p>Search forward in the history for a line beginning with the current line up to the cursor (this leaves the cursor in its original position)</p>
<p><i>hist_prev</i></p>
<p>Previous line of input line history</p>
<p><i>hist_next</i></p>
<p>Next line of input line history</p>
<p><i>iline_start</i></p>
<p>Go to the beginning of the input line</p>
<p><i>iline_end</i></p>
<p>Go to the end of the input line</p>
<p><i>iline_fdel</i></p>
<p>Delete from the cursor to the end of line</p>
<p><i>iline_bdel</i></p>
<p>Delete from beginning of the line to the cursor</p>
<p><i>iline_accept</i></p>
<p>Accept line</p>
<p><i>iline_accept_down_hist</i></p>
<p>Accept line and put the next history line in the input line</p>
<p><i>compl_do</i></p>
<p>Complete current word, in the input line</p>
<p><i>compl_cancel</i></p>
<p>Cancel completion</p>
<p><i>send_multiline</i></p>
<p>Send/terminate a multi-line message</p> <p>/info</p>
<p>Display info on the selected entry (user, agent, group...).</p><p>For users, resources are displayed with the status, priority and status message (if available) of each resource.</p> <p>/module load|unload [-f] module, /module info module, /module [list]</p>
<p>Load, unload or show info on module.</p><p><i>load</i> [-f] module</p>
<p>Loads specified module. If -f flag is specified, most of module loading errors will be ignored.</p>
<p><i>unload</i> [-f] module</p>
<p>Unloads specified module. Note: The force flag will not remove any dependency on this module!</p>
<p><i>info</i> module</p>
<p>Shows available information about this module.</p>
<p>[<i>list</i>]</p>
<p>Lists modules in a format: [modulename] [reference count] ([Manually/Automatically loaded]) [any extra info, like version or dependencies]</p> <p>/move [groupname]</p>
<p>Move the current buddy to the requested group. If no group is specified, then the buddy is moved to the default group. If the group &quot;groupname&quot; doesn’t exist, it is created.</p><p>Tip: if the chatmode is enabled, you can use &quot;/roster alternate&quot; to jump to the moved buddy.</p> <p>/msay begin|verbatim|send|send_to|toggle|toggle_verbatim|abort</p>
<p>Send a multi-line message. To write a single message with several lines, the <i>multi-line mode</i> should be used.</p><p>In multi-line mode, each line (except command lines) typed in the input line will be added to the multi-line message. Once the message is finished, it can be sent to the current selected buddy with the &quot;/msay send&quot; command.</p>
<p>The <i>begin</i> subcommand enables multi-line mode. Note that it allows a message subject to be specified.</p>
<p>The <i>verbatim</i> multi-line mode disables commands, so that it is possible to enter lines starting with a slash. Only the &quot;/msay&quot; command (with send or abort parameters) can be used to exit verbatim mode.</p>
<p>The <i>toggle</i> subcommand can be bound to a key to use the multi-line mode quickly (for example, &quot;bind M13 = msay toggle&quot; to switch using the Meta-Enter combination).</p>
<p><i>begin</i> [subject]</p>
<p>Enter multi-line mode</p>
<p><i>verbatim</i></p>
<p>Enter verbatim multi-line mode</p>
<p><i>send</i> [-n|-h]</p>
<p>Send the current multi-line message to the currently selected buddy</p>
<p><i>send_to</i> [-n|-h] jid</p>
<p>Send the current multi-line message to &quot;jid&quot;</p>
<p><i>toggle</i>|<i>toggle_verbatim</i></p>
<p>Switch to/from multi-line mode (begin/send)</p>
<p><i>abort</i></p>
<p>Leave multi-line mode without sending the message</p> <pre>The -n or -h flags turn the message to &quot;normal&quot; or &quot;headline&quot; accordingly, as opposed to default &quot;chat&quot; message.</pre> <p>/otr key, /otr start|stop|info [jid], /otr fingerprint [jid [fpr]], /otr smpq|smpr [jid] secret, /otr smpa [jid]</p>
<p>You can use the shortcut-jid &quot;.&quot; for the currently selected contact.</p><p><i>key</i></p>
<p>Print the fingerprint of your private key to the Status Buffer</p>
<p><i>start</i> [jid]</p>
<p>Open an OTR channel to the specified jid (or the currently selected contact)</p>
<p><i>stop</i> [jid]</p>
<p>Close the OTR channel to the specified jid (or the currently selected contact)</p>
<p><i>info</i> [jid]</p>
<p>Show current OTR status for the specified jid (or the currently selected contact)</p>
<p><i>fingerprint</i> [jid [fpr]]</p>
<p>Show the active fingerprint of an OTR channel. If the fingerprint is provided instead of &quot;fpr&quot;, the fingerprint will become trusted. If you replace &quot;fpr&quot; by some bogus string the fingerprint will loose the trusted status.</p>
<p><i>smpq</i> [jid] secret</p>
<p>Initiate the Socialist Millionaires Protocol with the secret and the buddy</p>
<p><i>smpr</i> [jid] secret</p>
<p>Respond to the Initiation of the jid with the secret</p>
<p><i>smpa</i> [jid]</p>
<p>Abort the running Socialist Millionaires Protocol</p> <p>/otrpolicy, /otrpolicy (default|jid) (plain|manual|opportunistic|always)</p>
<p>You can use the shortcut-jid &quot;.&quot; for the currently selected contact.</p><p>(without arguments)</p>
<p>Prints all OTR policies to the status buffer</p>
<p>(<i>default</i>|<i>jid</i>) (plain|manual|opportunistic|always)</p>
<p>Sets either the default policy or the policy for the given jid The plain policy should never be used, because you won’t be able to receive or send any OTR encrypted messages. If you set the policy to manual, you or your chat partner have to start the OTR encryption by hand (e.g. with /otr start). The policy &quot;opportunistic&quot; does that itself by sending a special whitespace-sequence at the end of unencrypted messages. So the other OTR-enabled chat client knows, that you want to use OTR. Note that the first message will always be unencryted, if you use this policy. With the policy &quot;always&quot; no message will be sent in plain text. If you try to sent the first message unencrypted, mcabber will try to establish an OTR channel. Please resend your message, when you get the information that the channel was established. If someone sends you plaintext messages while the policy is set to &quot;always&quot;, you’ll be able to read the message but it won’t be saved to the history.</p> <p>/pgp disable|enable|force|info [jid], /pgp setkey [jid [key]]</p>
<p>This command manipulates PGP settings for the specified jid (by default the currently selected contact).</p><p>Please note that PGP encryption won’t be used if no remote PGP support is detected, even if PGP is enabled with this command. You can force PGP encryption with the &quot;force&quot; subcommand.</p>
<p><i>disable</i> [jid]</p>
<p>Disable PGP encryption for jid (or the currently selected contact)</p>
<p><i>enable</i> [jid]</p>
<p>Enable PGP encryption for jid (or the currently selected contact)</p>
<p><i>force</i> [jid]</p>
<p>Enforce PGP encryption, even for offline messages, and always assume the recipient has PGP support. If a message can’t be encrypted (missing key or key id), the messages won’t be sent at all. This option is ignored when PGP is disabled.</p>
<p><i>info</i> [jid]</p>
<p>Show current PGP settings for the contact</p>
<p><i>setkey</i> [jid [key]]</p>
<p>Set the PGP key to be used to encrypt message for this contact. If no key is provided, the current key is erased. You can use the shortcut-jid &quot;.&quot; for the currently selected contact.</p> <p>/quit</p>
<p>This command closes all connections and quit mcabber.</p>
<p>/rawxml send string</p>
<p>Send &quot;string&quot; (raw XML format) to the Jabber server.</p><p>No check is done on the string provided.</p>
<p>BEWARE! Use this only if you know what you are doing, or you could terminate the connection.</p>
<p>Example: &quot;/rawxml send &lt;presence&gt;&lt;show&gt;away&lt;/show&gt;&lt;/presence&gt;&quot;</p> <p>/rename name</p>
<p>Rename the current buddy or group to the given &quot;name&quot;. If &quot;name&quot; is -, the name is removed from the roster (and mcabber will display the JID or username).</p>
<p>/request last|ping|time|vcard|version [jid]</p>
<p>Send a &quot;IQ&quot; query to the current buddy, or to the specified Jabber user. If the resource is not provided with the jid, mcabber will send the query to all known resources for this user.</p><p><i>last</i></p>
<p>Request &quot;last&quot; information (usually idle time)</p>
<p><i>ping</i></p>
<p>Send an XMPP Ping request. Note that you should use the full JID since a ping sent to a bare JID will be handled by the server.</p>
<p><i>time</i></p>
<p>Request time from the buddy</p>
<p><i>vcard</i></p>
<p>Request VCard from the buddy</p>
<p><i>version</i></p>
<p>Request version from the buddy</p> <p>/room join|leave|names|nick|remove|topic|unlock|destroy, /room privmsg|invite|whois|kick|ban|unban|role|affil, /room setopt print_status|auto_whois [value], /room bookmark [add|del] [-autojoin|+autojoin] [-|nick]</p>
<p>The <i>room</i> command handles Multi-User Chat room actions.</p><p><i>join</i> [room [nick [pass]]]</p>
<p>Join &quot;room&quot;, using &quot;nick&quot; as nickname. If no nickname is provided (or if it is an empty string), the &quot;nickname&quot; option value is used (see sample configuration file). If the currently selected entry is correctly recognized as a room by mcabber, the shortcut &quot;.&quot; can be used instead of the full room id. A password can be provided to enter protected rooms. If your nickname contains space characters, use quotes.</p>
<p><i>leave</i> [message]</p>
<p>Leave the current room</p>
<p><i>names</i> [--detail|--short|--quiet|--compact]</p>
<p>Display members of the current room</p>
<p><i>nick</i> newnick</p>
<p>Change your nickname in the current room</p>
<p><i>privmsg</i> nick msg</p>
<p>Send private message &quot;msg&quot; to &quot;nick&quot;</p>
<p><i>remove</i></p>
<p>Remove the current room from the roster (you must have left this room before)</p>
<p><i>topic</i> -|newtopic</p>
<p>Set topic for current room</p>
<p><i>unlock</i></p>
<p>Unlock current room (if you are the owner)</p>
<p><i>destroy</i> [reason]</p>
<p>Destroy the current room (use with care!)</p>
<p><i>whois</i> nick</p>
<p>Display MUC information about &quot;nick&quot;</p>
<p><i>ban</i> jid [reason]</p>
<p>Ban jid from the current room</p>
<p><i>unban</i> jid</p>
<p>Unban jid from the current room</p>
<p><i>invite</i> jid [reason]</p>
<p>Invite jid to the current room</p>
<p><i>kick</i> nick [reason]</p>
<p>Kick &quot;nick&quot; from the current room</p>
<p><i>role</i> nick role [reason]</p>
<p>Change nick’s role (role can be &quot;none&quot;, &quot;visitor&quot;, &quot;participant&quot;, &quot;moderator&quot;)</p>
<p><i>affil</i> jid affil [reason]</p>
<p>Change jid’s affiliation (affil can be &quot;none&quot;, &quot;member&quot;, &quot;admin&quot;, &quot;owner&quot;)</p>
<p><i>setopt</i> print_status|auto_whois [value]</p>
<p>Change settings for the current room For print_status, the possible values are &quot;default&quot;, &quot;none&quot;, &quot;in_and_out&quot;, &quot;all&quot;. For auto_whois, the possible values are &quot;default&quot;, &quot;off&quot;, &quot;on&quot;. When the value is &quot;default&quot;, the options muc_print_status / muc_auto_whois is used.</p>
<p><i>bookmark</i> [add|del] [-autojoin|+autojoin] [-|nick]</p>
<p>Add, remove or update a bookmark (default is add). If autojoin is set, mcabber will automatically join the MUC room when it connects to the server. To see the list of bookmarks, use /room bookmark in the status buffer.</p> <p>/roster bottom|top|up|down|group_prev|group_next, /roster alternate|unread_first|unread_next, /roster search bud, /roster display|hide_offline|show_offline|toggle_offline, /roster item_lock|item_unlock|item_toggle_lock, /roster hide|show|toggle, /roster note [-|text]</p>
<p>The <i>roster</i> command manipulates the roster/buddylist.</p><p>Here are the available parameters:</p>
<p><i>bottom</i></p>
<p>Jump to the bottom of the roster</p>
<p><i>top</i></p>
<p>Jump to the top of the roster</p>
<p><i>up</i> [n]</p>
<p>Move up [n lines] in the roster</p>
<p><i>down</i> [n]</p>
<p>Move down [n lines] in the roster</p>
<p><i>group_prev</i></p>
<p>Jump to the previous group in the roster</p>
<p><i>group_next</i></p>
<p>Jump to the next group in the roster</p>
<p><i>alternate</i></p>
<p>Jump to alternate buddy. The &quot;alternate&quot; buddy is the last buddy left while being in chat mode. This command is thus especially useful after commands like &quot;/roster unread_next&quot; (Ctrl-q).</p>
<p><i>unread_first</i></p>
<p>Jump to the first unread message</p>
<p><i>unread_next</i></p>
<p>Jump to the next unread message</p>
<p><i>search</i> bud</p>
<p>Search for a buddy with a name or jid containing &quot;bud&quot; (only in the displayed buddylist)</p>
<p><i>display</i> [mask]</p>
<p>See or update the roster filter. The mask should contain the shortcut letters of the status you want to see ([o]nline, [f]ree_for_chat, [d]o_not_disturb, [n]ot_available, [a]way, [_]offline). For example &quot;ofdna&quot; to display only connected buddies.</p>
<p><i>hide_offline</i></p>
<p>Hide offline buddies (same as /roster display ofdna)</p>
<p><i>show_offline</i></p>
<p>Show offline buddies (same as /roster display ofdna_)</p>
<p><i>toggle_offline</i></p>
<p>Toggle display of offline buddies</p>
<p><i>item_lock</i> [jid]</p>
<p>Lock the roster item so it remains visible regardless of its status</p>
<p><i>item_unlock</i> [jid]</p>
<p>Undo the effects of item_lock</p>
<p><i>item_toggle_lock</i> [jid]</p>
<p>Invert the current lock flag</p>
<p><i>hide</i></p>
<p>Hide roster (full-width chat window)</p>
<p><i>show</i></p>
<p>Show roster</p>
<p><i>toggle</i></p>
<p>Toggle roster visibility</p>
<p><i>note</i> [-|text]</p>
<p>Set/update/delete an annotation. If there is no text, the current item’s annotation is displayed — if you are in the status buffer, all notes are displayed. If text is &quot;-&quot;, the note is erased.</p> <p>/say [-n|-h|--] text</p>
<p>Send the &quot;text&quot; message to the currently selected buddy. It can be useful if you want to send a message beginning with a slash, for example.</p><p>The &quot;-n&quot; flag turns the message to &quot;normal&quot; type, &quot;-h&quot; to &quot;headline&quot;. &quot;--&quot; can be used to send chat message beginning with -n or -h.</p> <p>/say_to [-n|-h] [-q] [-f file] jid text</p>
<p>Send the &quot;text&quot; message to the specified jid.</p><p>Please note that this command doesn’t set the default resource for a contact, so if you want to send several messages to a specific resource you will have to use &quot;/say_to&quot; for each message.</p>
<p>You can send a message to a specific resource of the currently selected contact by using /say_to ./resourcename message.</p>
<p>The &quot;-n&quot; flag turns the message to &quot;normal&quot; type, &quot;-h&quot; to &quot;headline&quot;. &quot;--&quot; can be used to send chat messages beginning with -n or -h.</p>
<p>When &quot;-q&quot; is used, the message will be sent in the background and will not change the current active window.</p>
<p>A text file can be provided with the &quot;-f&quot; switch (in which case there’s no need to pass a text argument after the jid, of course).</p> <p>/screen_refresh</p>
<p>Refresh the mcabber screen.</p>
<p>/set [option [= value]]</p>
<p>Display or set an option value.</p><p>Without arguments prints a list of all set options with their values</p> <p>/source pattern</p>
<p>Read configuration files, that match glob pattern (sorted in alphabetical order).</p>
<p>/status [online|avail|free|dnd|notavail|away [-|statusmessage]], /status message -|statusmessage</p>
<p>Show or set the current status.</p><p>If no status is specified, display the current status.</p>
<p>If a status message is specified, it will override the message* variables (these variables can be set in the configuration file).</p>
<p>If no relevant message* variable is set and no status message provided, the current status message is kept.</p>
<p>If StatusMessage is &quot;-&quot;, the current status message is cleared.</p>
<p>With the &quot;/status message&quot; command, mcabber will update the message while preserving the status.</p> <p>/status_to jid online|avail|free|dnd|notavail|away [statusmessage], /status_to jid message statusmessage</p>
<p>Send the requested status to the specified Jabber user.</p><p>If the specified jid is &quot;.&quot;, the current buddy is used.</p>
<p>Note: this status will be overridden by subsequent &quot;/status&quot; commands. If you are using the auto-away feature, the status will overridden too.</p>
<p>Note: The jid can include a resource (i.e. user@server/resource).</p> <p>/version</p>
<p>Display current version of mcabber.</p> <h2>CONFIGURATION FILE</h2>
<p>See the provided sample configuration file, which should be self-documenting.</p> <h2>FILES</h2>
<p>The following files can be used by <a href="/docs/linux/man/1-mcabber/">mcabber</a>(1):</p>
 <pre>$HOME/.mcabber/mcabberrc    Default configuration file
$HOME/.config/mcabber/mcabberrc Alternate location (can use XDG_CONFIG_HOME)
$HOME/.mcabberrc            Configuration file used if no other has been found
$HOME/.mcabber/histo/       Default directory for storing chat history files, if enabled
/usr/share/mcabber/help/    Default directory for online help files
/usr/lib/mcabber/           Default directory for modules</pre> <h2>BUGS</h2>
<p>Certainly. Please tell me if you find one! :-) Please visit our website to find out about the MUC room and the bug tracker.</p> <h2>AUTHOR</h2>
<p>Written by <b>Mikael BERTHE</b>[1] and others (see AUTHORS file).</p> <h2>RESOURCES</h2>
<p><b>Main web site</b>[2]</p>
<p><b>Official wiki</b>[3]</p>
<p><b>MCabber MUC room</b>[4]</p> <h2>COPYING</h2>
<p>Copyright (C) 2005-2020 Mikael Berthe and others.</p>
<p>Free use of this software is granted under the terms of the GNU General Public License (GPL).</p> <h2>AUTHOR</h2>
<p><b>Mikael BERTHE</b> &lt;mcabber@lilotux.net&gt;</p>
<p>Author.</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Mikael BERTHE</dd>
</dl>
<p>mailto:mikael@lilotux.net</p>
<dl> 
<dt> 2.</dt> 
<dd>Main web site</dd>
</dl>
<p>http://mcabber.com/</p>
<dl> 
<dt> 3.</dt> 
<dd>Official wiki</dd>
</dl>
<p>http://wiki.mcabber.com/</p>
<dl> 
<dt> 4.</dt> 
<dd>MCabber MUC room</dd>
</dl>
<p>xmpp:mcabber@conf.lilotux.net</p>
