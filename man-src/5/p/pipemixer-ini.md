---
title: "pipemixer.ini(5)"
name: "pipemixer-ini"
section: "5"
letter: "p"
url: "/docs/linux/man/5-pipemixer-ini/"
description: "pipemixer.ini – configuration file for pipemixer(1)"
---

<p>pipemixer.ini – configuration file for <b>pipemixer</b>(1)</p>
 <h2>DESCRIPTION</h2>
<p>The pipemixer.ini file configures the behavior and appearance of pipemixer.</p>
<p>pipemixer will look for a configuration file in the following locations:</p>
<ul> <li><b>$XDG_CONFIG_HOME/pipemixer/pipemixer.ini</b></li> <li><b>$HOME/.config/pipemixer/pipemixer.ini</b>, if XDG_CONFIG_HOME is unset.  </li>
</ul> <h2>SECTION: main</h2>
<p>General options.</p>

<p><b>volume-step</b></p>
<p>Volume change step as percentage (1 means 1%). Default: 1.</p>
<p><b>volume-min, volume-max</b></p>
<p>Max and min volume that can be set with pipemixer. Default: 0, 150.</p>
<p><b>wraparound</b></p>
<p>Whether scrolling through nodes will continue at the top after reaching the bottom and vice versa. Default: false.</p>
<p><b>tab-order</b></p>
<p>Order of tabs in the UI. A comma-separated string of tab names to be shown. Duplicate names are not allowed. Default: playback,recording,output-devices,input-devices,cards</p>
<p><b>default-tab</b></p>
<p>Specifies which tab will be active when pipemixer starts. Default: playback</p>
 <h2>SECTION: binds</h2>
<p>Configure keybindings. Format is action=key. Each action can be bound to multiple keys. Key can be specified in several ways:</p>
<ul> <li>All printable ASCII/Unicode characters. <br/> Example: tab-next=t</li> <li>Special keys: up, down, left, right, enter, tab, backtab, space, backspace, escape. <br/> Example: tab-prev=backtab</li> <li>Arbitrary keycodes with code:N, where N is a decimal number. <br/> Example: quit=code:185  </li>
</ul>
<p><b>focus-down, focus-up, focus-first, focus-last</b></p>
<p>Navigate list of items in the current tab.</p>
<p><b>volume-up, volume-down</b></p>
<p>Adjust volume.</p>
<p><b>volume-set-N</b></p>
<p>Set volume of selected item to N%.</p>
<p><b>tab-next, tab-prev</b></p>
<p>Cycle forward/backward through tabs.</p>
<p><b>tab-playback, tab-recording, tab-input-devices, tab-output-devices, tab-cards</b></p>
<p>Switch to specific tab.</p>
<p><b>tab-N</b></p>
<p>Switch to Nth tab (1-based).</p>
<p><b>mute-toggle, mute-enable, mute-disable</b></p>
<p>Set mute state for selected item.</p>
<p><b>channel-lock-toggle, channel-lock-enable, channel-lock-disable</b></p>
<p>Set channel lock for selected item.</p>
<p><b>set-default</b></p>
<p>Set focused source or sink as default.</p>
<p><b>select-route</b></p>
<p>Show route selection menu.</p>
<p><b>select-profile</b></p>
<p>Show profile selection menu.</p>
<p><b>confirm-selection, cancel-selection</b></p>
<p>Confirm or cancel selection when in menu.</p>
<p><b>quit</b></p>
<p>Exit application.</p>
<p><b>quit-or-cancel-selection</b></p>
<p>Behaves like cancel-selection if menu is active or as quit otherwise.</p>
<p><b>unbind</b></p>
<p>Unbind a key from any action.</p>
 <h2>SECTION: interface</h2>
<p>Configure various UI elements.</p>

<p><b>bar-empty-char, bar-full-char</b></p>
<p>Characters for drawing volume bars.</p>
<p><b>routes-separator</b></p>
<p>String that separates routes on nodes that have them.</p>
<p><b>profiles-separator</b></p>
<p>String that separates profiles on devices.</p>
<p><b>border-left, border-right, border-top, border-bottom,</b> <br/> <b>border-top-left, border-top-right, border-bottom-left, border-bottom-right</b></p>
<p>Characters that make up border around each node.</p>
<p><b>volume-frame-top-left, volume-frame-top-right,</b> <br/> <b>volume-frame-bottom-left, volume-frame-bottom-right,</b> <br/> <b>volume-frame-center-left, volume-frame-center-right,</b> <br/> <b>volume-frame-mono-left, volume-frame-mono-right,</b> <br/> <b>volume-frame-focus</b></p>
<p>Characters that make up frame around per-channel volume bars.</p>
 <h2>SEE ALSO</h2>
<p><b>pipemixer</b>(1)</p>
