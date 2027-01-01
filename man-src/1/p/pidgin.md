---

title: "pidgin(1)"
name: "pidgin"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pidgin/"
description: "pidgin – Instant Messaging client"
---

<p>Ri.</p><h2>NAME</h2>
<p>pidgin - Instant Messaging client</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>pidgin </b><i>[options]</i></dt> 

</dl><h2>DESCRIPTION</h2>
<p><b>pidgin</b> is a graphical modular messaging client based on libpurple which is capable of connecting to XMPP, IRC, SILC, Novell GroupWise, Lotus Sametime, Zephyr, Gadu-Gadu, and QQ all at once. It has many common features found in other clients, as well as many unique features.</p>
<p>Pidgin can be extended by plugins written in multiple programming languages and controlled through DBus or <b>purple-remote</b>.</p>
 <h2>OPTIONS</h2>
<p>The following options are provided by Pidgin using the standard GNU command line syntax:</p>
<dl> 
<dt><b>-c, --config=<i>DIR</i><b></b></b></dt> 
<dd>Use <i>DIR</i> as the directory for config files instead of <i>~/.purple</i>.</dd> 
<dt><b>-d, --debug</b></dt> 
<dd>Print debugging messages to stdout. These are the same debugging messages that are displayed in the <b>Debug Window</b>.</dd> 
<dt><b>-f, --force-online</b></dt> 
<dd>Try to be online even if the network is reported (by Windows, or NetworkManager on Linux) to be unavailable.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Print a summary of command line options and exit.</dd> 
<dt><b>-m, --multiple</b></dt> 
<dd>Allow multiple instances of Pidgin to run.</dd> 
<dt><b>-n, --nologin</b></dt> 
<dd>Don't automatically login when Pidgin starts. Sets the global status to <b>Offline</b>.</dd> 
<dt><b>-l, --login[=<i>NAME</i>,<i>NAME</i>,...]</b></dt> 
<dd>Enable the comma-separated list of accounts provided, disabling all other accounts. If the user does not specify such a comma-separated list, the first account in accounts.xml will be enabled.</dd> 
<dt><b>-v, --version</b></dt> 
<dd>Print the current version and exit.  </dd>
</dl> <h2>TERMS</h2>
<p>Pidgin uses a few terms differently from other applications. For convenience they are defined here:</p>
<dl> 
<dt><b>Buddy List</b></dt> 
<dd>The list of other users who the user wants to see status information for and have quick access to for messaging.</dd> 
<dt><b>Buddy</b></dt> 
<dd>A user who has been added to the Buddy List.</dd> 
<dt><b>Contact</b></dt> 
<dd>A grouping of more than one buddy who are all the same person. A contact may contain buddies from any protocol and may contain as many buddies as the user desires. Contact arrangements are stored locally only.</dd> 
<dt><b>Alias</b></dt> 
<dd>A private &quot;nickname&quot; that may be set for Buddies or the user himself. On some protocols, aliases are saved on the server but not visible to other users. On other protocols, aliases are saved only locally.</dd> 
<dt><b>Protocol</b></dt> 
<dd>A messaging service. XMPP, Zephyr, etc. are protocols. Others may call these &quot;service types,&quot; &quot;account types,&quot; &quot;services,&quot; and so on.  </dd>
</dl> <h2>BUDDY LIST</h2>
<p>The <b>Buddy List</b> window is Pidgin's main interface window. Using this window a user can see which of his/her buddies is online, away, idle, etc. The user can also add buddies to and remove buddies from the buddy list.</p>
<p>The <b>Buddy List</b> window contains a list of the user's buddies who are online and have allowed the user to be notified of their presence. The icon to the left of each buddy indicates the buddy's current status. Double clicking a buddy will open a new <b>Conversation</b> window. Right clicking will pop up a menu:</p>
<dl> 
<dt><b>Get Info</b></dt> 
<dd>Retrieves and displays information about the buddy. This information is also known as a Profile.</dd> 
<dt><b>IM</b></dt> 
<dd>Opens a new <b>Conversation</b> window to the selected buddy.</dd> 
<dt><b>Send File</b></dt> 
<dd>Sends a file to the selected buddy (only available on protocols that support file transfer).</dd> 
<dt><b>Add Buddy Pounce</b></dt> 
<dd>A Buddy Pounce is a configurable automated action to be performed when the buddy's state changes. This will open the <b>Buddy Pounce</b> dialog, which will be discussed later.</dd> 
<dt><b>View Log</b></dt> 
<dd>Pidgin is capable of automatically logging messages. These logs are either plain text files (with a .txt extension) or html files (with a .html extension) located under the <i>~/.purple/logs</i> directory. This menu command will display Pidgin's log viewer with logs loaded for that buddy or chat.</dd> 
<dt><b>Alias</b></dt> 
<dd>Create an alias for this buddy. This will show an editable text field where the buddy's name was displayed. In this field one can give this buddy an alternate, more friendly name to appear on the buddy list and in conversations. <p>For example, if a buddy's name was jsmith1281xx and his real name was 'John Q. Smith,' one could create an alias as to identify the buddy by his common name.</p> </dd>
</dl>
<p>The remainder of the menu will consist of protocol specific commands. These commands vary depending on the protocol.</p>
<dl> 
<dt><b>Status Selector</b></dt> 
<dd>At the bottom of the <b>Buddy List</b> is a status selector which allows one to change his/her status. This will be discussed further in the <b>STATUS</b> <b>MESSAGES</b> section below.  </dd>
</dl> <h2>ACCOUNT EDITOR</h2>
<p>The account editor consists of a list of accounts and information about them. It can be accessed by selecting <b>Manage</b> from the Accounts menu. Clicking <i>Delete</i> will delete the currently selected account. Clicking <i>Add</i> or <i>Modify</i> will invoke a <b>Modify Account</b> window. Here, the user can add or alter account information. When creating a new account, the user will submit a username and password. The user will also choose the protocol for the account.</p>
<p>If <i>Remember Password</i> is chosen, the password will be saved in Pidgin's <i>~/.purple/accounts.xml</i> configuration file.</p>
<p>If <i>Enabled</i> is checked in the accounts dialog, this account will follow the status currently selected in the status selector. If it is not checked, the account will always be offline.</p>
<p>Each protocol has its own specific options that can be found in the modify screen.</p>
 <h2>PREFERENCES</h2>
<p>All options take effect immediately.</p>
 <h2>Interface</h2>
<dl> 
<dt><b>Show system tray icon</b></dt> 
<dd>Specifies when to show a Pidgin icon in the notification area of the user's panel (commonly referred to as the System Tray).  </dd> 
<dt><b>Hide new IM conversations</b></dt> 
<dd>Specifies when to hide new IM messages. Messages will queue under the specified condition until shown. Clicking the Pidgin icon in the notification area or system tray will display the queued messages. An icon also appears in the buddy list's menu bar; this icon may also be used to display queued messages.  </dd> 
<dt><b>Show IMs and chats in tabbed windows</b></dt> 
<dd>When checked, this option will cause IM and chat sessions to appear in windows with multiple tabs. One tab will represent one conversation or chat. Where tabs are placed will be dictated by the preferences below.  </dd> 
<dt><b>Show close buttons on tabs</b></dt> 
<dd>When checked, this option will cause a clickable &quot;U+2715 MULTIPLICATION X&quot; unicode character to appear at the right edge of each tab. Clicking this will cause the tab to be closed.  </dd> 
<dt><b>Placement</b></dt> 
<dd>Specifies where to place tabs in the window. Some tab orientations may allow some users to fit more tabs into a single window comfortably.  </dd> 
<dt><b>New conversations</b></dt> 
<dd>Specifies under which conditions tabs are placed into existing windows or into new windows. For a single window, select <i>Last created window</i> here.  </dd>
</dl> <h2>Conversations</h2>
<dl> 
<dt><b>Enable buddy icon animation</b></dt> 
<dd>If a buddy's icon happens to be animated, this option will enable the animation, otherwise only the first frame will be displayed.  </dd> 
<dt><b>Notify buddies that you are typing to them</b></dt> 
<dd>Some protocols allow clients to tell their buddies when they are typing. This option enables this feature for protocols that supports it.  </dd> 
<dt><b>Default Formatting</b></dt> 
<dd>Allows specifying the default formatting to apply to all outgoing messages (only applicable to protocols that support formatting in messages).  </dd>
</dl> <h2>Smiley Themes</h2>
<p>Allows the user to choose between different smiley themes. The &quot;none&quot; theme will disable graphical emoticons - they will be displayed as text instead. The <b>Add</b> and <b>Remove</b> buttons may be used to install or uninstall smiley themes. Themes may also be installed by dragging and dropping them onto the list of themes.</p>
 <h2>Sounds</h2>
<dl> 
<dt><b>Method</b></dt> 
<dd>Lets the user choose between different playback methods. The user can also manually enter a command to be executed when a sound is to be played(<i>%s</i> expands to the full path to the file name).  </dd> 
<dt><b>Sounds when conversation has focus</b></dt> 
<dd>When checked, sounds will play for events in the active conversation if the window is focused. When unchecked, sounds will not play for the active conversation when the window is focused.  </dd> 
<dt><b>Enable Sounds</b></dt> 
<dd>Determines when to play sounds.  </dd> 
<dt><b>Sound Events</b></dt> 
<dd>Lets the user choose when and what sounds are to be played.  </dd>
</dl> <h2>Network</h2>
<dl> 
<dt><b>STUN server</b></dt> 
<dd>This allows specifying a server which uses the STUN protocol to determine a host's public IP address. This can be particularly useful for some protocols.  </dd> 
<dt><b>Autodetect IP address</b></dt> 
<dd>When checked, causes Pidign to attempt to determine the public IP address of the host on which Pidgin is running and disables the <b>Public IP</b> text field listed below.  </dd> 
<dt><b>Public IP</b></dt> 
<dd>If <b>Autodetect IP address</b> is disabled, this field allows manually specifying the public IP address for the host on which Pidgin is running. This is mainly useful for users with multiple network interfaces or behind NATs.  </dd> 
<dt><b>Manually specify range of ports to listen on</b></dt> 
<dd>Specify a range ports to listen on, overriding any defaults. This is sometimes useful for file transfers and Direct IM.  </dd> 
<dt><b>Proxy Server</b></dt> 
<dd>The configuration section to enable Pidgin to operate through a proxy server. Pidgin currently supports SOCKS 4/5 and HTTP proxies.  </dd>
</dl> <h2>Browser</h2>
<dl> 
<dt><b>Browser</b></dt> 
<dd>Allows the user to select Pidgin's default web browser. Firefox, Galeon, Konqueror, Mozilla, Netscape and Opera are supported natively. The user can also manually enter a command to be executed when a link is clicked (<i>%s</i> expands to the URL). For example, <i>xterm -e lynx &quot;%s&quot;</i> will open the link with lynx.  </dd> 
<dt><b>Open link in</b></dt> 
<dd>Allows the user to specify whether to use an existing window, a new tab, a new window, or to let the browser to decide what to do when calling the browser to open a link. Which options are available will depend on which browser is selected.  </dd>
</dl> <h2>Logging</h2>
<dl> 
<dt><b>Log format</b></dt> 
<dd>Specifies how to log. Pidgin supports HTML and plain text, but plugins can provide other logging methods.  </dd> 
<dt><b>Log all instant messages</b></dt> 
<dd>When enabled, all IM conversations are logged. This can be overridden on a per-conversation basis in the conversation window.  </dd> 
<dt><b>Log all chats</b></dt> 
<dd>When enabled, all chat conversations are logged. This can be overridden on a per-conversation basis in the conversation window.  </dd> 
<dt><b>Log all status changes to system log</b></dt> 
<dd>When enabled, status changes are logged.  </dd>
</dl> <h2>Status / Idle</h2>
<dl> 
<dt><b>Report idle time</b></dt> 
<dd>Determines under which conditions to report idle time. <b>Based on keyboard</b> <b>and mouse use</b> uses keyboard and mouse activity to determine idle time. <b>From last sent message</b> uses the time at which the user last sent a message in Pidgin to determine idle. <b>Never</b> disables idle reporting.  </dd> 
<dt><b>Change status when idle</b></dt> 
<dd>When enabled, this uses the <b>Minutes before becoming idle</b> and <b>Change</b> <b>status to</b> preferences described below to set status on idle.  </dd> 
<dt><b>Minutes before becoming idle</b></dt> 
<dd>Specifies how many minutes of inactivity are required before considering the user to be idle.  </dd> 
<dt><b>Change status to</b></dt> 
<dd>Specifies which &quot;primitive&quot; or &quot;saved&quot; status to use when setting status on idle.  </dd> 
<dt><b>Use status from last exit at startup</b></dt> 
<dd>If this is checked, Pidgin will remember what status was active when the user closed Pidgin and restore it at the next run. When disabled, Pidgin will always set the status selected in <b>Status to apply at startup</b> at startup.  </dd> 
<dt><b>Status to apply at startup</b></dt> 
<dd>When <b>Use status from last exit at startup</b> is disabled, this specifies which &quot;primitive&quot; or &quot;saved&quot; status to use at startup.  </dd>
</dl> <h2>CONVERSATIONS</h2>
<p>When starting a new conversation, the user is presented with the <b>Conversation</b> window. The conversation appears in the upper text box and the user types his/her message in the lower text box. Between the two is a row of options, represented by icons. Some or all buttons may not be active if the protocol does not support the specific formatting. From left to right:</p>
<dl> 
<dt><b>Font</b></dt> 
<dd>This menu provides font control options for the current conversation. Size, style, and face may be configured here.</dd> 
<dt><b>Insert</b></dt> 
<dd>This menu provides the ability to insert images, horizontal rules, and links where the protocol supports each of these features.</dd> 
<dt><b>Smile!</b></dt> 
<dd>Allows the insertion of graphical smileys via the mouse. This button shows the user a dialog with the available smileys for the current conversation.  </dd>
</dl> <h2>CHATS</h2>
<p>For protocols that allow it, <b>Chats</b> can be entered through the <i>Buddies</i> menu.</p>
<p>Additional features available in chat, depending on the protocol are:</p>
<dl> 
<dt><b>Whisper</b></dt> 
<dd>The text will appear in the chat conversation, but it will only be visible to the sender and the receiver.</dd> 
<dt><b>Invite</b></dt> 
<dd>Invite other people to join the chat room.</dd> 
<dt><b>Ignore</b></dt> 
<dd>Ignore anything said by the chosen person</dd> 
<dt><b>Set Topic</b></dt> 
<dd>Set the topic of the chat room. This is usually a brief sentence describing the nature of the chat--an explanation of the chat room's name.</dd> 
<dt><b>Private Message (IM)</b></dt> 
<dd>Send a message to a specific person in the chat. Messages sent this way will not appear in the chat window, but instead open a new IM conversation.  </dd>
</dl> <h2>STATUS MESSAGES</h2>
<p>Most protocols allow for status messages. By using status messages, a user can leave an informative message for others to see. Status and status messages are configured via the status selector at the bottom of the Buddy List window. By default the menu shown here is divided into sections for &quot;primitive&quot; status types, such as <i>Available</i>, <i>Away</i>, etc.; a few &quot;popular&quot; statuses (including &quot;transient&quot; statuses) which have been recently used, and a section which shows <b>New Status...</b> and <b>Saved</b> <b>Statuses...</b> options for more advanced status manipulation.</p>

<dl> 
<dt><b>Primitive Statuses</b></dt> 
<dd>A primitive status is a basic status supported by the protocol. Examples of primitive statuses would be Available, Away, Invisible, etc. A primitive status can be used to create a <b>Transient Status</b><b> or a </b><b>Saved Status</b>, both explained below. Essentially, primitive statuses are building blocks of more complicated statuses.  </dd> 
<dt><b>Transient Statuses</b></dt> 
<dd>When one of the statuses from the topmost section of the status selector's menu is selected, this creates a transient, or temporary, status. The status will show in the &quot;popular statuses&quot; section in the menu until it has not been used for a sufficiently long time. A transient status may also be created by selecting <i>New Status...</i> from the status selector's menu, then clicking <i>Use</i> once the user has entered the message.  </dd> 
<dt><b>Saved Statuses</b></dt> 
<dd>Saved statuses are permanent--once created, they will exist until deleted. Saved statuses are useful for statuses and status messages that will be used on a regular basis. They are also useful for creating complex statuses in which some accounts should always have a different status from others. For example, one might wish to create a status called &quot;Sleeping&quot; that has all accounts set to &quot;Away&quot;, then create another status called &quot;Working&quot; that has three accounts set to &quot;Away&quot; and another account set to &quot;Available.&quot;  </dd> 
<dt><b>New Status Window</b></dt> 
<dd>When the user selects <i>New Status...</i> from the status selector menu, Pidgin presents the user with a dialog asking for status-related information. That information is discussed below: <p><i>Title</i> - The name of the status that will appear in the status selctor's menu. If the user clicks the <i>Save</i> or <i>Save &amp; Use</i> button, this name will also be shown in the <b>Saved Status Window</b>. The title should be a short description of the status.</p> <p><i>Status</i> - The type of status being created, such as Available, Away, etc.</p> <p><i>Message</i> - The content of the status message. This is what is visible to other users. Some protocols will allow formatting in some status messages; where formatting is not supported it will be stripped to the bare text entered.</p> <p><i>Use a different status for some accounts</i> - This allows the creation of complex statuses in which some accounts' status differs from that of other accounts. To use this, the user will click the expander to the left of the text, then select individual accounts which will have a different status and/or status message. When the user selects an account, Pidgin will present another status dialog asking for a status and a message just for the selected account.</p>  </dd> 
<dt><b>Saved Status Window</b></dt> 
<dd>When the user selects <i>Saved Statuses...</i> from the status selector's menu, Pidgin presents a dialog that lists all saved statuses. &quot;Transient&quot; statuses, discussed above, are <b></b><i>NOT</i> shown here. This window provides the ability to manage saved statuses by allowing the creation, modification, and deletion of saved statuses. The <i>Use</i>, <i>Modify</i>, and <i>Delete</i> buttons here allow operation on the status selected from the list; the dd button allows creation of a new saved status, and the <i>Close</i> button closes the window.  </dd>
</dl> <h2>BUDDY POUNCE</h2>
<p>A Buddy Pounce is an automated trigger that occurs when a buddy returns to a normal state from an away state. The <b>Buddy Pounce</b> dialog box can be activated by selecting the <i>Buddy Pounce</i> option from the <b>Tools</b> menu. From this dialog, new pounces can be created with the <b>Add</b> button and existing pounces can be removed with the <b>Delete</b> button. A pounce can be set to occur on any combination of the events listed, and any combination of actions can result. If <i>Pounce</i> <i>only when my status is not Available</i> is checked, the pounce will occur only if the user is set to a non-available status, such as invisible, do not disturb, away, etc. If <i>Recurring</i> is checked, the pounce will remain until removed by the <b>Delete</b> button.</p>
 <h2>CUSTOM SMILIES</h2>
<p>Pidgin 2.5.0 introduced support for custom smilies on those protocols for which interested contributors have developed support. The custom smiley manager can be accessed by selecting <i>Smiley</i> from the <i>Tools</i> menu. From here, custom smilies may be added, edited, or deleted by clicking the <i>Add</i>, <i>Edit</i>, or <i>Delete</i> buttons, respectively.</p>
<p>During a conversation with another user, that user's custom smileys may be added to the user's own custom smiley list directly from the conversation window by right-clicking the new custom smiley and selecting <i>Add Custom</i> <i>Smiley...</i></p>
 <h2>PLUGINS</h2>
<p>Pidgin allows for dynamic loading of plugins to add extra functionality to Pidgin. See <i>plugins/HOWTO</i> or <i>http://developer.pidgin.im/wiki/CHowTo</i> for information on writing plugins.</p>
<p>The plugins dialog can be accessed by selecting <i>Plugins</i> from the <i>Tools</i> menu. Each plugin available appears in this dialog with its name, version, and a short summary of its functionality. Plugins can be enabled with the checkbox beside the name and short description. More information on the currently selected plugin is available by clicking the expander beside the text <i>Plugin Details</i>. If the selected plugin has preferences or configuration options, the <i>Configure Plugin</i> button will present the plugin's preferences dialog.</p>
 <h2>PERL</h2>
<p>Pidgin allows for plugins to be written in the perl scripting language. See <i>Perl Scripting HOWTO</i> in the Pidgin documentation for more information about perl scripting.</p>
 <h2>TCL</h2>
<p>Pidgin allows for plugins to be written in the Tcl scripting language. See <i>plugins/tcl/TCL-HOWTO</i> for more information about Tcl scripting.</p>
 <h2>D-Bus</h2>
<p>Pidgin allows for interaction via D-Bus. Currently very little documentation about this interaction exists.</p>
 <h2>FILES</h2><p> <i>/usr/bin/pidgin</i>: Pidgin's location. <br/> <i>~/.purple/blist.xml</i>: the buddy list. <br/> <i>~/.purple/accounts.xml</i>: information about the user's accounts. <br/> <i>~/.purple/pounces.xml</i>: stores the user's buddy pounces. <br/> <i>~/.purple/prefs.xml</i>: Pidgin's configuration file. <br/> <i>~/.purple/status.xml</i>: stores the user's away messages. <br/> <i>~/.purple/logs/PROTOCOL/ACCOUNT/BUDDYNAME/DATE.{html,txt}</i>: conversation logs.</p>
 <h2>DIRECTORIES</h2><p> <i>/usr/lib/pidgin/</i>: Pidgin's plugins directory. <br/> <i>/usr/lib/purple-2/</i>: libpurple's plugins directory. <br/> <i>~/.purple</i>: users' local settings <br/> <i>~/.purple/plugins/</i>: users' local plugins</p>
 <h2>BUGS</h2>
<p>The bug tracker can be reached by visiting <i>http://developer.pidgin.im/query</i></p>
<p>Before sending a bug report, please verify that you have the latest version of Pidgin. Many bugs (major and minor) are fixed at each release, and if yours is out of date, the problem may already have been solved.</p>
 <h2>PATCHES</h2>
<p>If you fix a bug in Pidgin (or otherwise enhance it), please submit a patch (using <b>mtn diff &gt; my.diff</b> against the latest version from the Monotone repository) at <i>http://developer.pidgin.im/simpleticket</i></p>
<p>You are also encouraged to drop by at <b>#pidgin</b> on <i>irc.libera.chat</i> to discuss development.</p>

 <h2>SEE ALSO</h2>
<p><i>http://pidgin.im/</i> <br/> <i>http://developer.pidgin.im/</i> <br/> <b>purple-remote</b>(1) <br/> <b><a href="/docs/linux/man/1-finch/">finch</a></b>(1)</p>
 <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but <b>WITHOUT ANY WARRANTY</b>; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02111-1301 USA</p>
 <h2>AUTHORS</h2>
<p>Pidgin's active developers are: <br/> Daniel 'datallah' Atallah (developer) <br/> Paul 'darkrain42' Aurich (developer) <br/> John 'rekkanoryo' Bailey (developer and bugmaster) <br/> Ethan 'Paco-Paco' Blanton (developer) <br/> Thomas Butter (developer) <br/> Ka-Hing Cheung (developer) <br/> Sadrul Habib Chowdhury (developer) <br/> Mark 'KingAnt' Doliner (developer) &lt;<i>thekingant@users.sourceforge.net</i>&gt; <br/> Sean Egan (developer) &lt;<i>seanegan@gmail.com</i>&gt; <br/> Casey Harkins (developer) <br/> Ivan Komarov <br/> Gary 'grim' Kramlich (developer) <br/> Richard 'rlaager' Laager (developer) &lt;<i>rlaager@pidgin.im</i>&gt; <br/> Sulabh 'sulabh_m' Mahajan (developer) <br/> Richard 'wabz' Nelson (developer) <br/> Christopher 'siege' O'Brien (developer) <br/> Bartosz Oler (developer) <br/> Etan 'deryni' Reisner (developer) <br/> Tim 'marv' Ringenbach (developer) &lt;<i>marv_sf@users.sf.net</i>&gt; <br/> Michael 'Maiku' Ruprecht (developer, voice and video) <br/> Elliott 'QuLogic' Sales de Andrade (developer) <br/> Luke 'LSchiere' Schierer (support) <br/> Megan 'Cae' Schneider (support/QA) <br/> Evan Schoenberg (developer) <br/> Kevin 'SimGuy' Stange (developer and webmaster) <br/> Will 'resiak' Thompson (developer) <br/> Stu 'nosnilmot' Tomlinson (developer) <br/> Nathan 'faceprint' Walp (developer)</p>

<p>Our crazy patch writers include: <br/> Marcus 'malu' Lundblad <br/> Dennis 'EvilDennisR' Ristuccia <br/> Peter 'fmoo' Ruibal <br/> Gabriel 'Nix' Schulhof <br/> Jorge 'Masca' Villaseñor</p>

<p>Our artists are: <br/> Hylke Bons &lt;<i>h.bons@student.rug.nl</i>&gt;</p>

<p>Our retired developers are: <br/> Herman Bloggs (win32 port) &lt;<i>herman@bluedigits.com</i>&gt; <br/> Jim Duchek &lt;<i>jim@linuxpimps.com</i>&gt; (maintainer) <br/> Rob Flynn &lt;<i>gaim@robflynn.com</i>&gt; (maintainer) <br/> Adam Fritzler (libfaim maintainer) <br/> Christian 'ChipX86' Hammond (developer &amp; webmaster) &lt;<i>chipx86@chipx86.com</i>&gt; <br/> Syd Logan (hacker and designated driver [lazy bum]) <br/> Jim Seymour (XMPP developer) <br/> Mark Spencer (original author) &lt;<i>markster@marko.net</i>&gt; <br/> Eric Warmenhoven (former lead developer) &lt;<i>eric@warmenhoven.org</i>&gt;</p>

<p>Our retired crazy patch writers include: <br/> Felipe 'shx' Contreras <br/> Decklin Foster <br/> Peter 'Bleeter' Lawler <br/> Robert 'Robot101' McQueen <br/> Benjamin Miller</p>

<p>This manpage was originally written by Dennis Ristuccia &lt;<i>dennis@dennisr.net</i>&gt;. It has been updated and largely rewritten by Sean Egan &lt;<i>seanegan@gmail.com</i>&gt;, Ben Tegarden &lt;<i>tegarden@uclink.berkeley.edu</i>&gt;, and John Bailey &lt;<i>rekkanoryo@pidgin.im</i>&gt;.</p>
