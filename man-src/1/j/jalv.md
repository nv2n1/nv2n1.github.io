---
title: "jalv(1)"
name: "jalv"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jalv/"
description: "jalv – run an LV2 plugin with a command-line interface"
---

<p><code>jalv</code> – run an LV2 plugin with a command-line interface</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>jalv</code></td> <td>[<code>-dhipstx</code>] [<code>-b</code> <var>size</var>] [<code>-c</code> <var>symbol=value</var>] [<code>-U</code> <var>ui_uri</var>] [<code>-l</code> <var>dir</var>] [<code>-n</code> <var>name</var>] <var>plugin_state</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>jalv</code> is a simple LV2 host that runs one plugin. It has several versions, this one has an interactive command-line interface.</p>
<p><code>jalv</code> has one positional argument, which can be a plugin URI, preset URI, or the path to a bundle or data file that describes one.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-b</code> <var>bytes</var></dt> 
<dd>Buffer size for communication between plugin and UI. The default value should be enough, but if there are overflows, this option can be used to allocate more space.</dd> 
<dt><code>-c</code> <var>symbol=value</var></dt> 
<dd>Set control value, for example, <code>-c</code> <var>vol=1.4</var> where “vol” is the symbol of a control port on the plugin.</dd> 
<dt><code>-d</code></dt> 
<dd>Dump communication between plugin and UI to <code>stdout</code>. Note that this may print an extreme amount of text, piping the output to a pager or file is recommended.</dd> 
<dt><code>-h</code></dt> 
<dd>Print the command line options and exit.</dd> 
<dt><code>-i</code></dt> 
<dd>Ignore input on <code>stdin</code> and run non-interactively.</dd> 
<dt><code>-l</code> <var>frames</var></dt> 
<dd>Length of an audio block.</dd> 
<dt><code>-n</code> <var>name</var></dt> 
<dd>Use the given JACK client name. Note that JACK may adjust the name if necessary unless <code>-x</code> is also given.</dd> 
<dt><code>-p</code></dt> 
<dd>Print control output changes to <code>stdout</code>.</dd> 
<dt><code>-s</code></dt> 
<dd>Show plugin UI if possible. This option only works when plugins provide a UI that uses the non-embeddable <code>showHide</code> interface. For embeddable UIs, use jalv.gtk3(1) instead.</dd> 
<dt><code>-t</code></dt> 
<dd>Print debug trace messages. This enables the “trace” LV2 log, which is used by some plugins to print debugging output. Some extra internal error messages are also enabled. Note that this may print in the audio thread, which can cause dropouts.</dd> 
<dt><code>-U</code> <var>uri</var></dt> 
<dd>Load the UI with the given URI. Usually only one suitable UI is available on a given platform, which is used by default. If there are several, this option can be used to select which is loaded.</dd> 
<dt><code>-V</code></dt> 
<dd>Print version information and exit.</dd> 
<dt><code>-x</code></dt> 
<dd>Use only the exact JACK client name given by <code>-n</code> or exit if it's unavailable.</dd>
</dl> <h2>COMMANDS</h2>
<p>The Jalv prompt supports several commands for interactive control:</p>

<dl> 
<dt><code>help</code></dt> 
<dd>Display help message.</dd> 
<dt><code>controls</code></dt> 
<dd>Print settable control values.</dd> 
<dt><code>monitors</code></dt> 
<dd>Print output control values.</dd> 
<dt><code>presets</code></dt> 
<dd>Print available presets.</dd> 
<dt><code>preset</code> <var>uri</var></dt> 
<dd>Ic preset Ar path Load and apply preset.</dd> 
<dt><code>quit</code></dt> 
<dd>Quit program.</dd> 
<dt><code>set</code> <var>index</var> <var>value</var></dt> 
<dd>Set control value by port index (a non-negative integer).</dd> 
<dt><code>set</code> <var>symbol</var> <var>value</var></dt> 
<dd>Set control value by symbol (a simple string identifier).</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><code>LV2_PATH</code></dt> 
<dd>Search path for LV2 bundles, in <code>PATH</code> format.</dd>
</dl> <h2>SEE ALSO</h2>
<p>jalv.gtk3(1), jalv.qt5(1), <a href="/docs/linux/man/1-lv2ls/">lv2ls</a>(1)</p> <h2>AUTHORS</h2>
<p><code>jalv</code> was written by David Robillard &lt;<a href="mailto:d@drobilla.net">d@drobilla.net</a>&gt;, with contributions by Robin Gareus, Hanspeter Portner, and others.</p>
