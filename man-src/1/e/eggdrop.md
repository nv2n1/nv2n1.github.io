---

title: "eggdrop(1)"
name: "eggdrop"
section: "1"
letter: "e"
url: "/docs/linux/man/1-eggdrop/"
description: "eggdrop – an IRC bot"
---

<p>eggdrop – an IRC bot</p> <h2>SYNOPSIS</h2>
<pre><code>eggdrop [options] [config-file]</code></pre><h2>DESCRIPTION</h2>
<p><b>Eggdrop</b> is the world's most popular Internet Relay Chat (IRC) bot; it is freely distributable under the GNU General Public License (GPL). Eggdrop is a feature-rich program designed to be easily used and expanded upon by both novice and advanced IRC users on a variety of hardware and software platforms.</p>
<p>An IRC bot is a program that sits on an IRC channel and performs automated tasks while looking just like a normal user on the channel. Some of these functions include protecting the channel from abuse, allowing privileged users to gain op or voice status, logging channel events, providing information, hosting games, etc.</p>
<p>One of the features that makes Eggdrop stand out from other bots is module and Tcl scripting support. With scripts and modules, you can make the bot perform almost any task you want. They can do anything from preventing floods to greeting users and banning advertisers from channels.</p>
<p>You can also link multiple Eggdrop bots together to form a botnet. This can allow bots to op each other securely, control floods efficiently, and even link channels across multiple IRC networks. It also allows the Eggdrops share user lists, ban lists, exempt/invite lists, and ignore lists with other bots if userfile sharing is enabled. This allows users to have the same access on every bot on your botnet. It also allows the bots to distribute tasks such as opping and banning users. See doc/BOTNET for information on setting up a botnet.</p>
<p>Eggdrop needs a config file to run. For an example, have a look at <b>eggdrop.conf</b> which is distributed with Eggdrop.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Display a list of command-line options.</dd> 
<dt><b>-n</b></dt> 
<dd>Don't background. Normally, Eggdrop will move itself into the background when you start it up, meaning you'll get another shell prompt, and you can do other things while the bot is running. With -n, you won't return to the shell prompt until the bot exits (which won't normally happen until it's killed). By default, -n will send all log entries to the console.</dd> 
<dt><b>-t</b></dt> 
<dd>Don't background, use terminal. This is just like -n, except that instead of seeing log entries, your console will simulate a DCC chat with the bot.</dd> 
<dt><b>-c</b></dt> 
<dd>Don't background, show channel info. This is just like -n, except that instead of seeing log entries, every 10 seconds your screen will clear and you will see the current channel status, sort of like &quot;top&quot;.</dd> 
<dt><b>-m</b></dt> 
<dd>Create userfile. If you don't have a userfile, this will make Eggdrop create one and give owner status to the first person that introduces himself or herself to it. You'll need to do this when you first set up your bot.</dd> 
<dt><b>-v</b></dt> 
<dd>Show version info and exit.</dd>
</dl> <h2>SIGNALS</h2>
<dl> 
<dt><b>SIGCHLD</b></dt> 
<dd>This signal is ignored by Eggdrop and can be used to determine whether it's running or not.</dd> 
<dt><b>SIGTERM</b></dt> 
<dd>By default Eggdrop will save its user and channel file and die. A script can override the default handler by registering with the EVNT bind and returning 1.</dd> 
<dt><b>SIGHUP</b></dt> 
<dd>By default Eggdrop will rehash (reload its config file). A script can override the default handler by registering with the EVNT bind and returning 1.</dd> 
<dt><b>SIGQUIT</b></dt> 
<dd>By default Eggdrop will restart. A script can override the default handler by registering with the EVNT bind and returning 1.</dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><b>EGG_LANG</b></dt> 
<dd>This variable can be set to the language in which you want Eggdrop to speak to you. It defaults to English, but Danish, Finnish, French, German, Italian and Portuguese are supported, too.</dd> 
<dt><b>EGG_LANGDIR</b></dt> 
<dd>Specifies the directory where all your language files are stored. The default is ./language.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-tclsh/">tclsh</a>(1), irc(1), ircII(1), <a href="/docs/linux/man/8-ircd/">ircd</a>(8)</p>
<p>There is extensive <b>online documentation.</b> Once you get the bot running, open a DCC chat with it, and type: <b>.help</b></p>
<p>In addition, the files in the <b>doc/</b> directory provide <b>detailed</b> <b>information</b> about how Eggdrop works and how to use it.</p> <h2>AUTHORS</h2>
<p>Written by Robey Pointer, the Eggheads Development Team and various others. See the files <b>AUTHORS</b> for a list of Eggdrop developers and major contributors, <b>THANKS</b> for a full list of Eggdrop contributors, and the <b>doc/Changes</b> files for a list of changes made to each version of Eggdrop.</p> <h2>REPORTING BUGS</h2>
<p>See <b>doc/BUG-REPORT</b>.</p>
<p>Bugs can be reported directly via GitHub at <b>https://github.com/eggheads/eggdrop/issues</b>.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1997 Robey Pointer <br/> Copyright (C) 1999 - 2025 Eggheads Development Team</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 59 Temple Place - Suite 330, Boston, MA 02111-1307, USA.</p>
