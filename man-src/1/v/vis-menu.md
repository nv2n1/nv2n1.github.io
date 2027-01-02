---
title: "vis-menu(1)"
name: "vis-menu"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vis-menu/"
description: "vis-menu – Interactively select an item from a list"
---

<p><code>vis-menu</code> – Interactively select an item from a list</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>vis-menu</code></td> <td>[<code>-i</code>] [<code>-t</code> | <code>-b</code>] [<code>-p</code> <var>prompt</var>] [<code>-l</code> <var>lines</var>] [<var>initial</var>]</td> </tr>
</table><table> <tr> <td><code>vis-menu</code></td> <td>[<code>-v</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>vis-menu</code> allows a user to interactively select one item from a list of options. A newline-separated list of items is read from standard input, then the list of items is drawn directly onto the terminal so the user may select one. Finally, the selected item is printed to standard output.</p>
<p>For information on actually navigating the menu, see USAGE below.</p>
<dl> 
<dt><code>-i</code></dt> 
<dd>Use case-insensitive comparison when filtering items.</dd> 
<dt><code>-t</code> | <code>-b</code></dt> 
<dd>Normally, the menu is displayed on the current line of the terminal. When <code>-t</code> is provided, the menu will always be drawn on the top line of the terminal. When <code>-b</code> is provided, the menu will always be drawn on the bottom line.</dd> 
<dt><code>-p</code> <var>prompt</var></dt> 
<dd>Display <var>prompt</var> before the list of items.</dd> 
<dt><code>-l</code> <var>lines</var></dt> 
<dd>Normally, the list is displayed with all the items side-by-side on a single line, which is space-efficient but does not show many items at a time, especially if some of them are long. When <code>-l</code> is provided, the list is displayed with each item on its own line, <var>lines</var> lines high. If there are more than <var>lines</var> items in the list, the user can scroll through them with the arrow keys, just like in the regular horizontal mode.</dd> 
<dt><var>initial</var></dt> 
<dd>The user can type into a text field to filter the list of items as well as scrolling through them. If supplied, <var>initial</var> is used as the initial content of the text field.</dd> 
<dt><code>-v</code></dt> 
<dd>Instead of displaying an interactive menu, <code>vis-menu</code> prints its version number to standard output and exits.</dd>
</dl> <h2>USAGE</h2>
<p><code>vis-menu</code> displays the prompt (if any), a text field, and a list of items. Normally these are presented side-by-side in a single line, but if the <code>-l</code> flag is given, the prompt and typing area will be on the first line, and list items on the following lines.</p>
<p>The following commands are available:</p>
<dl> 
<dt><b>Enter</b></dt> 
<dd>selects the currently-highlighted list item and exits.</dd> 
<dt><b>Control-\</b> or <b>Control-]</b></dt> 
<dd>selects the current contents of the text field (even if it does not appear in the list) and exits.</dd> 
<dt><b>ESC ESC</b> or <b>Control-C</b></dt> 
<dd>exit without selecting any item.</dd> 
<dt><b>Down</b> or <b>Control-N</b></dt> 
<dd>scroll forward through the available list items.</dd> 
<dt><b>Up</b> or <b>Control-P</b></dt> 
<dd>scroll backward through the available list items.</dd> 
<dt><b>Right</b> or <b>Control-F</b></dt> 
<dd>move the cursor forward through the typed text, and scroll through the available list items.</dd> 
<dt><b>Left</b> or <b>Control-B</b></dt> 
<dd>move the cursor backward through the typed text, and scroll through the available list items.</dd> 
<dt><b>PageUp</b> or <b>Control-V</b></dt> 
<dd>scrolls to show the previous page of list items.</dd> 
<dt><b>PageDown</b> or <b>Meta-v</b></dt> 
<dd>scrolls to show the next page of list items.</dd> 
<dt><b>Home</b> or <b>Control-A</b></dt> 
<dd>move the cursor to the beginning of the text field or scroll to the first item in the list.</dd> 
<dt><b>End</b> or <b>Control-E</b></dt> 
<dd>move the cursor to the end of the text field or scroll to the last item in the list.</dd> 
<dt><b>Meta-b</b></dt> 
<dd>moves the cursor to the beginning of the current word in the text field.</dd> 
<dt><b>Meta-f</b></dt> 
<dd>moves the cursor past the end of the current word in the text field.</dd> 
<dt><b>Tab</b></dt> 
<dd>copies the content of the selected list item into the text field. This is almost, but not quite, like tab completion.</dd> 
<dt><b>Delete</b> or <b>Control-D</b></dt> 
<dd>delete the character in the text field under the cursor.</dd> 
<dt><b>Backspace</b></dt> 
<dd>deletes the character in the text field to the left of the cursor.</dd> 
<dt><b>Meta-d</b></dt> 
<dd>deletes the characters in the text field from the character under the cursor to the next space.</dd> 
<dt><b>Control-K</b></dt> 
<dd>deletes the characters in the text field from the character under the cursor to the end.</dd> 
<dt><b>Control-U</b></dt> 
<dd>deletes the characters in the text field from the beginning up to (but not including) the character under the cursor.</dd> 
<dt><b>Control-W</b></dt> 
<dd>deletes the characters in the text field from the previous space up to (but not including) the character under the cursor.</dd>
</dl>
<p>All other non-control characters will be inserted into the text field at the current cursor position.</p>
<p>When there is text in the text field, only list items that include the given text will be shown. If the text contains one or more spaces, each space-delimited string is a separate filter and only items matching every filter will be shown.</p>
<p>If the user filters out all the items from the list, then hits Enter to select the “currently highlighted” item, the text they typed will be returned instead.</p> <h2>EXAMPLES</h2>
<p>Here's a shell-script that allows the user to choose a number from one to 10:</p> <pre>NUMBER=$(seq 1 10 | vis-menu -p &quot;Choose a number&quot;)
if [ $? -eq 0 ]; then
	echo &quot;You chose: $NUMBER&quot;
else
	echo &quot;You refused to choose a number, or an error occurred.&quot;
fi</pre> <h2>DIAGNOSTICS</h2>
<p>The <code>vis-menu</code> utility exits 0 if the user successfully selected an item from the list, and 1 if the user cancelled.</p>
<p>If an internal error occurs, the <code>vis-menu</code> utility prints a message to standard error and terminates with an exit status greater than 1. Potential error conditions include being unable to allocate memory, being unable to read from standard input, or being run without a controlling terminal.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-dmenu/">dmenu</a>(1), slmenu(1), vis(1)</p> <h2>HISTORY</h2>
<p>The original model for a single line menu reading items from standard input was <a href="/docs/linux/man/1-dmenu/">dmenu</a>(1) which implements the idea for X11. <code>dmenu</code> is available from <code>http://tools.suckless.org/dmenu/</code></p>
<p>The code was subsequently re-worked for ANSI terminal output as slmenu(1) which is available from <code>https://bitbucket.org/rafaelgg/slmenu/</code></p>
<p>Since <code>slmenu</code> did not appear to be maintained, it was forked to become <code>vis-menu</code> to be distributed with vis(1).</p>
