---
title: "profanity(1)"
name: "profanity"
section: "1"
letter: "p"
url: "/docs/linux/man/1-profanity/"
description: "Profanity – a simple console based XMPP chat client."
---

<p>Profanity – a simple console based XMPP chat client.</p> <h2>SYNOPSIS</h2>
<pre><code>profanity [-vh] [-l level] [-a account]</code></pre><h2>DESCRIPTION</h2>
<p><b>Profanity</b> is a simple lightweight console based XMPP chat client. Its emphasis is on having a simple and configurable command driven UI, see the homepage at: <br/>
</p>
<p>&lt;https://profanity-im.github.io&gt;</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v, --version</b></dt> 
<dd>Show version and build information.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Show help on command line arguments.</dd> 
<dt><b>-a, --account </b><i>ACCOUNT</i></dt> 
<dd>Auto connect to an account on startup, <i>ACCOUNT</i> must be an existing account.</dd> 
<dt><b>-c, --config</b></dt> 
<dd>Use an alternative config file.</dd> 
<dt><b>-l, --log </b><i>LEVEL</i></dt> 
<dd>Set the logging level, <i>LEVEL</i> may be set to DEBUG, INFO (the default), WARN or ERROR.</dd> 
<dt><b>-f, --logfile</b></dt> 
<dd>Specify a different logfile</dd> 
<dt><b>-r, --cmd</b></dt> 
<dd>Specify the commands that should be run right after starting up. This can be given multiple times, e.g. <pre>profanity --cmd /foo --cmd &quot;/sleep 10&quot; --cmd /quit
    </pre> </dd> 
<dt><b>-t, --theme </b><i>THEME</i></dt> 
<dd>Specify which theme to use. <i>THEME</i> must be one of the themes installed in $XDG_CONFIG_HOME/profanity/themes</dd>
</dl> <h2>KEYBINDINGS</h2>
<dl> 
<dt><b>Tab</b>,<b> Shift+Tab</b></dt> 
<dd>Tab completion next, previous. Works for commands, nicks and quotes (when input line starts with <b>&gt;</b>).</dd> 
<dt><b>ALT+1..Alt-0</b> or <b>F1..F10</b></dt> 
<dd>Choose window 1..10.</dd> 
<dt><b>ALT+q..Alt-p</b> (in QWERTY layout)</dt> 
<dd>Choose window 11..20.</dd> 
<dt><b>ALT+LEFT</b></dt> 
<dd>Choose previous chat window.</dd> 
<dt><b>ALT+RIGHT</b></dt> 
<dd>Choose next chat window.</dd> 
<dt><b>PAGEUP</b></dt> 
<dd>Page the active window up.</dd> 
<dt><b>PAGEDOWN</b></dt> 
<dd>Page the active window down.</dd> 
<dt><b>ALT+PAGEUP</b></dt> 
<dd>Page the occupants or roster panel up.</dd> 
<dt><b>ALT+PAGEDOWN</b></dt> 
<dd>Page the occupants or roster panel down.</dd> 
<dt><b>ALT+UP</b><i> or </i><b>ALT+WHEEL</b><i>UP</i></dt> 
<dd>Scroll up. Note: limited support for scrolling with mouse wheel, please, get in touch with devs if you know how to add support for other terminals.</dd> 
<dt><b>ALT+DOWN</b><i> or </i><b>ALT+WHEEL</b><i>DOWN</i></dt> 
<dd>Scroll down. See note above.</dd> 
<dt><b>ALT+a</b></dt> 
<dd>Jump to the next unread window.</dd> 
<dt><b>ALT+v</b></dt> 
<dd>Mark current window for later reading with an attention flag.</dd> 
<dt><b>ALT+m</b></dt> 
<dd>Switch between windows marked with the attention flag.</dd> 
<dt><b>ALT+ENTER</b></dt> 
<dd>Add newline character without sending a message/command.</dd> 
<dt><b>ALT+c</b></dt> 
<dd>Run external editor (see <b>profanity-editor</b>(1)) for current input line.</dd> 
<dt><b>CTRL+DOWN</b></dt> 
<dd>Store current input line in history but do not execute it.</dd>
</dl>
<p><i>Note:</i> Profanity is using GNU Readline library to handle input so default configuration file <i>~/.inputrc</i> affects operation. In addition to that <i>$XDG_CONFIG_HOME/profanity/inputrc</i> is read after all default keybindigs are set so one can override or add settings there. For reference, see Readline documentation: <i>info readline &quot;Command Line Editing&quot; &quot;Readline Init File&quot; &quot;Readline Init File Syntax&quot;</i> and the list of available Profanity commands in <i>inputwin.c</i>. Standard Readline keybindings are supported, including <b>C-r</b> for interactive history search and <b>C-x C-r</b> for reloading inputrc without restart.</p> <h2>USING PROFANITY</h2>
<p>The first step is to connect to an XMPP Server. The <b>/connect</b> and <b>/account</b> command can be used to setup the XMPP accounts within profanity (see <b>profanity-connect</b>(1) and <b>profanity-account</b>(1)) with an existing XMPP Account. The <b>/register</b> command can be used to register an account on a server. <b>profanity-register</b>(1) Use the <b>/help commands connection</b> command in profanity to display more commands for managing your connection.</p>
<p>The roster is your address book. By default, your roster will be shown in &quot;window 1&quot; which is the profanity <b>/console</b>. It's possible to <b>/roster hide</b> and to <b>/roster show</b> the address book in the profanity console. Buddies can be added via <b>/roster add JID</b>.</p>
<p>To see the online status of your contacts, the <b>/sub</b> command can be used to manage subscriptions to the presence of contacts. <b>/sub request</b> will send a request. <b>/sub allow</b> is used to approve a contact's subscription request. Use <b>/help commands roster</b> to get a list of commands which can be used to manage your roster.</p>
<p>Open chat windows can been shown by <b>/wins</b> command. Jumping to a window can be done via <b>/win NUMBER</b> or <b>/win JID</b>. profanity supports autocompletion with TAB-Key. The <b>/msg</b> command can be used to start a chat with your contact. Groupchats can be joined with the <b>/join</b> command or managed within the account's bookmark.</p>
<p>If the group chat is stored in the bookmarks, the group chat can be set to auto-join. If the auto-join is switched off, use <b>/bookmark join</b> to join the group chat. The <b>/sendfile</b> and <b>/url</b> command can be used to share and download files. Enter &gt; and press the TAB key to quote an existing message in the chat window.</p>
<p>The user guide can be found at &lt;https://profanity-im.github.io/userguide.html&gt;.</p> <h2>ENCRYPTION</h2>
<p>Profanity supports various kinds of encryption: OMEMO, OTR, PGP, OX. You can only enable one of them per correspondent at a time.</p>
<dl> 
<dt><b>OMEMO</b></dt> 
<dd>OMEMO (/omemo) is defined in XEP-0384. It uses an implementation of the Signal protocol for key management and to synchronize messages among different clients. It works even when other clients are offline. And offers Perfect Forward Secrecy and Plausible deniability. Servers need to support PEP (XEP-0163). We implement the &quot;siacs&quot; version of OMEMO. Version 0.3.0, which is currently the widest adopted option. OMEMO is the only encryption option in Profanity that also supports encryption for MUCs (XEP-0045) and file transfer via HTTP upload (XEP-0363).</dd> 
<dt><b>OTR</b></dt> 
<dd>OTR (/otr) is defined in XEP-0364. It uses a combination of the AES symmetric-key algorithm, the Diffie–Hellman key exchange, and the SHA-1 hash function. It offers deniable authentication and Perfect Forward Secrecy. To initialize a session both clients need to be online at the same time. A session is between two clients, so multiclient chats are not working. Which is a feature not a bug. OTR does by design not work for MUCs.</dd> 
<dt><b>OpenPGP</b></dt> 
<dd>OpenPGP (/pgp) is defined in XEP-0027. Is uses a public and secret key. It is also known as Legacy OpenPGP and has been deprecated. It doesn't provide protection against replay attacks. MUCs and file transfer via HTTP upload are not specified and thus not supported.</dd> 
<dt><b>OX</b></dt> 
<dd>OX (/ox) is defined in XEP-0373 and XEP-0374. It's a more modern way to use OpenPGP on XMPP and tries to fix the shortcomings of legacy XEP-0027. Servers need to support PEP (XEP-0163). MUCs and file transfer via HTTP upload are not specified and thus not supported.</dd> 
<dt><b>DETAILS</b></dt> 
<dd>For more details read the relevant XEPs and look at the overview at &lt;https://wiki.xmpp.org/web/XMPP_E2E_Security&gt;</dd>
</dl> <h2>TERMINOLOGY</h2>
<p>There is some XMPP specific terminology that might be unknown for fresh users. We will try to describe them here since they are often references in the help and man pages.</p>
<dl> 
<dt><b>JID</b></dt> 
<dd>Stands for Jabber ID. It refers to an XMPP address. Historically XMPP was also known as Jabber.</dd> 
<dt><b>MAM</b></dt> 
<dd>Stands for Message Archive Management (XEP-0313) and describes the ability to store messages on the server and retrieve them later.</dd> 
<dt><b>MUC</b></dt> 
<dd>Stands for Mutli-User Chats (XEP-0045) and are also called, groups, group chats, chatrooms or conferences.</dd> 
<dt><b>Roster</b></dt> 
<dd>The roster is your contact list. By default displayed at the right side on the console window. See RFC6121.</dd> 
<dt><b>XEP</b></dt> 
<dd>XMPP is an extendable protocol. There are core features and optional features described in XMPP Extension Protocols, short XEPs.</dd>
</dl>
<p>There are various kind of messages.</p>
<dl> 
<dt>1:1 messages are regular messages from one party to another party, from one JID to the other JID. Often you have the other party added to your roster.</dt> 
 
<dt>MUC messages are messages from one party to a group chat.</dt> 
 
<dt>MUC PM (MUC private message) are messages from one party to another party which are in the same group chat. You might not have the JID of this person in your roster or don't know their JID at all. Communication is done over the MUC via the nick. Only the two parties can see the message. In the Android client Conversations this is displayed as &quot;whispering&quot;. If a user leaves a MUC another user can join the MUC with the same nick unless the nick is registered. Which often isn't the case.</dt> 

</dl> <h2>SEE ALSO</h2>
<p><b>Profanity</b> itself has a lot of built-in help. Check the <i>/help</i> command for more information. Type &quot;/help help&quot; for information on how to use help itself. Profanity ships with one man page for each built-in command, e.g. there is <b>profanity-account</b>(1) for <i>/account</i>.</p> <h2>CONFIGURATION</h2>
<p>Configuration for <b>Profanity</b> is stored in <i>$XDG_CONFIG_HOME/profanity/profrc</i> , details on commands for configuring Profanity can be found at &lt;https://profanity-im.github.io/reference.html&gt; or the respective built-in help or man pages.</p> <h2>BUGS</h2>
<p>Bugs can either be reported by raising an issue at the Github issue tracker: <br/>
</p>
<p>&lt;https://github.com/profanity-im/profanity/issues&gt; <br/>
</p>
<p>or to the mailing list at: <br/>
</p>
<p>&lt;https://lists.posteo.de/listinfo/profanity&gt; <br/>
</p> <h2>LICENSE</h2>
<p>Copyright (C) 2012 - 2019 James Booth &lt;boothj5web@gmail.com&gt;. Copyright (C) 2019 - 2026 Michael Vetter &lt;jubalh@iodoru.org&gt;. License GPLv3+: GNU GPL version 3 or later &lt;https://www.gnu.org/licenses/gpl.html&gt; This is free software; you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>AUTHORS/CREDITS</h2>
<p><b>Profanity</b> was created by James Booth <b>&lt;boothj5web@gmail.com&gt;</b> with many contributions from others, see the full list at: &lt;https://github.com/profanity-im/profanity/graphs/contributors&gt;</p>
