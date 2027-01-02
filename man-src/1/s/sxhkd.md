---
title: "sxhkd(1)"
name: "sxhkd"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sxhkd/"
description: "sxhkd – Simple X hotkey daemon"
---

<p>sxhkd – Simple X hotkey daemon</p> <h2>SYNOPSIS</h2>
<pre><code>sxhkd [OPTIONS] [EXTRA_CONFIG ...]</code></pre><h2>DESCRIPTION</h2>
<p>sxhkd is a simple X hotkey daemon with a powerful and compact configuration syntax.</p> <h2>OPTIONS</h2>
<p><b>-h</b></p>
<p>Print the synopsis to standard output and exit.</p>
<p><b>-v</b></p>
<p>Print the version information to standard output and exit.</p>
<p><b>-m</b> <i>COUNT</i></p>
<p>Handle the first <i>COUNT</i> mapping notify events.</p>
<p><b>-t</b> <i>TIMEOUT</i></p>
<p>Timeout in seconds for the recording of chord chains.</p>
<p><b>-c</b> <i>CONFIG_FILE</i></p>
<p>Read the main configuration from the given file.</p>
<p><b>-r</b> <i>REDIR_FILE</i></p>
<p>Redirect the commands output to the given file.</p>
<p><b>-s</b> <i>STATUS_FIFO</i></p>
<p>Output status information to the given FIFO.</p>
<p><b>-a</b> <i>ABORT_KEYSYM</i></p>
<p>Name of the keysym used for aborting chord chains.</p> <h2>BEHAVIOR</h2>
<p><b>sxhkd</b> is a daemon that listens to keyboard events and execute commands.</p>
<p>It reads its configuration file from <b>$XDG_CONFIG_HOME/sxhkd/sxhkdrc</b> by default, or from the given file if the <b>-c</b> option is used.</p>
<p>Additional configuration files can be passed as arguments.</p>
<p>If <b>sxhkd</b> receives a <i>SIGUSR1</i> (resp. <i>SIGUSR2</i>) signal, it will reload its configuration file (resp. toggle the grabbing state of all its bindings).</p>
<p>If <b>sxhkd</b> receives a <i>SIGALRM</i> signal, it will break the current chain if there is one in progress.</p>
<p>The commands are executed via <b>SHELL</b> <i>-c</i> <b>COMMAND</b> (hence you can use environment variables).</p>
<p><b>SHELL</b> will be the content of the first defined environment variable in the following list: <b>SXHKD_SHELL</b>, <b>SHELL</b>.</p>
<p><b>SXHKD_PID</b> will be automatically set to the pid of <b>sxhkd</b> in processes spawned by <b>sxhkd</b>, which may be used by the child process to send easily signals such as <i>SIGALRM</i> to the correct instance of <b>sxhkd</b>.</p>
<p>If you have a non-QWERTY keyboard or a non-standard layout configuration, you should provide a <i>COUNT</i> of <i>1</i> to the <b>-m</b> option or <i>-1</i> (interpreted as infinity) if you constantly switch from one layout to the other (<b>sxhkd</b> ignores all mapping notify events by default because the majority of those events are pointless).</p> <h2>CONFIGURATION</h2>
<p>Each line of the configuration file is interpreted as so:</p>

<p>•If it is empty or starts with #, it is ignored.</p>

<p>•If it starts with a space, it is read as a command.</p>

<p>•Otherwise, it is read as a hotkey.</p>
<p>General syntax:</p>
 <pre>HOTKEY
    [;]COMMAND
HOTKEY      := CHORD_1 ; CHORD_2 ; ... ; CHORD_n
CHORD_i     := [MODIFIERS_i +] [~][@]KEYSYM_i
MODIFIERS_i := MODIFIER_i1 + MODIFIER_i2 + ... + MODIFIER_ik</pre> <p>The valid modifier names are: <i>super</i>, <i>hyper</i>, <i>meta</i>, <i>alt</i>, <i>control</i>, <i>ctrl</i>, <i>shift</i>, <i>mode_switch</i>, <i>lock</i>, <i>mod1</i>, <i>mod2</i>, <i>mod3</i>, <i>mod4</i>, <i>mod5</i> and <i>any</i>.</p>
<p>The keysym names are given by the output of <b>xev -event keyboard</b>.</p>
<p>Hotkeys and commands can be spread across multiple lines by ending each partial line with a backslash character.</p>
<p>When multiple chords are separated by semicolons, the hotkey is a chord chain: the command will only be executed after receiving each chord of the chain in consecutive order.</p>
<p>The colon character can be used instead of the semicolon to indicate that the chord chain shall not be aborted when the chain tail is reached.</p>
<p>If a command starts with a semicolon, it will be executed synchronously, otherwise asynchronously.</p>
<p>The <i>Escape</i> key can be used to abort a chord chain.</p>
<p>If <b>@</b> is added at the beginning of the keysym, the command will be run on key release events, otherwise on key press events.</p>
<p>If <b>~</b> is added at the beginning of the keysym, the captured event will be replayed for the other clients.</p>
<p>Pointer hotkeys can be defined by using one of the following special keysym names: <i>button1</i>, <i>button2</i>, <i>button3</i>, ..., <i>button24</i>.</p>
<p>The hotkey and the command may contain sequences of the form <i>{STRING_1,...,STRING_N}</i>. Braces can be escaped with <b>\</b>.</p>
<p>In addition, the sequences can contain ranges of the form <i>A</i>-<i>Z</i> where <i>A</i> and <i>Z</i> are alphanumeric characters.</p>
<p>The underscore character represents an empty sequence element.</p> <h2>AUTHOR</h2>
<p>Bastien Dejean &lt;nihilhill at gmail.com&gt;</p> <h2>MAILING LIST</h2>
<p>sxhkd at librelist.com</p>
