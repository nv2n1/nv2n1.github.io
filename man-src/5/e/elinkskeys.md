---
title: "elinkskeys(5)"
name: "elinkskeys"
section: "5"
letter: "e"
url: "/docs/linux/man/5-elinkskeys/"
description: "elinkskeys – keybindings for ELinks"
---

<p>elinkskeys – keybindings for ELinks</p> <h2>SYNOPSIS</h2>
<pre><code>Information on how to configure keybinding and overview of the default keybindings.</code></pre><h2>DESCRIPTION</h2>
<p>Key binding for elinks should be placed in the file ~/.config/elinks/elinks.conf. Note that any information regarding their format/structure may not be up-to-date. If you will discover that, please feed us with a patch.</p>
<p>Key binding statements are of the form:</p>
 <pre>bind &lt;keymap&gt; &lt;keystroke&gt; = &lt;action&gt;</pre> <p>where:</p>
<p>&lt;keymap&gt;</p>
<p>is <i>main</i>, <i>edit</i>, or <i>menu</i>. The main keymap is used for general browsing. The edit keymap is used for editing text fields. The menu keymap is used for navigating menus.</p>
<p>&lt;keystroke&gt;</p>
<p>is a case sensitive key, which you can prefix with <i>Ctrl-</i>, <i>Alt-</i>, or both. <i>Ctrl-</i> must be followed by an uppercase key. See below for a list of valid keys.</p>
<p>&lt;action&gt;</p>
<p>is what the key should do. The actions available are dependent on the keymap, and are listed separately below.</p>
<p>All words/strings may all be quoted &quot;like so&quot;. Backslashes are escape characters, even if not between quotes. Lines beginning with a hash character (#) are comments.</p>
<p>Keys can be unbound just by binding them to the special <i>none</i> action. It may be of use if you accidentally type a key often.</p> <h2>EXAMPLE BINDINGS</h2>
<p>Some sample keybindings:</p>
 <pre>bind &quot;main&quot; &quot;v&quot; = &quot;view-image&quot;
bind &quot;main&quot; &quot;l&quot; = &quot;jump-to-link&quot;
bind &quot;main&quot; &quot;L&quot; = &quot;link-menu&quot;
bind &quot;main&quot; &quot;F10&quot; = &quot;file-menu&quot;
bind &quot;main&quot; &quot;F9&quot; = &quot;menu&quot;
bind &quot;main&quot; &quot;Escape&quot; = &quot;menu&quot;
bind &quot;edit&quot; &quot;Ctrl-R&quot; = &quot;auto-complete-unambiguous&quot;
bind &quot;edit&quot; &quot;Ctrl-W&quot; = &quot;auto-complete&quot;
bind &quot;edit&quot; &quot;Ctrl-K&quot; = &quot;kill-to-eol&quot;
bind &quot;menu&quot; &quot;Ctrl-B&quot; = &quot;page-up&quot;
bind &quot;menu&quot; &quot;PageUp&quot; = &quot;page-up&quot;
bind &quot;menu&quot; &quot;Ctrl-F&quot; = &quot;page-down&quot;
bind &quot;menu&quot; &quot;PageDown&quot; = &quot;page-down&quot;
# ELinks with Lua support
bind &quot;main&quot; &quot;,&quot; = &quot;lua-console&quot;</pre> <h2>KEYS</h2>
<p>Valid keys are: alphanumeric characters, punctuation, <i>Enter</i>, <i>Backspace</i>, <i>Tab</i>, <i>Escape</i>, <i>Left</i>, <i>Right</i>, <i>Up</i>, <i>Down</i>, <i>Insert</i>, <i>Delete</i>, <i>Home</i>, <i>End</i>, <i>PageUp</i>, <i>PageDown</i>, <i>F1</i> to <i>F12</i>.</p>
<p>Some keys will need to be quoted or escaped. For example, space can be written as &quot; &quot; (quote space quote), and the quote itself as \&quot; (backslash quote). Backslash can be written as \\ (double backslash).</p> <h2>KEYMAP ACTIONS</h2> <h3>MAIN ACTIONS</h3>
<p>abort-connection</p>
<p>Abort connection.</p>
<p>add-bookmark</p>
<p>Add a new bookmark.</p>
<p>add-bookmark-link</p>
<p>Add a new bookmark using current link.</p>
<p>add-bookmark-tabs</p>
<p>Bookmark all open tabs.</p>
<p>auth-manager</p>
<p>Open authentication manager.</p>
<p>backspace-prefix</p>
<p>Backspace the last entered digit of the current prefix.</p>
<p>bookmark-manager</p>
<p>Open bookmark manager.</p>
<p>cache-manager</p>
<p>Open cache manager.</p>
<p>cache-minimize</p>
<p>Free unused cache entries.</p>
<p>clean-temporary-files</p>
<p>Remove temporary files.</p>
<p>cookie-manager</p>
<p>Open cookie manager.</p>
<p>cookies-load</p>
<p>Reload cookies file.</p>
<p>copy-clipboard</p>
<p>Copy text to clipboard.</p>
<p>document-info</p>
<p>Show information about the current page.</p>
<p>download-manager</p>
<p>Open download manager.</p>
<p>exmode</p>
<p>Enter ex-mode (command line).</p>
<p>file-menu</p>
<p>Open the File menu.</p>
<p>find-next</p>
<p>Find the next occurrence of the current search text.</p>
<p>find-next-back</p>
<p>Find the previous occurrence of the current search text.</p>
<p>forget-credentials</p>
<p>Forget authentication credentials.</p>
<p>formhist-manager</p>
<p>Open form history manager.</p>
<p>frame-external-command</p>
<p>Pass URI of current frame to external command.</p>
<p>frame-maximize</p>
<p>Maximize the current frame.</p>
<p>frame-next</p>
<p>Move to the next frame.</p>
<p>frame-prev</p>
<p>Move to the previous frame.</p>
<p>goto-url</p>
<p>Open &quot;Go to URL&quot; dialog box.</p>
<p>goto-url-current</p>
<p>Open &quot;Go to URL&quot; dialog box containing the current URL.</p>
<p>goto-url-current-link</p>
<p>Open &quot;Go to URL&quot; dialog box containing the current link URL.</p>
<p>goto-url-home</p>
<p>Go to the homepage.</p>
<p>header-info</p>
<p>Show information about the current page protocol headers.</p>
<p>history-manager</p>
<p>Open history manager.</p>
<p>history-move-back</p>
<p>Return to the previous document in history.</p>
<p>history-move-forward</p>
<p>Go forward in history.</p>
<p>jump-to-link</p>
<p>Jump to link.</p>
<p>keybinding-manager</p>
<p>Open keybinding manager.</p>
<p>kill-backgrounded-connections</p>
<p>Kill all backgrounded connections.</p>
<p>link-dialog</p>
<p>Open link selection dialog.</p>
<p>link-download</p>
<p>Download the current link.</p>
<p>link-download-image</p>
<p>Download the current image.</p>
<p>link-download-resume</p>
<p>Attempt to resume download of the current link.</p>
<p>link-external-command</p>
<p>Pass URI of current link to external command.</p>
<p>link-follow</p>
<p>Follow the current link.</p>
<p>link-follow-reload</p>
<p>Follow the current link, forcing reload of the target.</p>
<p>link-info</p>
<p>Show information about current link.</p>
<p>link-menu</p>
<p>Open the link context menu.</p>
<p>link-form-menu</p>
<p>Open the form fields menu.</p>
<p>lua-console</p>
<p>Open a Lua console.</p>
<p>macro-0</p>
<p>Macro 0.</p>
<p>macro-1</p>
<p>Macro 1.</p>
<p>macro-2</p>
<p>Macro 2.</p>
<p>macro-3</p>
<p>Macro 3.</p>
<p>macro-4</p>
<p>Macro 4.</p>
<p>macro-5</p>
<p>Macro 5.</p>
<p>macro-6</p>
<p>Macro 6.</p>
<p>macro-7</p>
<p>Macro 7.</p>
<p>macro-8</p>
<p>Macro 8.</p>
<p>macro-9</p>
<p>Macro 9.</p>
<p>mark-clipboard</p>
<p>Mark a corner of the clipboard rectangle.</p>
<p>mark-goto</p>
<p>Go at a specified mark.</p>
<p>mark-set</p>
<p>Set a mark.</p>
<p>menu</p>
<p>Activate the menu.</p>
<p>move-current-top</p>
<p>Move downwards to put the current line at the top.</p>
<p>move-cursor-down</p>
<p>Move cursor down.</p>
<p>move-cursor-left</p>
<p>Move cursor left.</p>
<p>move-cursor-line-end</p>
<p>Move cursor to the end of the line.</p>
<p>move-cursor-line-start</p>
<p>Move cursor to the start of the line.</p>
<p>move-cursor-right</p>
<p>Move cursor right.</p>
<p>move-cursor-up</p>
<p>Move cursor up.</p>
<p>move-document-end</p>
<p>Move to the end of the document.</p>
<p>move-document-start</p>
<p>Move to the start of the document.</p>
<p>move-half-page-down</p>
<p>Move downwards by half a page.</p>
<p>move-half-page-up</p>
<p>Move upwards by half a page.</p>
<p>move-link-down</p>
<p>Move one link down.</p>
<p>move-link-down-line</p>
<p>Move to the next line with a link.</p>
<p>move-link-left</p>
<p>Move one link left.</p>
<p>move-link-left-line</p>
<p>Move one link left or to the previous link.</p>
<p>move-link-next</p>
<p>Move to the next link.</p>
<p>move-link-prev</p>
<p>Move to the previous link.</p>
<p>move-link-right</p>
<p>Move one link right.</p>
<p>move-link-right-line</p>
<p>Move one link right or to the next link.</p>
<p>move-link-up</p>
<p>Move one link up.</p>
<p>move-link-up-line</p>
<p>Move to the previous line with a link.</p>
<p>move-page-down</p>
<p>Move downwards by a page.</p>
<p>move-page-up</p>
<p>Move upwards by a page.</p>
<p>open-link-in-new-tab</p>
<p>Open the current link in a new tab.</p>
<p>open-link-in-new-tab-in-background</p>
<p>Open the current link in a new tab in the background.</p>
<p>open-link-in-new-window</p>
<p>Open the current link in a new window.</p>
<p>open-new-tab</p>
<p>Open a new tab.</p>
<p>open-new-tab-in-background</p>
<p>Open a new tab in the background.</p>
<p>open-new-window</p>
<p>Open a new window.</p>
<p>open-onion-location</p>
<p>Open the onion location link.</p>
<p>open-os-shell</p>
<p>Open an OS shell.</p>
<p>options-manager</p>
<p>Open options manager.</p>
<p>quit</p>
<p>Open a quit confirmation dialog box.</p>
<p>really-quit</p>
<p>Quit without confirmation.</p>
<p>redraw</p>
<p>Redraw the terminal.</p>
<p>reload</p>
<p>Reload the current page.</p>
<p>reopen-last-closed-tab</p>
<p>Reopen last closed tab.</p>
<p>rerender</p>
<p>Re-render the current page.</p>
<p>reset-form</p>
<p>Reset form items to their initial values.</p>
<p>resource-info</p>
<p>Show information about the currently used resources.</p>
<p>save-as</p>
<p>Save the current document in source form.</p>
<p>save-formatted</p>
<p>Save the current document in formatted form.</p>
<p>save-options</p>
<p>Save options.</p>
<p>save-url-as</p>
<p>Save URL as.</p>
<p>scroll-down</p>
<p>Scroll down.</p>
<p>scroll-left</p>
<p>Scroll left.</p>
<p>scroll-right</p>
<p>Scroll right.</p>
<p>scroll-up</p>
<p>Scroll up.</p>
<p>search</p>
<p>Search for a text pattern.</p>
<p>search-back</p>
<p>Search backwards for a text pattern.</p>
<p>search-typeahead</p>
<p>Search link text by typing ahead.</p>
<p>search-typeahead-link</p>
<p>Search link text by typing ahead.</p>
<p>search-typeahead-text</p>
<p>Search document text by typing ahead.</p>
<p>search-typeahead-text-back</p>
<p>Search document text backwards by typing ahead.</p>
<p>show-term-options</p>
<p>Show terminal options dialog.</p>
<p>submit-form</p>
<p>Submit form.</p>
<p>submit-form-reload</p>
<p>Submit form and reload.</p>
<p>tab-close</p>
<p>Close tab.</p>
<p>tab-close-all-but-current</p>
<p>Close all tabs but the current one.</p>
<p>tab-external-command</p>
<p>Pass URI of current tab to external command.</p>
<p>tab-manager</p>
<p>Open tab manager.</p>
<p>tab-menu</p>
<p>Open the tab menu.</p>
<p>tab-move-left</p>
<p>Move the current tab to the left.</p>
<p>tab-move-right</p>
<p>Move the current tab to the right.</p>
<p>tab-next</p>
<p>Next tab.</p>
<p>tab-prev</p>
<p>Previous tab.</p>
<p>terminal-resize</p>
<p>Open the terminal resize dialog.</p>
<p>toggle-css</p>
<p>Toggle rendering of page using CSS.</p>
<p>toggle-display-images</p>
<p>Toggle displaying of links to images.</p>
<p>toggle-display-kitty</p>
<p>Toggle displaying of kitty images.</p>
<p>toggle-display-sixel</p>
<p>Toggle displaying of sixel images.</p>
<p>toggle-display-tables</p>
<p>Toggle rendering of tables.</p>
<p>toggle-document-colors</p>
<p>Toggle usage of document specific colors.</p>
<p>toggle-document-width</p>
<p>Toggle use of document width.</p>
<p>toggle-ecmascript</p>
<p>Toggle Ecmascript handling.</p>
<p>toggle-ecmascript-keys</p>
<p>Toggle Ecmascript keyboard handling.</p>
<p>toggle-html-plain</p>
<p>Toggle rendering page as HTML / plain text.</p>
<p>toggle-mouse</p>
<p>Toggle mouse handling.</p>
<p>toggle-numbered-links</p>
<p>Toggle displaying of links numbers.</p>
<p>toggle-plain-compress-empty-lines</p>
<p>Toggle plain renderer compression of empty lines.</p>
<p>toggle-wrap-text</p>
<p>Toggle wrapping of text.</p>
<p>view-image</p>
<p>View the current image.</p> <h3>EDIT ACTIONS</h3>
<p>auto-complete</p>
<p>Attempt to auto-complete the input.</p>
<p>auto-complete-file</p>
<p>Attempt to auto-complete a local file.</p>
<p>auto-complete-unambiguous</p>
<p>Attempt to unambiguously auto-complete the input.</p>
<p>backspace</p>
<p>Delete character in front of the cursor.</p>
<p>beginning-of-buffer</p>
<p>Go to the first line of the buffer.</p>
<p>cancel</p>
<p>Cancel current state.</p>
<p>copy-clipboard</p>
<p>Copy text to clipboard.</p>
<p>cut-clipboard</p>
<p>Cut text to clipboard.</p>
<p>delete</p>
<p>Delete character under cursor.</p>
<p>down</p>
<p>Move cursor downwards.</p>
<p>end</p>
<p>Go to the end of the page/line.</p>
<p>end-of-buffer</p>
<p>Go to the last line of the buffer.</p>
<p>enter</p>
<p>Follow the current link.</p>
<p>home</p>
<p>Go to the start of the page/line.</p>
<p>kill-to-bol</p>
<p>Delete to beginning of line.</p>
<p>kill-to-eol</p>
<p>Delete to end of line.</p>
<p>kill-word-back</p>
<p>Delete backwards to start of word.</p>
<p>left</p>
<p>Move the cursor left.</p>
<p>move-backward-word</p>
<p>Move cursor before current word.</p>
<p>move-forward-word</p>
<p>Move cursor after current word.</p>
<p>next-item</p>
<p>Move to the next item.</p>
<p>open-external</p>
<p>Open in external editor.</p>
<p>paste-clipboard</p>
<p>Paste text from the clipboard.</p>
<p>previous-item</p>
<p>Move to the previous item.</p>
<p>redraw</p>
<p>Redraw the terminal.</p>
<p>right</p>
<p>Move the cursor right.</p>
<p>search-toggle-regex</p>
<p>Toggle regex matching (type-ahead searching).</p>
<p>up</p>
<p>Move cursor upwards.</p> <h3>MENU ACTIONS</h3>
<p>cancel</p>
<p>Cancel current state.</p>
<p>delete</p>
<p>Delete character under cursor.</p>
<p>down</p>
<p>Move cursor downwards.</p>
<p>end</p>
<p>Go to the end of the page/line.</p>
<p>enter</p>
<p>Follow the current link.</p>
<p>expand</p>
<p>Expand item.</p>
<p>home</p>
<p>Go to the start of the page/line.</p>
<p>left</p>
<p>Move the cursor left.</p>
<p>mark-item</p>
<p>Mark item.</p>
<p>next-item</p>
<p>Move to the next item.</p>
<p>page-down</p>
<p>Move downwards by a page.</p>
<p>page-up</p>
<p>Move upwards by a page.</p>
<p>previous-item</p>
<p>Move to the previous item.</p>
<p>redraw</p>
<p>Redraw the terminal.</p>
<p>right</p>
<p>Move the cursor right.</p>
<p>search</p>
<p>Search for a text pattern.</p>
<p>select</p>
<p>Select current highlighted item.</p>
<p>unexpand</p>
<p>Collapse item.</p>
<p>up</p>
<p>Move cursor upwards.</p> <h2>DEFAULT BINDINGS</h2>
<p>The default bindings are shown below. Any bindings in ~/.config/elinks/elinks.conf will override these.</p> <h3>MAIN KEYS</h3>
<p><i>Space</i></p>
<p>Move downwards by a page (<i>move-page-down</i>)</p>
<p><i>&quot;#&quot;</i></p>
<p>Search link text by typing ahead (<i>search-typeahead</i>)</p>
<p><i>&quot;%&quot;</i></p>
<p>Toggle usage of document specific colors (<i>toggle-document-colors</i>)</p>
<p><i>&quot;*&quot;</i></p>
<p>Toggle displaying of links to images (<i>toggle-display-images</i>)</p>
<p><i>&quot;,&quot;</i></p>
<p>Open a Lua console (<i>lua-console</i>)</p>
<p><i>&quot;.&quot;</i></p>
<p>Toggle displaying of links numbers (<i>toggle-numbered-links</i>)</p>
<p><i>&quot;/&quot;</i></p>
<p>Search for a text pattern (<i>search</i>)</p>
<p><i>&quot;:&quot;</i></p>
<p>Enter ex-mode (command line) (<i>exmode</i>)</p>
<p><i>&quot;&lt;&quot;</i></p>
<p>Previous tab (<i>tab-prev</i>)</p>
<p><i>Alt-&quot;&lt;&quot;</i></p>
<p>Move the current tab to the left (<i>tab-move-left</i>)</p>
<p><i>&quot;=&quot;</i></p>
<p>Show information about the current page (<i>document-info</i>)</p>
<p><i>&quot;&gt;&quot;</i></p>
<p>Next tab (<i>tab-next</i>)</p>
<p><i>Alt-&quot;&gt;&quot;</i></p>
<p>Move the current tab to the right (<i>tab-move-right</i>)</p>
<p><i>&quot;?&quot;</i></p>
<p>Search backwards for a text pattern (<i>search-back</i>)</p>
<p><i>&quot;A&quot;</i></p>
<p>Add a new bookmark using current link (<i>add-bookmark-link</i>)</p>
<p><i>Ctrl-&quot;A&quot;</i></p>
<p>Move to the start of the document (<i>move-document-start</i>)</p>
<p><i>Ctrl-&quot;B&quot;</i></p>
<p>Move upwards by a page (<i>move-page-up</i>)</p>
<p><i>&quot;C&quot;</i></p>
<p>Open cache manager (<i>cache-manager</i>)</p>
<p><i>&quot;D&quot;</i></p>
<p>Open download manager (<i>download-manager</i>)</p>
<p><i>&quot;E&quot;</i></p>
<p>Open &quot;Go to URL&quot; dialog box containing the current link URL (<i>goto-url-current-link</i>)</p>
<p><i>Ctrl-&quot;E&quot;</i></p>
<p>Move to the end of the document (<i>move-document-end</i>)</p>
<p><i>&quot;F&quot;</i></p>
<p>Open form history manager (<i>formhist-manager</i>)</p>
<p><i>Ctrl-&quot;F&quot;</i></p>
<p>Move downwards by a page (<i>move-page-down</i>)</p>
<p><i>&quot;G&quot;</i></p>
<p>Open &quot;Go to URL&quot; dialog box containing the current URL (<i>goto-url-current</i>)</p>
<p><i>&quot;H&quot;</i></p>
<p>Go to the homepage (<i>goto-url-home</i>)</p>
<p><i>&quot;K&quot;</i></p>
<p>Open cookie manager (<i>cookie-manager</i>)</p>
<p><i>Ctrl-&quot;K&quot;</i></p>
<p>Reload cookies file (<i>cookies-load</i>)</p>
<p><i>&quot;L&quot;</i></p>
<p>Open the link context menu (<i>link-menu</i>)</p>
<p><i>Ctrl-&quot;L&quot;</i></p>
<p>Redraw the terminal (<i>redraw</i>)</p>
<p><i>&quot;M&quot;</i></p>
<p>Toggle use of document width (<i>toggle-document-width</i>)</p>
<p><i>&quot;N&quot;</i></p>
<p>Find the previous occurrence of the current search text (<i>find-next-back</i>)</p>
<p><i>Ctrl-&quot;N&quot;</i></p>
<p>Scroll down (<i>scroll-down</i>)</p>
<p><i>Ctrl-&quot;P&quot;</i></p>
<p>Scroll up (<i>scroll-up</i>)</p>
<p><i>&quot;Q&quot;</i></p>
<p>Quit without confirmation (<i>really-quit</i>)</p>
<p><i>Ctrl-&quot;R&quot;</i></p>
<p>Reload the current page (<i>reload</i>)</p>
<p><i>&quot;T&quot;</i></p>
<p>Open the current link in a new tab in the background (<i>open-link-in-new-tab-in-background</i>)</p>
<p><i>&quot;W&quot;</i></p>
<p>Toggle wrapping of text (<i>toggle-wrap-text</i>)</p>
<p><i>&quot;[&quot;</i></p>
<p>Scroll left (<i>scroll-left</i>)</p>
<p><i>&quot;'&quot;</i></p>
<p>Go at a specified mark (<i>mark-goto</i>)</p>
<p><i>&quot;\&quot;</i></p>
<p>Toggle rendering page as HTML / plain text (<i>toggle-html-plain</i>)</p>
<p><i>&quot;]&quot;</i></p>
<p>Scroll right (<i>scroll-right</i>)</p>
<p><i>&quot;a&quot;</i></p>
<p>Add a new bookmark (<i>add-bookmark</i>)</p>
<p><i>&quot;b&quot;</i></p>
<p>Move upwards by a page (<i>move-page-up</i>)</p>
<p><i>&quot;c&quot;</i></p>
<p>Close tab (<i>tab-close</i>)</p>
<p><i>&quot;d&quot;</i></p>
<p>Download the current link (<i>link-download</i>)</p>
<p><i>&quot;e&quot;</i></p>
<p>Open the tab menu (<i>tab-menu</i>)</p>
<p><i>&quot;f&quot;</i></p>
<p>Maximize the current frame (<i>frame-maximize</i>)</p>
<p><i>&quot;g&quot;</i></p>
<p>Open &quot;Go to URL&quot; dialog box (<i>goto-url</i>)</p>
<p><i>&quot;h&quot;</i></p>
<p>Open history manager (<i>history-manager</i>)</p>
<p><i>&quot;k&quot;</i></p>
<p>Open keybinding manager (<i>keybinding-manager</i>)</p>
<p><i>&quot;l&quot;</i></p>
<p>Jump to link (<i>jump-to-link</i>)</p>
<p><i>&quot;m&quot;</i></p>
<p>Set a mark (<i>mark-set</i>)</p>
<p><i>&quot;n&quot;</i></p>
<p>Find the next occurrence of the current search text (<i>find-next</i>)</p>
<p><i>&quot;o&quot;</i></p>
<p>Open options manager (<i>options-manager</i>)</p>
<p><i>&quot;q&quot;</i></p>
<p>Open a quit confirmation dialog box (<i>quit</i>)</p>
<p><i>&quot;r&quot;</i></p>
<p>Attempt to resume download of the current link (<i>link-download-resume</i>)</p>
<p><i>&quot;s&quot;</i></p>
<p>Open bookmark manager (<i>bookmark-manager</i>)</p>
<p><i>&quot;t&quot;</i></p>
<p>Open a new tab (<i>open-new-tab</i>)</p>
<p><i>&quot;u&quot;</i></p>
<p>Go forward in history (<i>history-move-forward</i>)</p>
<p><i>&quot;v&quot;</i></p>
<p>View the current image (<i>view-image</i>)</p>
<p><i>&quot;x&quot;</i></p>
<p>Follow the current link, forcing reload of the target (<i>link-follow-reload</i>)</p>
<p><i>&quot;z&quot;</i></p>
<p>Abort connection (<i>abort-connection</i>)</p>
<p><i>&quot;{&quot;</i></p>
<p>Scroll left (<i>scroll-left</i>)</p>
<p><i>&quot;|&quot;</i></p>
<p>Show information about the current page protocol headers (<i>header-info</i>)</p>
<p><i>&quot;}&quot;</i></p>
<p>Scroll right (<i>scroll-right</i>)</p>
<p><i>Backspace</i></p>
<p>Backspace the last entered digit of the current prefix (<i>backspace-prefix</i>)</p>
<p><i>Delete</i></p>
<p>Scroll down (<i>scroll-down</i>)</p>
<p><i>Down</i></p>
<p>Move to the next link (<i>move-link-next</i>)</p>
<p><i>End</i></p>
<p>Move to the end of the document (<i>move-document-end</i>)</p>
<p><i>Enter</i></p>
<p>Follow the current link (<i>link-follow</i>)</p>
<p><i>Ctrl-Enter</i></p>
<p>Follow the current link, forcing reload of the target (<i>link-follow-reload</i>)</p>
<p><i>Escape</i></p>
<p>Activate the menu (<i>menu</i>)</p>
<p><i>F10</i></p>
<p>Open the File menu (<i>file-menu</i>)</p>
<p><i>F9</i></p>
<p>Activate the menu (<i>menu</i>)</p>
<p><i>Home</i></p>
<p>Move to the start of the document (<i>move-document-start</i>)</p>
<p><i>Insert</i></p>
<p>Scroll up (<i>scroll-up</i>)</p>
<p><i>Ctrl-Insert</i></p>
<p>Copy text to clipboard (<i>copy-clipboard</i>)</p>
<p><i>Left</i></p>
<p>Return to the previous document in history (<i>history-move-back</i>)</p>
<p><i>PageDown</i></p>
<p>Move downwards by a page (<i>move-page-down</i>)</p>
<p><i>PageUp</i></p>
<p>Move upwards by a page (<i>move-page-up</i>)</p>
<p><i>Right</i></p>
<p>Follow the current link (<i>link-follow</i>)</p>
<p><i>Ctrl-Right</i></p>
<p>Follow the current link, forcing reload of the target (<i>link-follow-reload</i>)</p>
<p><i>Tab</i></p>
<p>Move to the next frame (<i>frame-next</i>)</p>
<p><i>Alt-Tab</i></p>
<p>Move to the previous frame (<i>frame-prev</i>)</p>
<p><i>Shift-Tab</i></p>
<p>Move to the previous frame (<i>frame-prev</i>)</p>
<p><i>Up</i></p>
<p>Move to the previous link (<i>move-link-prev</i>)</p> <h3>EDIT KEYS</h3>
<p><i>Alt-&quot;&lt;&quot;</i></p>
<p>Go to the first line of the buffer (<i>beginning-of-buffer</i>)</p>
<p><i>Alt-&quot;&gt;&quot;</i></p>
<p>Go to the last line of the buffer (<i>end-of-buffer</i>)</p>
<p><i>Ctrl-&quot;A&quot;</i></p>
<p>Go to the start of the page/line (<i>home</i>)</p>
<p><i>Alt-&quot;b&quot;</i></p>
<p>Move cursor before current word (<i>move-backward-word</i>)</p>
<p><i>Ctrl-&quot;D&quot;</i></p>
<p>Delete character under cursor (<i>delete</i>)</p>
<p><i>Ctrl-&quot;E&quot;</i></p>
<p>Go to the end of the page/line (<i>end</i>)</p>
<p><i>Alt-&quot;f&quot;</i></p>
<p>Move cursor after current word (<i>move-forward-word</i>)</p>
<p><i>Ctrl-&quot;H&quot;</i></p>
<p>Delete character in front of the cursor (<i>backspace</i>)</p>
<p><i>Ctrl-&quot;K&quot;</i></p>
<p>Delete to end of line (<i>kill-to-eol</i>)</p>
<p><i>Ctrl-&quot;L&quot;</i></p>
<p>Redraw the terminal (<i>redraw</i>)</p>
<p><i>Alt-&quot;r&quot;</i></p>
<p>Toggle regex matching (type-ahead searching) (<i>search-toggle-regex</i>)</p>
<p><i>Ctrl-&quot;F&quot;</i></p>
<p>Attempt to auto-complete a local file (<i>auto-complete-file</i>)</p>
<p><i>Ctrl-&quot;R&quot;</i></p>
<p>Attempt to unambiguously auto-complete the input (<i>auto-complete-unambiguous</i>)</p>
<p><i>Ctrl-&quot;T&quot;</i></p>
<p>Open in external editor (<i>open-external</i>)</p>
<p><i>Ctrl-&quot;U&quot;</i></p>
<p>Delete to beginning of line (<i>kill-to-bol</i>)</p>
<p><i>Ctrl-&quot;V&quot;</i></p>
<p>Paste text from the clipboard (<i>paste-clipboard</i>)</p>
<p><i>Ctrl-&quot;W&quot;</i></p>
<p>Attempt to auto-complete the input (<i>auto-complete</i>)</p>
<p><i>Ctrl-&quot;X&quot;</i></p>
<p>Cut text to clipboard (<i>cut-clipboard</i>)</p>
<p><i>Alt-Backspace</i></p>
<p>Delete backwards to start of word (<i>kill-word-back</i>)</p>
<p><i>Backspace</i></p>
<p>Delete character in front of the cursor (<i>backspace</i>)</p>
<p><i>Delete</i></p>
<p>Delete character under cursor (<i>delete</i>)</p>
<p><i>Down</i></p>
<p>Move cursor downwards (<i>down</i>)</p>
<p><i>End</i></p>
<p>Go to the end of the page/line (<i>end</i>)</p>
<p><i>Enter</i></p>
<p>Follow the current link (<i>enter</i>)</p>
<p><i>Escape</i></p>
<p>Cancel current state (<i>cancel</i>)</p>
<p><i>F4</i></p>
<p>Open in external editor (<i>open-external</i>)</p>
<p><i>Home</i></p>
<p>Go to the start of the page/line (<i>home</i>)</p>
<p><i>Ctrl-Insert</i></p>
<p>Copy text to clipboard (<i>copy-clipboard</i>)</p>
<p><i>Left</i></p>
<p>Move the cursor left (<i>left</i>)</p>
<p><i>Right</i></p>
<p>Move the cursor right (<i>right</i>)</p>
<p><i>Tab</i></p>
<p>Move to the next item (<i>next-item</i>)</p>
<p><i>Alt-Tab</i></p>
<p>Move to the previous item (<i>previous-item</i>)</p>
<p><i>Shift-Tab</i></p>
<p>Move to the previous item (<i>previous-item</i>)</p>
<p><i>Up</i></p>
<p>Move cursor upwards (<i>up</i>)</p> <h3>MENU KEYS</h3>
<p><i>Space</i></p>
<p>Select current highlighted item (<i>select</i>)</p>
<p><i>&quot;*&quot;</i></p>
<p>Mark item (<i>mark-item</i>)</p>
<p><i>&quot;+&quot;</i></p>
<p>Expand item (<i>expand</i>)</p>
<p><i>&quot;-&quot;</i></p>
<p>Collapse item (<i>unexpand</i>)</p>
<p><i>&quot;/&quot;</i></p>
<p>Search for a text pattern (<i>search</i>)</p>
<p><i>&quot;=&quot;</i></p>
<p>Expand item (<i>expand</i>)</p>
<p><i>Ctrl-&quot;A&quot;</i></p>
<p>Go to the start of the page/line (<i>home</i>)</p>
<p><i>Ctrl-&quot;B&quot;</i></p>
<p>Move upwards by a page (<i>page-up</i>)</p>
<p><i>Ctrl-&quot;E&quot;</i></p>
<p>Go to the end of the page/line (<i>end</i>)</p>
<p><i>Ctrl-&quot;F&quot;</i></p>
<p>Move downwards by a page (<i>page-down</i>)</p>
<p><i>Ctrl-&quot;L&quot;</i></p>
<p>Redraw the terminal (<i>redraw</i>)</p>
<p><i>Ctrl-&quot;N&quot;</i></p>
<p>Move cursor downwards (<i>down</i>)</p>
<p><i>Ctrl-&quot;P&quot;</i></p>
<p>Move cursor upwards (<i>up</i>)</p>
<p><i>Alt-&quot;V&quot;</i></p>
<p>Move upwards by a page (<i>page-up</i>)</p>
<p><i>Ctrl-&quot;V&quot;</i></p>
<p>Move downwards by a page (<i>page-down</i>)</p>
<p><i>&quot;[&quot;</i></p>
<p>Expand item (<i>expand</i>)</p>
<p><i>&quot;]&quot;</i></p>
<p>Collapse item (<i>unexpand</i>)</p>
<p><i>&quot;_&quot;</i></p>
<p>Collapse item (<i>unexpand</i>)</p>
<p><i>Delete</i></p>
<p>Delete character under cursor (<i>delete</i>)</p>
<p><i>Down</i></p>
<p>Move cursor downwards (<i>down</i>)</p>
<p><i>End</i></p>
<p>Go to the end of the page/line (<i>end</i>)</p>
<p><i>Enter</i></p>
<p>Follow the current link (<i>enter</i>)</p>
<p><i>Escape</i></p>
<p>Cancel current state (<i>cancel</i>)</p>
<p><i>Home</i></p>
<p>Go to the start of the page/line (<i>home</i>)</p>
<p><i>Insert</i></p>
<p>Mark item (<i>mark-item</i>)</p>
<p><i>Left</i></p>
<p>Move the cursor left (<i>left</i>)</p>
<p><i>PageDown</i></p>
<p>Move downwards by a page (<i>page-down</i>)</p>
<p><i>PageUp</i></p>
<p>Move upwards by a page (<i>page-up</i>)</p>
<p><i>Right</i></p>
<p>Move the cursor right (<i>right</i>)</p>
<p><i>Tab</i></p>
<p>Move to the next item (<i>next-item</i>)</p>
<p><i>Alt-Tab</i></p>
<p>Move to the previous item (<i>previous-item</i>)</p>
<p><i>Shift-Tab</i></p>
<p>Move to the previous item (<i>previous-item</i>)</p>
<p><i>Up</i></p>
<p>Move cursor upwards (<i>up</i>)</p> <h2>AUTHOR</h2>
<p>This manual page was finally written by Peter Wang (one and a half years after writing the binding code), using excerpts by David Mediavilla. You can thank Petr Baudis for the subtle requests for documentation. Updated by Zas. Moved to asciidoc format and cleaned up by Jonas Fonseca.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-elinks/">elinks</a></b>(1), <b><a href="/docs/linux/man/5-elinks-conf/">elinks.conf</a></b>(5)</p>
