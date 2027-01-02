---
title: "dhexrc(5)"
name: "dhexrc"
section: "5"
letter: "d"
url: "/docs/linux/man/5-dhexrc/"
description: "dhexrc – Configuration File for dhex"
---

<p><code>dhexrc</code> – Configuration File for dhex</p> <h2>DESCRIPTION</h2>
<p>dhexrc is the configuration file that specifies the colorscheme and the key translation tab for dhex(1), Upon starting the program, it is being read and parsed. It is being written and/or created after invoking the keyboard setup.</p> <h3>EXAMPLE</h3>
<p>A typical .dhexrc file looks like this: <br/> ‘<code>#DHEXCOLORSCHEME</code>’ <br/> ‘<code>#VERSION 0</code>’ <br/> ‘<code>#possible colors are: BLACK,RED,GREEN,YELLOW,BLUE,MAGENTA,CYAN,WHITE</code>’ <br/> ‘<code>#possible extra flags are: UNDERLINE,REVERSE,BLINK,DIM,BOLD</code>’ <br/> ‘<code>BRACKETS: FG=BLACK,BG=BLACK,BOLD</code>’ <br/> ‘<code>HEXFIELD: FG=WHITE,BG=BLACK</code>’ <br/> ‘<code>INPUT: FG=BLACK,BG=WHITE</code>’ <br/> ‘<code>CURSOR: FG=WHITE,BG=BLACK</code>’ <br/> ‘<code>TEXT: FG=WHITE,BG=BLACK,BOLD</code>’ <br/> ‘<code>MENU_NORMAL: FG=CYAN,BG=BLACK</code>’ <br/> ‘<code>MENU_HIGHLIGHT: FG=BLACK,BG=CYAN</code>’ <br/> ‘<code>MENU_HOTKEY: FG=YELLOW,BG=BLACK,BOLD</code>’ <br/> ‘<code>MENU_HOTKEY_HI: FG=YELLOW,BG=CYAN,BOLD</code>’ <br/> ‘<code>FRAME: FG=BLUE,BG=BLACK,BOLD</code>’ <br/> ‘<code>NORMAL_DIFF: FG=YELLOW,BG=BLACK</code>’ <br/> ‘<code>CURSOR_DIFF: FG=YELLOW,BG=WHITE,BOLD</code>’ <br/> ‘<code>HEADLINE: FG=BLUE,BG=BLACK,BOLD</code>’ <br/> ‘<code>HEADER: FG=BLACK,BG=CYAN</code>’ <br/> ‘<code>KEYF1:1b 5b 31 31 7e</code>’ <br/> ‘<code>KEYF2:1b 5b 31 32 7e</code>’ <br/> ‘<code>KEYF3:1b 5b 31 33 7e</code>’ <br/> ‘<code>KEYF4:1b 5b 31 34 7e</code>’ <br/> ‘<code>KEYF5:1b 5b 31 35 7e</code>’ <br/> ‘<code>KEYF6:1b 5b 31 37 7e</code>’ <br/> ‘<code>KEYF7:1b 5b 31 38 7e</code>’ <br/> ‘<code>KEYF8:1b 5b 31 39 7e</code>’ <br/> ‘<code>KEYF9:1b 5b 32 30 7e</code>’ <br/> ‘<code>KEYF10:1b 5b 32 31 7e</code>’ <br/> ‘<code>KEYESC:1b</code>’ <br/> ‘<code>KEYBACKSPACE:08</code>’ <br/> ‘<code>KEYDEL:7f</code>’ <br/> ‘<code>KEYENTER:0a</code>’ <br/> ‘<code>KEYTAB:09</code>’ <br/> ‘<code>KEYUP:1b 5b 41</code>’ <br/> ‘<code>KEYDOWN:1b 5b 42</code>’ <br/> ‘<code>KEYRIGHT:1b 5b 43</code>’ <br/> ‘<code>KEYLEFT:1b 5b 44</code>’ <br/> ‘<code>KEYPGUP:1b 5b 35 7e</code>’ <br/> ‘<code>KEYPGDOWN:1b 5b 36 7e</code>’ <br/> ‘<code>KEYHOME:1b 5b 37 7e</code>’ <br/> ‘<code>KEYEND:1b 5b 38 7e</code>’</p> <h2>OPTIONS</h2>
<p>In the example above, the dhexrc file has three distinct sections: A comment section, a color section and a key conversion tab section.</p> <h3>Comments</h3>
<p>Comments are indicated with a '#' character. Everything afterwards in a line is being ignored when parsing the file</p> <h3>Color section</h3>
<p>There are 14 color groups. Each of the color group has a foreground color, a background color and some extra flags, coming from ncurses. The foreground color is being defined by <code>FG=</code> while the background color is being defined by <code>BG=.</code> They and the extra flags are being separated by ','. Possible colors are <code>BLACK</code>, <code>GREEN</code>, <code>RED</code>, <code>YELLOW</code>, <code>BROWN</code>, <code>BLUE</code>, <code>MAGENTA</code>, <code>WHITE</code>, and exclusively as foreground colors <code>LIGHTBLACK</code>, <code>LIGHTGREEN</code>, <code>LIGHTRED</code>, <code>LIGHTYELLOW</code>, <code>LIGHTBROWN</code>, <code>LIGHTBLUE</code>, <code>LIGHTMAGENTA</code> and <code>LIGHTWHITE.</code> Valid extra flags are <code>UNDERLINE</code>, <code>REVERSE</code>, <code>BLINK</code>, <code>DIM</code> and <code>BOLD</code>.</p>
<p>The color pairs are as followed:</p>
<dl> 
<dt>BRACKETS:</dt> 
<dd>This specifies the color for the brackets around text fields.</dd> 
<dt>HEXFIELD:</dt> 
<dd>This specifies the color in which the file's content is being shown.</dd> 
<dt>INPUT:</dt> 
<dd>When entering text, it is in this color.</dd> 
<dt>CURSOR:</dt> 
<dd>The cursor in the hex field has this color.</dd> 
<dt>TEXT:</dt> 
<dd>This color is for informative text as well as for text fields which are not taking input yet.</dd> 
<dt>MENU_NORMAL:</dt> 
<dd>Menu items which are not selected belong into this color group.</dd> 
<dt>MENU_HIGHLIGHT:</dt> 
<dd>The selected menu item gets this special color.</dd> 
<dt>MENU_HOTKEY:</dt> 
<dd>Hotkeys for menu items are visually distinct from the rest of the text because they have this color.</dd> 
<dt>MENU_HOTKEY_HI:</dt> 
<dd>If the actual menu item has a hotkey, it is shown in this color.</dd> 
<dt>FRAME:</dt> 
<dd>Some screens have frames. Those frames have this color.</dd> 
<dt>NORMAL_DIFF:</dt> 
<dd>Differences in the file's content (either because of changes or because dhex is running in diff mode) are indicated by this color.</dd> 
<dt>CURSOR_DIFF:</dt> 
<dd>If the cursor is on one of those differences, it will have this color.</dd> 
<dt>HEADLINE:</dt> 
<dd>On top of the screen, there is a headline. Which is shown in this color.</dd> 
<dt>HEADER:</dt> 
<dd>In the headline, there are brackets. Within those brackets is the header. It tells you what the window is all about.</dd>
</dl> <h3>Key conversion tab section</h3>
<p>When pressing a &quot;standard&quot; key, something which can be mapped directly to an ascii character, only this character will end up in ncurses' buffer. However, pressing special keys like (for example) <code>F1</code> or <code>ALT+6</code> will produce longer sequences. Mapping those sequences back to a specific key is the job of the key conversion tab. (I was dissatisfied how ncurses handled this on its own). The sequences are called (in order) <code>KEYF1</code>, <code>KEYF2</code>, <code>KEYF3</code>, <code>KEYF4</code>, <code>KEYF5</code>, <code>KEYF6</code>, <code>KEYF7</code>, <code>KEYF8</code>, <code>KEYF9</code>, <code>KEYF10</code>, <code>KEYESC</code>, <code>KEYBACKSPACE</code>, <code>KEYDEL</code>, <code>KEYENTER</code>, <code>KEYTAB</code>, <code>KEYUP</code>, <code>KEYDOWN</code>, <code>KEYRIGHT</code>, <code>KEYLEFT</code>, <code>KEYPGUP</code>, <code>KEYPGDOWN</code>, <code>KEYHOME</code> and <code>KEYEND</code>.</p>
<p>Sequences itself are a string of lower case hex-values, each two nibbles long. Currently, there is no way of adding an alternative sequence to the same key.</p>
<p>It is possible that the sequence made up of hex values does not REALLY belong to the key. (For example if F2 was pressed in the setup program when F1 was prompted). However, when this sequence ends up in the ncurses buffer, it is being interpreted as if that key was pressed.</p> <h2>BUGS</h2>
<p>Report bugs to ⟨dettus@dettus.net⟩. Make sure to include DHEX somewhere in the subject.</p> <h2>AUTHOR</h2>
<p>Written by Thomas Dettbarn</p> <h2>SEE ALSO</h2>
<p>dhex(1), dhex_markers(5), dhex_searchlog(5)</p>
