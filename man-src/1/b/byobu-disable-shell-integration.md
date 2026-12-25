---
title: "byobu-disable-shell-integration(1)"
name: "byobu-disable-shell-integration"
section: "1"
letter: "b"
url: "/docs/linux/man/1-byobu-disable-shell-integration/"
description: "byobu-enable-shell-integration, byobu-disable-shell-integration – add and remove OSC 133 semantic-prompt markers and OSC 8 hyperlink support in your shell configuration"
---

<p>byobu-enable-shell-integration, byobu-disable-shell-integration – add and remove OSC 133 semantic-prompt markers and OSC 8 hyperlink support in your shell configuration</p>
 <h2>SYNOPSIS</h2>
<p>byobu-enable-shell-integration</p><dl> 
<dt><b>byobu-disable-shell-integration</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p>Byobu can emit OSC 133 semantic-prompt markers: escape sequences marking where a prompt starts, where a prompt ends and command input begins, where a command's output starts, and where a command finishes (with its exit code). This is the same protocol iTerm2, Kitty, Ghostty, VS Code, and Warp already use for jump-to-previous-prompt navigation and command-output selection; any terminal or tool that understands OSC 133 can locate prompts and command boundaries precisely instead of guessing from rendered text.</p>
<p>This same toggle also aliases <b>ls</b> to pass <b>--hyperlink=auto</b>, so file names it prints become OSC 8 hyperlinks — which Trustmux's own PWA, and any other OSC-8-aware terminal, render as clickable. Bundled into this one on/off switch for now rather than a separate opt-in. The alias is skipped if <b>ls</b> is already aliased (your own alias is left alone), or if the installed <b>ls</b> doesn't understand <b>--hyperlink</b> (GNU coreutils 9.4 or later; not BSD/macOS <b>ls</b>, and not older coreutils).</p>
<p>This is off by default. <b>byobu-enable-shell-integration</b> adds one line to <i>~/.bashrc</i> (for bash) or <i>~/.zshrc</i> (for zsh), sourcing the marker-emitting and hyperlink-alias logic. It layers onto whatever prompt you already have — byobu's own colorized prompt from <b><a href="/docs/linux/man/1-byobu-enable-prompt/">byobu-enable-prompt</a></b>(1), a framework like oh-my-zsh or starship, or a plain unconfigured prompt — rather than replacing it.</p>
<p>You can safely remove the line from your shell configuration file yourself; it ends in <b>#byobu-shell-integration#</b>.</p>
<p><b>byobu-disable-shell-integration</b> removes that line.</p>
<p>Only bash and zsh are supported. Running <b>byobu-enable-shell-integration</b> under any other shell prints an error and does nothing.</p>
 <h2>SEE ALSO</h2>
<dl> 
<dt><b><a href="/docs/linux/man/1-bash/">bash</a></b>(1), <b><a href="/docs/linux/man/1-zsh/">zsh</a></b>(1), <b><a href="/docs/linux/man/1-byobu-enable-prompt/">byobu-enable-prompt</a></b>(1)</dt> 
 
<dt><i>https://byobu.org</i></dt> 

</dl> <h2>AUTHOR</h2>
<p>This manpage and the utility were written by Dustin Kirkland &lt;kirkland@byobu.org&gt; for Ubuntu systems (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 3 published by the Free Software Foundation.</p>
<p>The complete text of the GNU General Public License can be found in <i>/usr/share/common-licenses/GPL</i> on Debian/Ubuntu systems, or in <i>/usr/share/doc/fedora-release-*/GPL</i> on Fedora systems, or on the web at <i>http://www.gnu.org/licenses/gpl.txt</i>.</p>
