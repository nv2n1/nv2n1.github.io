---
title: "poezio(1)"
name: "poezio"
section: "1"
letter: "p"
url: "/docs/linux/man/1-poezio/"
description: "Poezio – a ncurses jabber client written in python"
---

<p>Poezio – a ncurses jabber client written in python</p> <h2>SYNOPSIS</h2>
<pre><code>poezio [-f CONFIG_FILE] [-d DEBUG_FILE] [-h]</code></pre><h2>DESCRIPTION</h2>
<p><b>Poezio</b> is a console jabber (XMPP) client written in Python and using ncurses to draw its interface. It aims at being similar to the most famous IRC clients, like weechat or irssi. Some keyboard shortcuts are inspired from emacs. For more information on XMPP see http://xmpp.org and on Poezio see https://poez.io</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b>, <b>--file </b><i>CONFIG_FILE</i></dt> 
<dd>Run poezio using <i>CONFIG_FILE</i> as the config file instead of ~/.config/poezio/poezio.cfg.</dd> 
<dt><b>-d</b>, <b>--debug </b><i>DEBUG_FILE</i></dt> 
<dd>Log debug from both poezio and slixmpp in <i>DEBUG_FILE</i>. Debug contains incoming and outgoing stanzas in addition to various message helping poezio's debugging.</dd> 
<dt><b>-c</b>, <b>--check-config</b></dt> 
<dd>Display the list of modified/unmodified config options, with their changes from the default.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display the poezio help message.  </dd>
</dl> <h2>BASICS</h2>
<p>The following sections will give you a short overview on how to use poezio. Poezio has many more options, commands and key bindings, please refer to <i>poezio.cfg(7)</i>, <i>poezio.commands(7)</i>, <i>poezio.keys(7)</i> or the full documentation which should have been provided alongside the source code, or check it online at https://doc.poez.io/.</p>
<p>A <i>tab</i>, in Poezio, is the base structure of the interface. A tab may contains one or more <i>windows</i>, the main types are:</p> <dl> 
<dt><i>Roster tab</i></dt> 
<dd>It contains a browsable list of your contacts on the left, as well as an info window on the right.</dd> 
<dt><i>Chatroom tab</i></dt> 
<dd>This tab displays the contents of a multi-user chat.</dd> 
<dt><i>Conversation tab</i></dt> 
<dd>It is used for one-to-one communication, usually when using a real Jabber account.  </dd>
</dl> <h2>KEY BINDINGS</h2>
<p>While most of the keyboard shortcuts are common to all types of tabs, some of them are tab-specific.</p> <h3>Text edition</h3>
<p>These shortcuts work in any kind of tab; most of them are identical to emacs' ones.</p> <dl> 
<dt><b>Ctrl+A</b></dt> 
<dd>Move the cursor to the beginning of the line.</dd> 
<dt><b>Ctrl+E</b></dt> 
<dd>Move the cursor to the end of the line.</dd> 
<dt><b>Ctrl+W</b></dt> 
<dd>Delete the word before the cursor.</dd> 
<dt><b>Ctrl+K</b></dt> 
<dd>Delete the text from the cursor to the end of the line and save it in the clipboard.</dd> 
<dt><b>Ctrl+U</b></dt> 
<dd>Delete the text from the beginning of the line to the cursor and save it in the clipboard.</dd> 
<dt><b>Ctrl+Y</b></dt> 
<dd>Insert the text in the clipboard after the cursor.</dd> 
<dt><b>Ctrl+D</b></dt> 
<dd>Delete the char after the cursor (same as the Suppr key)  </dd>
</dl> <h3>Navigation keybindings</h3> <dl> 
<dt><b>F5, Ctrl+N</b></dt> 
<dd>Go to the previous tab.</dd> 
<dt><b>F6, Ctrl+P</b></dt> 
<dd>Go to the next tab.</dd> 
<dt><b>Alt+&lt;number&gt;</b></dt> 
<dd>Go to the specified tab (from 0 to 9)</dd> 
<dt><b>Alt+J &lt;two-digits-number&gt;</b></dt> 
<dd>Go to the specified tab (from 00 to 99)</dd> 
<dt><b>Alt+Z</b></dt> 
<dd>Go to the last visited tab.</dd> 
<dt><b>Alt+E</b></dt> 
<dd>Go to the next important tab (private message, highlight, simple message)</dd> 
<dt><b>F7</b></dt> 
<dd>Decrease the information window size.</dd> 
<dt><b>F8</b></dt> 
<dd>Increase the information window size.</dd> 
<dt><b>Alt+R</b></dt> 
<dd>Go to the roster.</dd> 
<dt><b>Ctrl+L</b></dt> 
<dd>Redraw the screen.</dd> 
<dt><b>Up, Down</b></dt> 
<dd>Browse the history of the last messages or commands you've entered.  </dd>
</dl> <h3>Roster keybindings</h3> <dl> 
<dt><b>o</b></dt> 
<dd>Hide or show the offline contacts.</dd> 
<dt><b>s</b></dt> 
<dd>Search through your contact list.</dd> 
<dt><b>Ctrl+G</b></dt> 
<dd>Cancel a search.  </dd>
</dl> <h3>MUC-specific keybindings</h3> <dl> 
<dt><b>Alt+V</b></dt> 
<dd>Move the line separator at the bottom of the text window.</dd> 
<dt><b>Tab</b></dt> 
<dd>Complete the nickname that you're typing. If nothing has been entered, insert the nickname of the last user who spoke.</dd> 
<dt><b>Alt+/</b></dt> 
<dd>Complete the word that you're typing, based on the list of the recently said words in the conversation.  </dd>
</dl> <h2>COMMANDS</h2>
<p>Most commands support tab completion, both for their names and for their arguments. You can use the <i>/help</i> command to list all available commands, and <i>/help &lt;command&gt;</i> for a complete description of &lt;command&gt;.</p>
<p>The following is a basic description of the most widely used commands; you should refer to <i>/help</i> inside poezio for more documentation. <i>&lt;foo&gt;</i> denotes a obligatory argument, while <i>[bar]</i> is an optional argument (without argument, the <i>/remove</i> command, for example, acts on the currently selected contact)</p> <h3>Roster commands</h3> <dl> 
<dt><b>/add &lt;jid&gt;</b></dt> 
<dd>Add a JID to your roster.</dd> 
<dt><b>/remove [jid]</b></dt> 
<dd>Remove a contact from your roster.</dd> 
<dt><b>/accept [jid]</b></dt> 
<dd>Accept a JID that wants to subscribe to your presence.</dd> 
<dt><b>/deny [jid]</b></dt> 
<dd>The opposite of <i>/accept</i>.  </dd>
</dl> <h3>MUC-specific commands</h3> <dl> 
<dt><b>/kick &lt;user&gt;</b></dt> 
<dd>Kick the specified user from the room.</dd> 
<dt><b>/show &lt;status&gt; [message]</b></dt> 
<dd>Change your status, and status message, in the current room. You can use “avail”, “busy”, “away” and “xa” as your status, followed by an optional message.</dd> 
<dt><b>/ignore &lt;user&gt;</b></dt> 
<dd>Ignore the specified user.</dd> 
<dt><b>/topic [topic text]</b></dt> 
<dd>View or change the topic of the room.</dd> 
<dt><b>/query &lt;user&gt;</b></dt> 
<dd>Talk privately with the specified participant.</dd> 
<dt><b>/part</b></dt> 
<dd>Leave the current room.  </dd>
</dl> <h2>BUGS</h2>
<p>Sure.</p>
 <h2>KNOWN ISSUES</h2>
<p>If you're using a terminal multiplexer such as <i>screen</i> or <i>tmux</i>, it may be setting $TERM to &quot;screen&quot;, which breaks 256-color support. Consider setting your $TERM to something like &quot;screen-256color&quot;.</p>
 <h2>FEEDBACK</h2>
<p>You are encouraged to report bugs or feature requests on https://codeberg.org/poezio/poezio. You can also find us on the Jabber chatroom xmpp:poezio@muc.poez.io?join</p>
 <h2>AUTHORS</h2>
<p>Written by Florent Le Coz &lt;louiz@louiz.org&gt;</p>
<p>Later completed by Baptiste Jonglez &lt;baptiste--poezio@jonglez.org&gt;</p>
