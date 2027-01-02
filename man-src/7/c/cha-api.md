---
title: "cha-api(7)"
name: "cha-api"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cha-api/"
description: "cha-api"
---

<h2>Chawan’s command API</h2>
<p>As described in <b>cha-config</b>(5), users can bind keypress combinations to actions. Such an action can be either a JavaScript expression, or a command defined in the [cmd] section of config.toml.</p>
<p>For example, the following works:</p>
<dl> 
 
<dd> <pre>'g p n' = 'n =&gt; pager.alert(n)' # e.g. 2gpn prints `2' to the status line
    </pre> </dd>
</dl>
<p>Note however, that JavaScript functions must be called with an appropriate this value. So e.g. the following does not work:</p>
<dl> 
 
<dd> <pre>'g p n' = 'pager.alert' # broken!!!
    </pre> </dd>
</dl>
<p>To work around this limitation, actions have to wrap the target function in a closure, as above. However, this has poor reusability; for more complex actions, you would have to copy and paste the entire function every time you re-bind it or call it from a different function.</p>
<p>To fix this, it is possible to define a command in the [cmd] section:</p>
<dl> 
 
<dd> <pre><b>[cmd.my.namespace]</b>
showNumber = 'n =&gt; pager.alert(n)'
    </pre> </dd>
</dl>
<p>my.namespace can be anything you want; it is to avoid collisions when including multiple configs. The only restriction is that the first component (in this case, “my”) must not contain an upper-case letter.</p>
<p>Now you can call cmd.my.namespace.showNumber() from any other function, or include it in a keybinding (in that case, cmd. is optional):</p>
<dl> 
 
<dd> <pre>'g p n' = 'my.namespace.showNumber'
<i># same as</i>
'g p n' = 'cmd.my.namespace.showNumber'
    </pre> </dd>
</dl> <h3>Interfaces</h3>
<p>Note that there are also many private functions not documented here. Such functions have no stability guarantee and may disappear at any time, so using them is not recommended.</p> <h3>Client</h3>
<p>The global object (globalThis) implements the Client interface. Public functions of this are:</p>
<dl> 
<dt>quit()</dt> 
<dd>Exit the browser.</dd> 
<dt>suspend()</dt> 
<dd>Temporarily suspend the browser, by delivering the client process a SIGTSTP signal.</dd>
</dl>
<p>Note: this suspends all processes, including buffers, the loader and CGI.</p>
<dl> 
<dt>readFile(path)</dt> 
<dd>Read a file at path.</dd>
</dl>
<p>Returns the file’s content as a string, or null if the file does not exist.</p>
<dl> 
<dt>writeFile(path, content)</dt> 
<dd>Write content to the file at path.</dd>
</dl>
<p>Throws a TypeError if this failed for whatever reason.</p>
<dl> 
<dt>getenv(name, fallback = null)</dt> 
<dd>Get an environment variable by name.</dd>
</dl>
<p>Returns fallback if the variable does not exist.</p>
<dl> 
<dt>setenv(name, value)</dt> 
<dd>Set an environment variable by name.</dd>
</dl>
<p>Throws a TypeError if the operation failed (e.g. because the variable’s size exceeded an OS-specified limit.)</p>
<dl> 
<dt>pager</dt> 
<dd>The pager object. Implements Pager, as described below.</dd> 
<dt>line</dt> 
<dd>The line editor. Implements LineEdit, as described below.</dd> 
<dt>config</dt> 
<dd>The config object.</dd>
</dl>
<p>A currently incomplete interface for retrieving and setting configuration options. In general, names are the same as in config.toml, except all - (ASCII hyphen) characters are stripped and the next character is upper-cased. e.g. external.cgi-dir can be queried as config.external.cgiDir, etc. Setting individual options sometimes works, but sometimes they do not get propagated as expected. Consider this an experimental API. Currently, siteconf and omnirule values are not exposed to JS. The configuration directory itself can be queried as config.dir.</p>
<p>Client also implements various web standards normally available on the Window object on websites, e.g. fetch(). Note however that it does <i>not</i> give access to JS objects in buffers, so e.g. globalThis.document is not available.</p> <h3>Pager</h3>
<p>Pager is a separate interface from Client that gives access to the pager (i.e. browser chrome). It is accessible as globalThis.pager, or simply pager.</p>
<p>Note that there is a quirk of questionable value, where accessing properties that do not exist on the pager will dispatch those to the current buffer (pager.buffer). So if you see e.g. pager.url, that is actually equivalent to pager.buffer.url, because Pager has no url getter.</p>
<p>Following properties (functions/getters) are defined by Pager:</p>
<dl> 
<dt>load(url = pager.buffer.url)</dt> 
<dd>Put the specified address into the URL bar, and optionally load it.</dd>
</dl>
<p>Note that this performs auto-expansion of URLs, so Chawan will expand any matching omni-rules (e.g. search), try to open schemeless URLs with the default scheme/local files, etc. Opens a prompt with the current URL when no parameters are specified; otherwise, the string passed is displayed in the prompt.</p>
<dl> 
<dt>loadSubmit(url)</dt> 
<dd>Act as if url had been entered to the URL bar. loadSubmit differs from gotoURL in that it also evaluates omni-rules, tries to prepend a scheme, etc.</dd> 
<dt>gotoURL(url, options = {replace: null, contentType: null, save: false, charset: null})</dt> 
<dd>Go to the specified URL immediately (without a prompt). This differs from loadSubmit in that it loads the exact URL as passed (no prepending https, etc.)</dd>
</dl>
<p>When replace is set, the new buffer may replace the old one if it loads successfully. When contentType is set, the new buffer’s content type is forcefully set to that string. When save is true, the user is prompted to save the resource instead of displaying it in a buffer. When charset is not null, the specified charset label is forced instead of regular charset detection.</p>
<dl> 
<dt>traverse(dir)</dt> 
<dd>Switch to the next buffer in direction dir, interpreted as in Buffer#find.</dd> 
<dt>nextBuffer(), prevBuffer()</dt> 
<dd>Same as traverse(&quot;next&quot;) and traverse(&quot;prev&quot;).</dd> 
<dt>dupeBuffer()</dt> 
<dd>Duplicate the current buffer by loading its source in a new buffer.</dd> 
<dt>discardBuffer(buffer = pager.buffer, dir = pager.navDirection)</dt> 
<dd>Discard buffer, then move back to the buffer opposite to dir (interpreted as in Buffer#find).</dd> 
<dt>discardTree()</dt> 
<dd>Discard all subsequent siblings of the current buffer. This function is deprecated, and may be removed in the future.</dd> 
<dt>addTab(target)</dt> 
<dd>Open a new tab.</dd>
</dl>
<p>If target is a buffer, it is removed from its current tab and added to the newly created tab. Otherwise, target is interpreted as a URL to open with gotoURL.</p>
<dl> 
<dt>prevTab(), nextTab()</dt> 
<dd>Switch to the previous/next tab in the tab list.</dd> 
<dt>discardTab()</dt> 
<dd>Discard the current tab.</dd> 
<dt>reload()</dt> 
<dd>Open a new buffer with the current buffer’s URL, replacing the current buffer.</dd> 
<dt>reshape()</dt> 
<dd>Reshape the current buffer (=render the current page anew.)</dd> 
<dt>redraw()</dt> 
<dd>Redraw screen contents. Useful if something messed up the display.</dd> 
<dt>toggleSource()</dt> 
<dd>If viewing an HTML buffer, open a new buffer with its source. Otherwise, open the current buffer’s contents as HTML.</dd> 
<dt>lineInfo()</dt> 
<dd>Display information about the current line.</dd> 
<dt>searchForward(), searchBackward()</dt> 
<dd>Search forward/backward for a string in the current buffer.</dd> 
<dt>isearchForward(), isearchBackward()</dt> 
<dd>Incremental-search forward/backward for a string, highlighting the first result.</dd> 
<dt>gotoLine(n?)</dt> 
<dd>Go to the line passed as the first argument.</dd>
</dl>
<p>If no arguments were specified, an input window for entering a line is shown.</p>
<dl> 
<dt>searchNext(n = 1), searchPrev(n = 1)</dt> 
<dd>Jump to the nth next/previous search result.</dd> 
<dt>peek()</dt> 
<dd>Display an alert message of the current URL.</dd> 
<dt>peekCursor()</dt> 
<dd>Display an alert message of the URL or title under the cursor. Multiple calls allow cycling through the two. (i.e. by default, press u once -&gt; title, press again -&gt; URL)</dd> 
<dt>showFullAlert()</dt> 
<dd>Show the last alert inside the line editor.</dd> 
<dt>ask(prompt)</dt> 
<dd>Ask the user for confirmation. Returns a promise which resolves to a boolean value indicating whether the user responded with yes.</dd>
</dl>
<p>Can be used to implement an exit prompt like this:</p><dl> 
 
<dd> <pre>q = 'pager.ask(&quot;Do you want to exit Chawan?&quot;).then(x =&gt; x ? pager.quit() : void 0)'
    </pre> </dd>
</dl> <dl> 
<dt>askChar(prompt)</dt> 
<dd>Ask the user for any character.</dd>
</dl>
<p>Like pager.ask, but the return value is a character.</p>
<dl> 
<dt>clipboardWrite(s)</dt> 
<dd>Write s to the clipboard (copy). By default, it tries using OSC 52; if that fails, it tries to run external.copy-cmd (defaults to xsel).</dd>
</dl>
<p>Returns true if the copy succeeded, false otherwise. (There may be false positives in case OSC 52 is used and the terminal doesn’t consume the text, although Chawan will try its best to avoid this.)</p>
<dl> 
<dt>extern(cmd, options = {env: { ... }, suspend: true, wait: false})</dt> 
<dd>Run an external command cmd.</dd>
</dl>
<p>By default, the $CHA_URL and $CHA_CHARSET variables are set; change this using the env option. options.suspend suspends the pager while the command is being executed, and options.wait makes it so the user must press a key before the pager is resumed. Returns true if the command exited successfully, false otherwise.</p>
<dl> 
<dt>externCapture(cmd)</dt> 
<dd>Like extern(), but redirect the command’s stdout string into the result. null is returned if the command wasn’t executed successfully, or if the command returned a non-zero exit value.</dd> 
<dt>externInto(cmd, ins)</dt> 
<dd>Like extern(), but redirect ins into the command’s standard input stream. true is returned if the command exits successfully, false otherwise.</dd> 
<dt>externFilterSource(cmd, buffer = null, contentType = null)</dt> 
<dd>Redirects the specified (or if buffer is null, the current) buffer’s source into cmd.</dd>
</dl>
<p>Then, it pipes the output into a new buffer, with the content type contentType (or, if contentType is null, the original buffer’s content type). Returns undefined. (It should return a promise; TODO.)</p>
<dl> 
<dt>openEditor(text)</dt> 
<dd>Open “text” in the command configured as external.editor (this is typically just $EDITOR.)</dd>
</dl>
<p>If the editor signals an error (crash or non-zero exit code), null is returned. Otherwise, the user’s input is returned as a string.</p>
<dl> 
<dt>openMenu(x = pager.cursorx - pager.fromx, y = pager.cursory - pager.fromy)</dt> 
<dd>Opens the context menu at the specified x/y positions.</dd> 
<dt>closeMenu()</dt> 
<dd>Closes the menu if it is opened.</dd> 
<dt>buffer</dt> 
<dd>Getter for the currently displayed buffer. Returns a Buffer object; see below.</dd> 
<dt>menu</dt> 
<dd>Getter for the currently displayed menu. Returns a Select object.</dd> 
<dt>navDirection</dt> 
<dd>The direction the user last moved in the buffer list using traverse. Possible values are prev, next, any.</dd> 
<dt>revDirection</dt> 
<dd>Equivalent to Pager.oppositeDir(pager.navDirection).</dd>
</dl>
<p>Also, the following static function is defined on Pager itself:</p>
<dl> 
<dt>Pager.oppositeDir(dir)</dt> 
<dd>Return a string representing the direction opposite to dir.</dd>
</dl>
<p>For “next”, this is “prev”; for “prev”, “next”; for “any”, it’s the same.</p> <h3>Buffer</h3>
<p>Each buffer is exposed as an object that implements the Buffer interface. To get a reference to the currently displayed buffer, use pager.buffer.</p>
<p>Note the quirk mentioned above where Pager dispatches unknown properties onto the current buffer.</p>
<p>Following properties (functions/getters) are defined by Buffer:</p>
<dl> 
<dt>cursorUp(n = 1), cursorDown(n = 1)</dt> 
<dd>Move the cursor upwards/downwards by n lines, or if n is unspecified, by 1.</dd> 
<dt>cursorLeft(n = 1), cursorRight(n = 1)</dt> 
<dd>Move the cursor to the left/right by n cells, or if n is unspecified, by 1.</dd>
</dl>
<p>Note: n right now represents cells, but really it should represent characters. (The difference is that numbered cursorLeft or cursorRight is currently broken for double-width chars.)</p>
<dl> 
<dt>cursorLineBegin(), cursorLineEnd()</dt> 
<dd>Move the cursor to the first/last cell of the line.</dd> 
<dt>cursorLineTextStart()</dt> 
<dd>Move the cursor to the first non-blank character of the line.</dd> 
<dt>cursorNextWord(), cursorNextViWord(), cursorNextBigWord()</dt> 
<dd>Move the cursor to the beginning of the next word.</dd> 
<dt>cursorPrevWord(), cursorPrevViWord(), cursorPrevBigWord()</dt> 
<dd>Move the cursor to the end of the previous word.</dd> 
<dt>cursorWordEnd(), cursorViWordEnd(), cursorBigWordEnd()</dt> 
<dd>Move the cursor to the end of the current word, or if already there, to the end of the next word.</dd> 
<dt>cursorWordBegin(), cursorViWordBegin(), cursorBigWordBegin()</dt> 
<dd>Move the cursor to the beginning of the current word, or if already there, to the end of the previous word.</dd> 
<dt>async getCurrentWord(x = this.cursorx, y = this.cursory)</dt> 
<dd>Returns the word currently under the cursor as a string.</dd> 
<dt>cursorNextLink(), cursorPrevLink()</dt> 
<dd>Move the cursor to the beginning of the next/previous clickable element.</dd> 
<dt>cursorLinkNavDown(n = 1), cursorLinkNavUp(n = 1)</dt> 
<dd>Move the cursor to the beginning of the nth next/previous clickable element. Buffer scrolls pagewise, wrap to beginning/end if content is less than one page length.</dd> 
<dt>cursorNextParagraph(n = 1), cursorPrevParagraph(n = 1)</dt> 
<dd>Move the cursor to the beginning/end of the nth next/previous paragraph.</dd> 
<dt>cursorNthLink(n = 1)</dt> 
<dd>Move the cursor to the nth link of the document.</dd> 
<dt>cursorRevNthLink(n = 1)</dt> 
<dd>Move the cursor to the nth link of the document, counting backwards from the document’s last line.</dd> 
<dt>pageUp(n = 1), pageDown(n = 1), pageLeft(n = 1), pageRight(n = 1)</dt> 
<dd>Scroll up/down/left/right by n pages.</dd> 
<dt>halfPageUp(n = 1), halfPageDown(n = 1), halfPageLeft(n = 1), halfPageRight(n = 1)</dt> 
<dd>Scroll up/down/left/right by n half pages.</dd> 
<dt>scrollUp(n = 1), scrollDown(n = 1), scrollLeft(n = 1), scrollRight(n = 1)</dt> 
<dd>Scroll up/down/left/right by n lines.</dd> 
<dt>click(n = 1)</dt> 
<dd>Click the HTML element currently under the cursor. n controls the number of clicks, e.g. n = 2 is a double click. (The number of clicks is only relevant in JS apps.)</dd> 
<dt>cursorFirstLine(), cursorLastLine()</dt> 
<dd>Move to the first/last line in the buffer.</dd> 
<dt>cursorTop(), cursorMiddle(), cursorBottom()</dt> 
<dd>Move to the first/middle/bottom line on the screen. (Equivalent to H/M/L in vi.)</dd> 
<dt>lowerPage(n = this.cursory)</dt> 
<dd>Move cursor to line n, then scroll up so that the cursor is on the top line on the screen. (zt in vim.)</dd> 
<dt>lowerPageBegin(n = this.cursory)</dt> 
<dd>Move cursor to the first non-blank character of line n, then scroll up so that the cursor is on the top line on the screen. (z&lt;CR&gt; in vi.)</dd> 
<dt>centerLine(n = this.cursory)</dt> 
<dd>Center screen around line n. (zz in vim.)</dd> 
<dt>centerLineBegin(n = this.cursory)</dt> 
<dd>Center screen around line n, and move the cursor to the line’s first non-blank character. (z. in vi.)</dd> 
<dt>raisePage(n = this.cursory)</dt> 
<dd>Move cursor to line n, then scroll down so that the cursor is on the top line on the screen. (zb in vim.)</dd> 
<dt>raisePageBegin(n = this.cursory)</dt> 
<dd>Move cursor to the first non-blank character of line n, then scroll up so that the cursor is on the last line on the screen. (z^ in vi.)</dd> 
<dt>nextPageBegin(n = this.cursory)</dt> 
<dd>If n was given, move to the screen before the nth line and raise the page. Otherwise, go to the previous screen’s last line and raise the page. (z+ in vi.)</dd> 
<dt>cursorLeftEdge(), cursorMiddleColumn(), cursorRightEdge()</dt> 
<dd>Move to the first/middle/last column on the screen.</dd> 
<dt>centerColumn()</dt> 
<dd>Center screen around the current column.</dd> 
<dt>findPrevMatch(regex, x, y, wrap = false, n = 1), findNextMatch(regex, x, y, wrap = false, n = 1)</dt> 
<dd>Find the previous/next match for a regex.</dd>
</dl>
<p>regex is a RegExp object (e.g. from /this syntax/). x and y are the starting position in the buffer, wrap determines whether or not the search should wrap over the document, and n is the count of occurrences to be found. Returns an array of the elements [x, y, w] where x and y are the matched coordinates and w the width of the matched text. If no match is found, the result is [-1, -1, 0].</p>
<dl> 
<dt>findNextMark(x = this.cursorx, y = this.cursory), findPrevMark(x = this.cursorx, y = this.cursory)</dt> 
<dd>Find the next/previous mark after/before x, y, if any; and return its id (or null if none were found.)</dd> 
<dt>setMark(id, x = this.cursorx, y = this.cursory)</dt> 
<dd>Set a mark at (x, y) using the name id.</dd>
</dl>
<p>Returns true if no other mark exists with id. If one already exists, it will be overridden and the function returns false.</p>
<dl> 
<dt>clearMark(id)</dt> 
<dd>Clear the mark with the name id. Returns true if the mark existed, false otherwise.</dd> 
<dt>gotoMark(id)</dt> 
<dd>If the mark id exists, jump to its position and return true. Otherwise, do nothing and return false.</dd> 
<dt>gotoMarkY(id)</dt> 
<dd>If the mark id exists, jump to the beginning of the line at its Y position and return true. Otherwise, do nothing and return false.</dd> 
<dt>getMarkPos(id)</dt> 
<dd>If the mark id exists, this returns its position as an array where the first element is the X position and the second element is the Y position. Otherwise it returns null.</dd> 
<dt>cursorToggleSelection(n = 1, opts = {selectionType: &quot;normal&quot;})</dt> 
<dd>Start a vim-style visual selection. The cursor is moved to the right by n cells.</dd>
</dl>
<p>selectionType may be “normal” (regular selection), “line” (line-based selection) and “column” (column-based selection).</p>
<dl> 
<dt>getSelectionText()</dt> 
<dd>Get the currently selected text.</dd>
</dl>
<p>Returns a promise, so consumers must await it to get the text.</p>
<dl> 
<dt>markURL()</dt> 
<dd>Convert URL-like strings to anchors on the current page.</dd> 
<dt>showLinkHints()</dt> 
<dd>Display link hints on the page. Mainly intended for the built-in toggleLinkHints command.</dd>
</dl>
<p>Returns an array of objects with x representing the x position, y the y position of a link.</p>
<dl> 
<dt>toggleImages()</dt> 
<dd>Toggle display of images in this buffer.</dd> 
<dt>saveLink()</dt> 
<dd>Save URL pointed to by the cursor.</dd> 
<dt>saveSource()</dt> 
<dd>Save the source of this buffer.</dd> 
<dt>setCursorX(x), setCursorY(y), setCursorXY(x, y), setCursorXCenter(x), setCursorYCenter(y), setCursorXYCenter(x, y)</dt> 
<dd>Set the cursor position to x and y respectively, scrolling the view if necessary.</dd>
</dl>
<p>Variants that end with “Center” will also center the screen around the position if it is outside the screen.</p>
<dl> 
<dt>setFromX(x), setFromY(y), setFromXY(x, y)</dt> 
<dd>Set the starting position of the displayed area on the screen.</dd> 
<dt>find(dir)</dt> 
<dd>Find the next buffer in the list in a specific direction.</dd>
</dl>
<p>Possible values of dir are “prev”, “next”, and “any”. “next” and “prev” return the next/previous buffer respectively, while “any” returns either “prev”, or if it’s null, “next”.</p>
<dl> 
<dt>url</dt> 
<dd>Getter for the buffer’s URL. Note: this returns a URL object, not a string.</dd> 
<dt>hoverTitle, hoverLink, hoverImage</dt> 
<dd>Getter for the string representation of the element title/link/image currently under the cursor. Returns the empty string if no title is found.</dd> 
<dt>cursorx, cursory</dt> 
<dd>The x/y position of the cursor inside the buffer.</dd>
</dl>
<p>Note that while the status line display is 1-indexed, these values are 0-indexed (i.e. cursory = 0 is the first line).</p>
<dl> 
<dt>fromx, fromy</dt> 
<dd>The x/y position of the first line displayed on the screen.</dd> 
<dt>numLines</dt> 
<dd>The number of lines currently loaded in the buffer.</dd> 
<dt>width, height</dt> 
<dd>The width and height of the buffer’s window (i.e. the visible part of the canvas).</dd> 
<dt>process</dt> 
<dd>The process ID of the buffer.</dd> 
<dt>title</dt> 
<dd>Text from the title element, or the buffer’s URL if there is no title.</dd> 
<dt>next</dt> 
<dd>Next buffer in the buffer list. May be null.</dd> 
<dt>prev</dt> 
<dd>Previous buffer in the buffer list. May be null.</dd> 
<dt>select</dt> 
<dd>Reference to the current select element’s widget, or null if no select element is open.</dd>
</dl>
<p>This object implements the Select interface, which is somewhat compatible with the Buffer interface with some exceptions. (TODO: elaborate)</p> <h3>LineEdit</h3>
<p>The line editor at the bottom of the screen is exposed to the JavaScript context as globalThis.line, or simply line, and implements the LineEdit interface.</p>
<p>Note that there is no single LineEdit object; a new one is created every time the line editor is opened, and when the line editor is closed, globalThis.line simply returns null.</p>
<p>Following properties (functions/getters) are defined by LineEdit:</p>
<dl> 
<dt>submit()</dt> 
<dd>Submit line.</dd> 
<dt>cancel()</dt> 
<dd>Cancel operation.</dd> 
<dt>backspace()</dt> 
<dd>Delete character before cursor.</dd> 
<dt>delete()</dt> 
<dd>Delete character after cursor.</dd> 
<dt>clear()</dt> 
<dd>Clear text before cursor.</dd> 
<dt>kill()</dt> 
<dd>Clear text after cursor.</dd> 
<dt>clearWord()</dt> 
<dd>Delete word before cursor.</dd> 
<dt>killWord()</dt> 
<dd>Delete word after cursor.</dd> 
<dt>backward(), forward()</dt> 
<dd>Move cursor backward/forward by one character.</dd> 
<dt>nextWord(), prevWord()</dt> 
<dd>Move cursor to the next/previous word by one character.</dd> 
<dt>begin(), end()</dt> 
<dd>Move cursor to the beginning/end of the line.</dd> 
<dt>escape()</dt> 
<dd>Ignore keybindings for next character.</dd> 
<dt>nextHist(), prevHist()</dt> 
<dd>Jump to the previous/next history entry.</dd> 
<dt>text</dt> 
<dd>The currently entered text.</dd>
</dl> <h3>See also</h3>
<p><b>cha</b>(1) <b>cha-config</b>(5)</p>
