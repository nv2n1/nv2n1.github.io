---
title: "catgirl(7)"
name: "catgirl"
section: "7"
letter: "c"
url: "/docs/linux/man/7-catgirl/"
description: "catgirl – IRC client"
---

<p><code>catgirl</code> – IRC client</p> <h2>DESCRIPTION</h2>
<p>catgirl(7) is a terminal IRC client.</p>
<p>Screenshot: imagine, if you will, text on a screen, next to names in a selection of colours.</p> <h3>Notable Features</h3>
<ul> <li>Tab complete: most recently seen or mentioned nicks are completed first. Commas are inserted between multiple nicks.</li> <li>Prompt: the prompt clearly shows whether input will be interpreted as a command or sent as a message.</li> <li>Split scroll: keeps the latest messages in view while scrolling.</li> <li>URL detection: recent URLs from a particular user or matching a substring can be opened or copied.</li> <li>Nick coloring: color generation based on usernames remains stable across nick changes. Mentions of users in messages are colored.</li> <li>Topic diffing: the modified portion of a channel topic change is highlighted.</li> <li>Ignore: visibility of filtered messages can be toggled.</li> <li>Security: on FreeBSD and OpenBSD, the <code>restrict</code> option enables tight sandboxing. Sandboxing is always used on OpenBSD.</li>
</ul> <h3>Non-features</h3>
<ul> <li>Dynamic configuration: all configuration happens in a simple text file or on the command line.</li> <li>Multi-network: a terminal multiplexer such as <a href="/docs/linux/man/1-screen/">screen</a>(1) or <a href="/docs/linux/man/1-tmux/">tmux</a>(1) (or just your regular terminal emulator tabs) can be used to connect <code>catgirl</code> to multiple networks.</li> <li>Reconnection: when the connection to the server is lost, <code>catgirl</code> exits. It can be run in a loop or connected to a bouncer, such as <a href="https://git.causal.agency/pounce">pounce</a>.</li> <li>CTCP: apart from <b>ACTION</b>, this protocol is useless at best and enables abuse at worst.</li> <li>Protocol coverage: IRCv3 extensions are implemented only where they contribute to the intended user experience.</li> <li>Cleartext IRC: TLS is now ubiquitous and certificates are easy to obtain.</li>
</ul> <h2>INSTALLING</h2>
<p><code>catgirl</code> requires ncurses and <b>libtls</b>, provided by either <a href="https://git.causal.agency/libretls/about">LibreTLS</a> (for OpenSSL) or by LibreSSL. It targets FreeBSD, OpenBSD, macOS and Linux. <code>catgirl</code> and <b>libtls</b> may be packaged for your system. Check the Repology pages for <a href="https://repology.org/project/catgirl/versions">catgirl</a> and <a href="https://repology.org/project/libretls/versions">libretls</a>.</p> <pre>$ ./configure
$ make all
# make install</pre> <p>Packagers are encouraged to patch in their own text macros in input.c.</p>
<p>If installing <b>libtls</b> manually to /usr/local, for example, make sure /usr/local/lib appears in /etc/ld.so.conf or /etc/ld.so.conf.d/* and be sure to run <a href="/docs/linux/man/8-ldconfig/">ldconfig</a>(8) once the library is installed. Set <code>PKG_CONFIG_PATH</code> for <code>./configure</code> to find it.</p> <pre>$ PKG_CONFIG_PATH=/usr/local/lib/pkgconfig ./configure</pre> <p>The <code>sandman</code> wrapper is provided for macOS to stop and start <code>catgirl</code> on system sleep and wake. To enable it, configure with:</p> <pre>$ ./configure --enable-sandman</pre> <h2>FILES</h2>
<dl> 
<dt>chat.h</dt> 
<dd>global state and declarations</dd> 
<dt>chat.c</dt> 
<dd>startup and event loop</dd> 
<dt>irc.c</dt> 
<dd>IRC connection and parsing</dd> 
<dt>ui.c</dt> 
<dd>curses interface</dd> 
<dt>window.c</dt> 
<dd>window management</dd> 
<dt>input.c</dt> 
<dd>input handling</dd> 
<dt>handle.c</dt> 
<dd>IRC message handling</dd> 
<dt>command.c</dt> 
<dd>command handling</dd> 
<dt>buffer.c</dt> 
<dd>line wrapping</dd> 
<dt>edit.c</dt> 
<dd>line editing</dd> 
<dt>complete.c</dt> 
<dd>tab complete</dd> 
<dt>url.c</dt> 
<dd>URL detection</dd> 
<dt>filter.c</dt> 
<dd>message filtering</dd> 
<dt>log.c</dt> 
<dd>chat logging</dd> 
<dt>config.c</dt> 
<dd>configuration parsing</dd> 
<dt>xdg.c</dt> 
<dd>XDG base directories</dd> 
<dt>sandman.m</dt> 
<dd>sleep/wake wrapper for macOS</dd>
</dl>

<dl> 
<dt>scripts/chat.tmux.conf</dt> 
<dd>example <a href="/docs/linux/man/1-tmux/">tmux</a>(1) configuration for multiple networks and automatic reconnects</dd> 
<dt>scripts/notify-send.scpt</dt> 
<dd><a href="/docs/linux/man/1-notify-send/">notify-send</a>(1) in AppleScript</dd> 
<dt>scripts/build-chroot.sh</dt> 
<dd>chroot builder for OpenBSD and FreeBSD</dd> 
<dt>scripts/chroot-prompt.sh</dt> 
<dd>name prompt wrapper for chroot</dd> 
<dt>scripts/chroot-man.sh</dt> 
<dd><a href="/docs/linux/man/1-man/">man</a>(1) implementation for chroot</dd> 
<dt>scripts/sshd_config</dt> 
<dd><a href="/docs/linux/man/8-sshd/">sshd</a>(8) configuration for public chroot</dd>
</dl> <h2>CONTRIBUTING</h2>
<p>The upstream URL of this project is ⟨<a href="https://git.causal.agency/catgirl">https://git.causal.agency/catgirl</a>⟩. Contributions in any form can be sent to &lt;<a href="mailto:list+catgirl@causal.agency">list+catgirl@causal.agency</a>&gt;. For sending patches by email, see ⟨<a href="https://git-send-email.io">https://git-send-email.io</a>⟩. Mailing list archives are available at ⟨<a href="https://causal.agency/list/catgirl.html">https://causal.agency/list/catgirl.html</a>⟩.</p>
<p>Monetary contributions can be <a href="https://liberapay.com/june/donate">donated via Liberapay</a>.</p> <h2>SEE ALSO</h2>
<p>catgirl(1), sandman(1)</p>
<p>IRC bouncer: <a href="https://git.causal.agency/pounce">pounce</a></p>
<p><cite>June McEnroe, IRC Suite, <a href="https://text.causal.agency/010-irc-suite.txt">https://text.causal.agency/010-irc-suite.txt</a>, June 19, 2020.</cite></p>
