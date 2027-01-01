---
title: "POE::Component::IRC::Plugin::Logger(3)"
name: "poe-component-irc-plugin-logger"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-component-irc-plugin-logger/"
description: "POE::Component::IRC::Plugin::Logger – A PoCo-IRC plugin which logs public, private, and DCC chat messages to disk"
---

<p>POE::Component::IRC::Plugin::Logger – A PoCo-IRC plugin which logs public, private, and DCC chat messages to disk</p> <h2>SYNOPSIS</h2>
<pre><code> use POE::Component::IRC::Plugin::Logger;
 $irc-&gt;plugin_add('Logger', POE::Component::IRC::Plugin::Logger-&gt;new(
     Path    =&gt; '/home/me/irclogs',
     DCC     =&gt; 0,
     Private =&gt; 0,
     Public  =&gt; 1,
 ));</code></pre><h2>DESCRIPTION</h2>
<p>POE::Component::IRC::Plugin::Logger is a POE::Component::IRC plugin. It logs messages and CTCP ACTIONs to either <i>#some_channel.log</i> or <i>some_nickname.log</i> in the supplied path. In the case of DCC chats, a '=' is prepended to the nickname (like in irssi).</p>
<p>The plugin tries to detect UTF-8 encoding of every message or else falls back to CP1252, like irssi (and, supposedly, mIRC) does by default. Resulting log files will be UTF-8 encoded. The default log format is similar to xchat's, except that it's sane and parsable.</p>
<p>This plugin requires the IRC component to be POE::Component::IRC::State or a subclass thereof. It also requires a POE::Component::IRC::Plugin::BotTraffic to be in the plugin pipeline. It will be added automatically if it is not present.</p> <h2>METHODS</h2> <h3>&quot;new&quot;</h3>
<p>Arguments:</p>
<p><b>'Path'</b>, the place where you want the logs saved.</p>
<p><b>'Private'</b>, whether or not to log private messages. Defaults to 1.</p>
<p><b>'Public'</b>, whether or not to log public messages. Defaults to 1.</p>
<p><b>'DCC'</b>, whether or not to log DCC chats. Defaults to 1.</p>
<p><b>'Notices'</b>, whether or not to log NOTICEs. Defaults to 0.</p>
<p><b>'Sort_by_date'</b>, whether or not to split log files by date, i.e. <i>#channel/YYYY-MM-DD.log</i> instead of <i>#channel.log</i>. If enabled, the date will be omitted from the timestamp. Defaults to 0.</p>
<p><b>'Strip_color'</b>, whether or not to strip all color codes from messages. Defaults to 0.</p>
<p><b>'Strip_formatting'</b>, whether or not to strip all formatting codes from messages. Defaults to 0.</p>
<p><b>'Restricted'</b>, set this to 1 if you want all directories/files to be created without read permissions for other users (i.e. 700 for dirs and 600 for files). Defaults to 1.</p>
<p><b>'Format'</b>, a hash reference representing the log format, if you want to define your own. See the source for details.</p>
<p><b>'Log_sub'</b>, a subroutine reference which can be used to override the file logging. Use this if you want to store logs in a database instead, for example. It will be called with 3 arguments: the context (a channel name or nickname), a type (e.g. 'privmsg' or '+b', and any arguments to that type. You can make use &quot;default_format&quot; to create logs that match the default log format. <b>Note:</b> You must take care of handling date/time and stripping colors/formatting codes yourself.</p>
<p>Returns a plugin object suitable for feeding to POE::Component::IRC's &quot;plugin_add&quot; method.</p> <h3>&quot;default_format&quot;</h3>
<p>Returns a hash reference of type/subroutine pairs, for formatting logs according to the default log format.</p> <h2>AUTHOR</h2>
<p>Hinrik Örn Sigurðsson, hinrik.sig@gmail.com</p>
