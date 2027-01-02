---
title: "rofi-keys(5)"
name: "rofi-keys"
section: "5"
letter: "r"
url: "/docs/linux/man/5-rofi-keys/"
description: "rofi keys – Rofi Key and Mouse bindings"
---

<p><b>rofi keys</b> - Rofi Key and Mouse bindings</p> <h2>DESCRIPTION</h2>
<p><b>rofi</b> supports overriding of any of it key and mouse binding.</p> <h2>Setting binding</h2>
<p>Bindings can be done on the commandline (-{bindingname}):</p>
<dl> 
 
<dd> <pre>rofi -show run -kb-accept-entry 'Control+Shift+space'
    </pre> </dd>
</dl>
<p>or via the configuration file:</p>
<dl> 
 
<dd> <pre>configuration {
  kb-accept-entry: &quot;Control+Shift+space&quot;;
}
    </pre> </dd>
</dl>
<p>The key can be set by its name (see above) or its keycode:</p>
<dl> 
 
<dd> <pre>configuration {
  kb-accept-entry: &quot;Control+Shift+[65]&quot;;
}
    </pre> </dd>
</dl>
<p>An easy way to look up keycode is <a href="/docs/linux/man/1-xev/">xev</a>(1).</p>
<p>Multiple keys can be specified for an action as a comma separated list:</p>
<dl> 
 
<dd> <pre>configuration {
  kb-accept-entry: &quot;Control+Shift+space,Return&quot;;
}
    </pre> </dd>
</dl>
<p>By Default <b>rofi</b> reacts on pressing, to act on the release of all keys prepend the binding with <b>!</b>:</p>
<dl> 
 
<dd> <pre>configuration {
  kb-accept-entry: &quot;!Control+Shift+space,Return&quot;;
}
    </pre> </dd>
</dl> <h2>Unsetting a binding</h2>
<p>To unset a binding, pass an empty string.</p>
<dl> 
 
<dd> <pre>configuration {
  kb-clear-line: &quot;&quot;;
}
    </pre> </dd>
</dl> <h2>Keyboard Bindings</h2>
<dl> 
<dt><b>kb-primary-paste</b></dt> 
<dd>Paste primary selection</dd>
</dl> <p>Default: Control+V,Shift+Insert</p> <dl> 
<dt><b>kb-secondary-paste</b></dt> 
<dd>Paste clipboard</dd>
</dl> <p>Default: Control+v,Insert</p> <dl> 
<dt><b>kb-secondary-copy</b></dt> 
<dd>Copy current selection to clipboard</dd>
</dl> <p>Default: Control+c</p> <dl> 
<dt><b>kb-clear-line</b></dt> 
<dd>Clear input line</dd>
</dl> <p>Default: Control+w</p> <dl> 
<dt><b>kb-move-front</b></dt> 
<dd>Beginning of line</dd>
</dl> <p>Default: Control+a</p> <dl> 
<dt><b>kb-move-end</b></dt> 
<dd>End of line</dd>
</dl> <p>Default: Control+e</p> <dl> 
<dt><b>kb-move-word-back</b></dt> 
<dd>Move back one word</dd>
</dl> <p>Default: Alt+b,Control+Left</p> <dl> 
<dt><b>kb-move-word-forward</b></dt> 
<dd>Move forward one word</dd>
</dl> <p>Default: Alt+f,Control+Right</p> <dl> 
<dt><b>kb-move-char-back</b></dt> 
<dd>Move back one char</dd>
</dl> <p>Default: Left,Control+b</p> <dl> 
<dt><b>kb-move-char-forward</b></dt> 
<dd>Move forward one char</dd>
</dl> <p>Default: Right,Control+f</p> <dl> 
<dt><b>kb-remove-word-back</b></dt> 
<dd>Delete previous word</dd>
</dl> <p>Default: Control+Alt+h,Control+BackSpace</p> <dl> 
<dt><b>kb-remove-word-forward</b></dt> 
<dd>Delete next word</dd>
</dl> <p>Default: Control+Alt+d</p> <dl> 
<dt><b>kb-remove-char-forward</b></dt> 
<dd>Delete next char</dd>
</dl> <p>Default: Delete,Control+d</p> <dl> 
<dt><b>kb-remove-char-back</b></dt> 
<dd>Delete previous char</dd>
</dl> <p>Default: BackSpace,Shift+BackSpace,Control+h</p> <dl> 
<dt><b>kb-remove-to-eol</b></dt> 
<dd>Delete till the end of line</dd>
</dl> <p>Default: Control+k</p> <dl> 
<dt><b>kb-remove-to-sol</b></dt> 
<dd>Delete till the start of line</dd>
</dl> <p>Default: Control+u</p> <dl> 
<dt><b>kb-accept-entry</b></dt> 
<dd>Accept entry</dd>
</dl> <p>Default: Control+j,Control+m,Return,KP_Enter</p> <dl> 
<dt><b>kb-accept-custom</b></dt> 
<dd>Use entered text as command (in ssh/run modes)</dd>
</dl> <p>Default: Control+Return</p> <dl> 
<dt><b>kb-accept-custom-alt</b></dt> 
<dd>Use entered text as command (in ssh/run modes)</dd>
</dl> <p>Default: Control+Shift+Return</p> <dl> 
<dt><b>kb-accept-alt</b></dt> 
<dd>Use alternate accept command.</dd>
</dl> <p>Default: Shift+Return</p> <dl> 
<dt><b>kb-delete-entry</b></dt> 
<dd>Delete entry from history</dd>
</dl> <p>Default: Shift+Delete</p> <dl> 
<dt><b>kb-mode-next</b></dt> 
<dd>Switch to the next mode.</dd>
</dl> <p>Default: Shift+Right,Control+Tab</p> <dl> 
<dt><b>kb-mode-previous</b></dt> 
<dd>Switch to the previous mode.</dd>
</dl> <p>Default: Shift+Left,Control+ISO_Left_Tab</p> <dl> 
<dt><b>kb-mode-complete</b></dt> 
<dd>Start completion for mode.</dd>
</dl> <p>Default: Control+l</p> <dl> 
<dt><b>kb-row-left</b></dt> 
<dd>Go to the previous column</dd>
</dl> <p>Default: Control+Page_Up</p> <dl> 
<dt><b>kb-row-right</b></dt> 
<dd>Go to the next column</dd>
</dl> <p>Default: Control+Page_Down</p> <dl> 
<dt><b>kb-row-up</b></dt> 
<dd>Select previous entry</dd>
</dl> <p>Default: Up,Control+p</p> <dl> 
<dt><b>kb-row-down</b></dt> 
<dd>Select next entry</dd>
</dl> <p>Default: Down,Control+n</p> <dl> 
<dt><b>kb-row-tab</b></dt> 
<dd>Go to next row, if one left, accept it, if no left next mode.</dd>
</dl> <p>Default:</p> <dl> 
<dt><b>kb-element-next</b></dt> 
<dd>Go to next row.</dd>
</dl> <p>Default: Tab</p> <dl> 
<dt><b>kb-element-prev</b></dt> 
<dd>Go to previous row.</dd>
</dl> <p>Default: ISO_Left_Tab</p> <dl> 
<dt><b>kb-page-prev</b></dt> 
<dd>Go to the previous page</dd>
</dl> <p>Default: Page_Up</p> <dl> 
<dt><b>kb-page-next</b></dt> 
<dd>Go to the next page</dd>
</dl> <p>Default: Page_Down</p> <dl> 
<dt><b>kb-row-first</b></dt> 
<dd>Go to the first entry</dd>
</dl> <p>Default: Home,KP_Home</p> <dl> 
<dt><b>kb-row-last</b></dt> 
<dd>Go to the last entry</dd>
</dl> <p>Default: End,KP_End</p> <dl> 
<dt><b>kb-row-select</b></dt> 
<dd>Set selected item as input text</dd>
</dl> <p>Default: Control+space</p> <dl> 
<dt><b>kb-screenshot</b></dt> 
<dd>Take a screenshot of the rofi window</dd>
</dl> <p>Default: Alt+S</p> <dl> 
<dt><b>kb-ellipsize</b></dt> 
<dd>Toggle between ellipsize modes for displayed data</dd>
</dl> <p>Default: Alt+period</p> <dl> 
<dt><b>kb-toggle-case-sensitivity</b></dt> 
<dd>Toggle case sensitivity</dd>
</dl> <p>Default: grave,dead_grave</p> <dl> 
<dt><b>kb-toggle-sort</b></dt> 
<dd>Toggle filtered menu sort</dd>
</dl> <p>Default: Alt+grave</p> <dl> 
<dt><b>kb-cancel</b></dt> 
<dd>Quit rofi</dd>
</dl> <p>Default: Escape,Control+g,Control+bracketleft</p> <dl> 
<dt><b>kb-custom-1</b></dt> 
<dd>Custom keybinding 1</dd>
</dl> <p>Default: Alt+1</p> <dl> 
<dt><b>kb-custom-2</b></dt> 
<dd>Custom keybinding 2</dd>
</dl> <p>Default: Alt+2</p> <dl> 
<dt><b>kb-custom-3</b></dt> 
<dd>Custom keybinding 3</dd>
</dl> <p>Default: Alt+3</p> <dl> 
<dt><b>kb-custom-4</b></dt> 
<dd>Custom keybinding 4</dd>
</dl> <p>Default: Alt+4</p> <dl> 
<dt><b>kb-custom-5</b></dt> 
<dd>Custom Keybinding 5</dd>
</dl> <p>Default: Alt+5</p> <dl> 
<dt><b>kb-custom-6</b></dt> 
<dd>Custom keybinding 6</dd>
</dl> <p>Default: Alt+6</p> <dl> 
<dt><b>kb-custom-7</b></dt> 
<dd>Custom Keybinding 7</dd>
</dl> <p>Default: Alt+7</p> <dl> 
<dt><b>kb-custom-8</b></dt> 
<dd>Custom keybinding 8</dd>
</dl> <p>Default: Alt+8</p> <dl> 
<dt><b>kb-custom-9</b></dt> 
<dd>Custom keybinding 9</dd>
</dl> <p>Default: Alt+9</p> <dl> 
<dt><b>kb-custom-10</b></dt> 
<dd>Custom keybinding 10</dd>
</dl> <p>Default: Alt+0</p> <dl> 
<dt><b>kb-custom-11</b></dt> 
<dd>Custom keybinding 11</dd>
</dl> <p>Default: Alt+exclam</p> <dl> 
<dt><b>kb-custom-12</b></dt> 
<dd>Custom keybinding 12</dd>
</dl> <p>Default: Alt+at</p> <dl> 
<dt><b>kb-custom-13</b></dt> 
<dd>Custom keybinding 13</dd>
</dl> <p>Default: Alt+numbersign</p> <dl> 
<dt><b>kb-custom-14</b></dt> 
<dd>Custom keybinding 14</dd>
</dl> <p>Default: Alt+dollar</p> <dl> 
<dt><b>kb-custom-15</b></dt> 
<dd>Custom keybinding 15</dd>
</dl> <p>Default: Alt+percent</p> <dl> 
<dt><b>kb-custom-16</b></dt> 
<dd>Custom keybinding 16</dd>
</dl> <p>Default: Alt+dead_circumflex</p> <dl> 
<dt><b>kb-custom-17</b></dt> 
<dd>Custom keybinding 17</dd>
</dl> <p>Default: Alt+ampersand</p> <dl> 
<dt><b>kb-custom-18</b></dt> 
<dd>Custom keybinding 18</dd>
</dl> <p>Default: Alt+asterisk</p> <dl> 
<dt><b>kb-custom-19</b></dt> 
<dd>Custom Keybinding 19</dd>
</dl> <p>Default: Alt+parenleft</p> <dl> 
<dt><b>kb-select-1</b></dt> 
<dd>Select row 1</dd>
</dl> <p>Default: Super+1</p> <dl> 
<dt><b>kb-select-2</b></dt> 
<dd>Select row 2</dd>
</dl> <p>Default: Super+2</p> <dl> 
<dt><b>kb-select-3</b></dt> 
<dd>Select row 3</dd>
</dl> <p>Default: Super+3</p> <dl> 
<dt><b>kb-select-4</b></dt> 
<dd>Select row 4</dd>
</dl> <p>Default: Super+4</p> <dl> 
<dt><b>kb-select-5</b></dt> 
<dd>Select row 5</dd>
</dl> <p>Default: Super+5</p> <dl> 
<dt><b>kb-select-6</b></dt> 
<dd>Select row 6</dd>
</dl> <p>Default: Super+6</p> <dl> 
<dt><b>kb-select-7</b></dt> 
<dd>Select row 7</dd>
</dl> <p>Default: Super+7</p> <dl> 
<dt><b>kb-select-8</b></dt> 
<dd>Select row 8</dd>
</dl> <p>Default: Super+8</p> <dl> 
<dt><b>kb-select-9</b></dt> 
<dd>Select row 9</dd>
</dl> <p>Default: Super+9</p> <dl> 
<dt><b>kb-select-10</b></dt> 
<dd>Select row 10</dd>
</dl> <p>Default: Super+0</p> <dl> 
<dt><b>kb-entry-history-up</b></dt> 
<dd>Go up in the entry history.</dd>
</dl> <p>Default: Control+Up</p> <dl> 
<dt><b>kb-entry-history-down</b></dt> 
<dd>Go down in the entry history.</dd>
</dl> <p>Default: Control+Down</p> <dl> 
<dt><b>kb-matcher-up</b></dt> 
<dd>Select the next matcher.</dd>
</dl> <p>Default: Super+equal</p> <dl> 
<dt><b>kb-matcher-down</b></dt> 
<dd>Select the previous matcher.</dd>
</dl> <p>Default: Super+minus</p> <h2>Mouse Bindings</h2>
<dl> 
<dt><b>ml-row-left</b></dt> 
<dd>Go to the previous column</dd>
</dl> <p>Default: ScrollLeft</p> <dl> 
<dt><b>ml-row-right</b></dt> 
<dd>Go to the next column</dd>
</dl> <p>Default: ScrollRight</p> <dl> 
<dt><b>ml-row-up</b></dt> 
<dd>Select previous entry</dd>
</dl> <p>Default: ScrollUp</p> <dl> 
<dt><b>ml-row-down</b></dt> 
<dd>Select next entry</dd>
</dl> <p>Default: ScrollDown</p> <dl> 
<dt><b>me-select-entry</b></dt> 
<dd>Select hovered row</dd>
</dl> <p>Default: MousePrimary</p> <dl> 
<dt><b>me-accept-entry</b></dt> 
<dd>Accept hovered row</dd>
</dl> <p>Default: MouseDPrimary</p> <dl> 
<dt><b>me-accept-custom</b></dt> 
<dd>Accept hovered row with custom action</dd>
</dl> <p>Default: Control+MouseDPrimary</p> <h2>Mouse key bindings</h2>
<p>The following mouse buttons can be bound:</p>
<dl> 
<dt>•</dt> 
<dd><b>Primary</b>: Primary (Left) mouse button click.</dd> 
<dt>•</dt> 
<dd><b>Secondary</b>: Secondary (Right) mouse button click.</dd> 
<dt>•</dt> 
<dd><b>Middle</b>: Middle mouse button click.</dd> 
<dt>•</dt> 
<dd><b>Forward</b>: The forward mouse button.</dd> 
<dt>•</dt> 
<dd><b>Back</b>: The back mouse button.</dd> 
<dt>•</dt> 
<dd><b>ExtraN</b>: The N’the mouse button. (Depending on mouse support).</dd>
</dl>
<p>The Identifier is constructed as follow:</p>
<dl> 
<dt><b>Mouse&lt;D&gt;&lt;Button&gt;</b></dt> 

</dl>
<dl> 
<dt>•</dt> 
<dd><b>D</b> indicates optional Double press.</dd> 
<dt>•</dt> 
<dd><b>Button</b> is the button name.</dd>
</dl> <p>So <b>MouseDPrimary</b> is Primary (<b>Left</b>) mouse button double click.</p> <h2>SEE ALSO</h2>
<p>rofi(1), rofi-sensible-terminal(1), rofi-theme(5), rofi-script(5)</p> <h2>AUTHOR</h2>
<p>Qball Cow &lt;qball@gmpclient.org&gt;</p>
<p>Rasmus Steinke &lt;rasi@xssn.at&gt;</p>
<p>Morgane Glidic &lt;sardemff7+rofi@sardemff7.net&gt;</p>
<p>Original code based on work by: Sean Pringle &lt;sean.pringle@gmail.com&gt;</p>
<p>For a full list of authors, check the AUTHORS file.</p>
