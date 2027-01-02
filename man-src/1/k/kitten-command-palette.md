---
title: "kitten-command-palette(1)"
name: "kitten-command-palette"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kitten-command-palette/"
description: "kitten-command-palette – Browse and trigger keyboard shortcuts and actions"
---

<p>kitten-command-palette - Browse and trigger keyboard shortcuts and actions</p> <h2>Overview</h2>
<p>The command palette lets you browse, search and trigger all keyboard shortcuts and actions in <i>kitty</i> from a single searchable overlay. Press <b>ctrl+shift+f3</b> to open it (default: <b>Ctrl</b>+<b>Shift</b>+<b>F3</b>).</p> <p>The command palette showing search results for <b>win close</b>. (images not supported)</p><p>All mapped actions (those with a keyboard shortcut) and unmapped actions (those available but not bound to any key) are listed, organized by category. Mouse bindings are shown in a separate section. Simply type to search, select a result, and press <b>Enter</b> to run it.</p> <h2>Searching</h2>
<p>As you type into the search bar, the palette filters results in real time. Matching is case-insensitive and works across three columns simultaneously: the <b>key</b> (keyboard shortcut), the <b>action</b> name, and the <b>category</b>. Matched characters are highlighted so you can see exactly where each term hit.</p> <dl> 
<dt><b>Multiple words</b></dt> 
<dd>Separate your terms with spaces. Typing <b>scroll page</b> looks for items that contain <i>scroll</i> and <i>page</i> anywhere across the key, action, or category columns. Items that match more of your terms are ranked higher than those that match fewer.</dd> 
<dt><b>How individual words are matched</b></dt> 
<dd>Each word in your query is compared against every word in the three columns. The best match wins and determines the item's score for that term:</dd>
</dl> <ul> <li><i>Exact word</i> — the query word equals a column word exactly (highest score).</li> <li><i>Prefix</i> — the column word starts with the query word, e.g. <b>scr</b> matches <b>scroll</b>.</li> <li><i>Typo tolerance</i> — for words of four characters or longer, a single typo (one character inserted, deleted, or substituted) still produces a match, and two typos give a lower-scoring match.</li>
</ul>
<p>An item appears in the results as long as at least one query word matches something. Items where more query words match rank above those where fewer match.</p>
<dl> 
<dt><b>Compound names</b></dt> 
<dd>Delimiters such as <b>_</b>, <b>+</b>, <b>/</b>, and <b>-</b> are kept intact inside a query word, so you can search for compound action names as a unit. Typing <b>mouse_selection</b> first tries to find that exact substring in each column. If that fails, it splits the token into its parts (<b>mouse</b> and <b>selection</b>) and matches each part independently against the column words.</dd> 
<dt><b>Ranking</b></dt> 
<dd>When multiple items match the same query, they are sorted by:</dd>
</dl> <dl> 
<dt>1.</dt> 
<dd>Number of query words that matched (more is better).</dd> 
<dt>2.</dt> 
<dd>Score on the action column (action matches outrank key or category matches).</dd> 
<dt>3.</dt> 
<dd>Score on the key column.</dd> 
<dt>4.</dt> 
<dd>Score on the category column.</dd> 
<dt>5.</dt> 
<dd>Shorter action name as a tiebreaker (more specific results first).</dd>
</dl>
<h2>Keyboard controls</h2>
<p>The following keys are available while the command palette is open:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Key</td> <td>Action</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Any text</td> <td>Filter results by typing a search query</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>Enter</b></td> <td>Run the selected action</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>Escape</b></td> <td>Clear the search query, or close the palette if the query is already empty</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>Up</b> / <b>Ctrl</b>+<b>K</b> / <b>Ctrl</b>+<b>P</b></td> <td>Move selection up</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>Down</b> / <b>Ctrl</b>+<b>J</b> / <b>Ctrl</b>+<b>N</b></td> <td>Move selection down</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>Page Up</b></td> <td>Move selection up by a page</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>Page Down</b></td> <td>Move selection down by a page</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>Home</b></td> <td>Jump to the first result</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>End</b></td> <td>Jump to the last result</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>Backspace</b></td> <td>Delete the last character from the query</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>F12</b></td> <td>Toggle display of unmapped actions</td> </tr> <tr> <td style="border-right-style: solid;">Mouse click</td> <td>Select and run the clicked action</td> </tr>
</table> <h2>Unmapped actions</h2>
<p>By default, the palette shows both mapped actions (those bound to a shortcut) and unmapped actions (those with no shortcut assigned). Unmapped actions appear with an <b>(unmapped)</b> label in the key column. Press <b>F12</b> to toggle their visibility. This preference is remembered across sessions.</p>
<p>Unmapped actions are useful for discovering functionality that you may not have configured a shortcut for. You can run them directly from the palette, or note the action name and add a mapping in <b>kitty.conf</b>.</p> <h2>Custom keyboard modes</h2>
<p>If you have defined custom keyboard modes in your configuration, their bindings appear under separate mode headers in the palette. The <b>push_keyboard_mode</b> bindings are grouped with the target mode they activate, making it easy to see how to enter each mode alongside its shortcuts.</p> <h2>Configuration</h2>
<p>The default mapping to open the command palette is:</p> 
<pre>map kitty_mod+f3 command_palette
</pre>
<p>You can change this in <b>kitty.conf</b> like any other mapping. For example:</p> 
<pre>map ctrl+p command_palette
</pre>
<h2>Author</h2>
<p>Kovid Goyal</p> <h2>Copyright</h2>
<p>2026, Kovid Goyal</p>
