---
title: "jome(1)"
name: "jome"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jome/"
description: "jome – a keyboard centric desktop emoji picker"
---

<p>jome – a keyboard centric desktop emoji picker</p> <h2>SYNOPSIS</h2>
<pre><code>jome [-f cp [-p PREFIX]] [-n] [-V] [-t (L | ML | M | MD | D)]
     [-c CMD] [-b] [-q | -s NAME]
     [-d] [-C] [-L] [-R] [-k]
     [-w (16 | 24 | 32 | 40 | 48)] [-P] [-H COUNT]</code></pre><h2>DESCRIPTION</h2>
<p><b>jome</b> (joh·mee) is a keyboard centric emoji picker desktop application.</p>
<p>jome’s sole purpose is to help you <i>pick</i> an emoji. In other words, it doesn’t really care what you do with the chosen emoji afterwards: you can leverage tools such as <b><a href="/docs/linux/man/1-xdotool/">xdotool</a></b>(1) to “type” it or <b>xsel</b>(1) to copy it to the clipboard. See the “Type the accepted emoji” section below and the <b>-c</b> option for a starting point.</p>
<p>When you accept an emoji (with the keyboard or with the mouse), jome prints the UTF-8 emoji or the Unicode codepoints (see the <b>-f</b> option), with an optional prefix (see the <b>-p</b> option) for each codepoint, to the standard output.</p>
<p>Additionally, jome can:</p>

<p>•Copy the UTF-8 emoji or the Unicode codepoints to the clipboard.</p><p>See the <b>-b</b> option.</p> 
<p>•Execute a custom command which sends the UTF-8 emoji or the Unicode codepoints, with an optional prefix for each codepoint, as its last argument(s).</p><p>See the <b>-c</b> option.</p> 
<p>•Send the UTF-8 emoji or the Unicode codepoints, with an optional prefix for each codepoint, in response to a client which requested picking an emoji.</p><p>See the “Server mode” section below.</p> <p>If you close the window (you can press <b>Escape</b> or <b>Ctrl</b>+<b>C</b> to do this), then jome prints nothing to the standard output, executes nothing, and exits with status 1.</p>
<p>If you don’t start jome in server mode (<b>-s</b> option) and you don’t specify the <b>-q</b> option, then jome immediately exits with status 0 after you accept an emoji or close the window.</p> <h3>Graphical interface</h3>
<p>There are four sections:</p>
<p>Find box (top)</p>
<p>Input box where you can type a query to find emojis.</p>
<p>Emoji grid</p>
<p>All emojis (with an empty find box) or find results.</p><p>When there’s at least one emoji, there’s always a selected emoji with a square box around it.</p>
<p>Click an emoji to accept it. Press <b>Shift</b> when clicking to not print VS-16 codepoints (see the <b>-V</b> option).</p>
<p>Hover an emoji to update the bottom emoji info text temporarily.</p>
<p>Make the background behind emojis dark with the <b>-d</b> option.</p>
<p>Hide the category labels with the <b>-L</b> option.</p>
<p>Hide the “Recent” category with the <b>-R</b> option.</p> <p>Category list (right)</p>
<p>List of available categories.</p><p>When all emojis are viewed (the find box is empty), click a category name to scroll to this emoji category.</p>
<p>The first category, “Recent”, is a special category with the recently accepted emojis.</p>
<p>Override the maximum number of recently accepted emojis with the <b>-H</b> option.</p>
<p>Hide the “Recent” category with the <b>-R</b> option.</p>
<p>Hide the whole category list with the <b>-C</b> option.</p> <p>Emoji info text (bottom)</p>
<p>Name, Unicode codepoints, Emoji standard version, and keywords of the selected or hovered emoji.</p><p>Hide the keyword list with the <b>-k</b> option.</p> <h3>Find emojis</h3>
<p>The power of jome is its <i>find box</i> (top).</p>
<p>When you launch jome, the find box is focused, and it should stay focused unless you browse emojis manually with the intention of accepting one with the mouse.</p>
<p>The format of a query is one of:</p>

<p>•<i>TERMS</i></p>

<p>•<i>CAT</i>/</p>

<p>•<i>CAT</i>/<i>TERMS</i></p>

<p>•<i>CODEPOINT</i></p>

<p>•<i>CAT</i>/<i>CODEPOINT</i></p>
<p>where:</p>
<p><i>CAT</i></p>
<p>Partial name of categories in which to find.</p>
<p><i>TERMS</i></p>
<p>Space-separated list of search terms.</p><p>For an emoji to be part of the results, its name and keywords must contain ALL the searched terms.</p> <p><i>CODEPOINT</i></p>
<p>A single Unicode codepoint using the standard <b>U</b>+<i>ABCD</i> notation.</p>
<p>Everything is case-insensitive.</p> <h3>Select and accept an emoji</h3>
<p>To select an emoji, use the following keys:</p>
<p><b>←</b>, <b>→</b>, <b>↑</b>, <b>↓</b></p>
<p>Go left/right/up/down.</p>
<p><b>Ctrl</b>+<b>←</b>, <b>Ctrl</b>+<b>→</b></p>
<p>Go left/right five emojis.</p>
<p><b>Page ↑</b>, <b>Page ↓</b></p>
<p>Go up/down ten rows.</p>
<p><b>Home</b></p>
<p>Go to the first emoji.</p>
<p><b>End</b></p>
<p>Go to the last emoji.</p>
<p>To accept the selected emoji, press:</p>
<p><b>Enter</b></p>
<p>Accept the selected emoji with, if applicable:</p><p>Without the <b>-t</b> option</p>
<p>No skin tone (“yellow”).</p>
<p>With the <b>-t</b> option</p>
<p>The default skin tone (value of <b>-t</b>).</p> <p><b>Shift</b>+<b>Enter</b></p>
<p>Like <b>Enter</b>, but do not print VS-16 codepoints.</p><p>See the <b>-V</b> option option.</p> <p><b>F1</b> to <b>F5</b></p>
<p>If the selected emoji supports skin tones, accept the selected emoji with a light, medium-light, medium, medium-dark, or dark skin tone, overriding the <b>-t</b> option (if any).</p>
<p><b>Shift</b>+<b>F1</b> to <b>Shift</b>+<b>F5</b></p>
<p>Like <b>F1</b> to <b>F5</b>, but do not print VS-16 codepoints.</p><p>See the <b>-V</b> option option.</p> <p>To cancel, press <b>Escape</b> or <b>Ctrl</b>+<b>C</b>, or close the window.</p> <h3>Go to Emojipedia page</h3>
<p>To go to the <i>Emojipedia</i> &lt;https://emojipedia.org/&gt; page of the selected emoji, press <b>F12</b>.</p>
<p>To go to the Emojipedia page of any emoji with the mouse, right-click it and click “Go to Emojipedia page”.</p> <h3>User-defined emoji keywords</h3>
<p>You can either replace or augment the built-in list of keywords which jome searches when you find emojis.</p>
<p>To set user-defined keywords, create an <b>emojis.json</b> file within <b>~/.config/jome/</b>.</p>
<p><b>emojis.json</b> must contain a JSON object where keys are emojis and values are objects. Each value may contain one of:</p>
<p><b>keywords</b></p>
<p>An array of keywords which replaces the built-in keywords entirely for this emoji.</p>
<p><b>extra-keywords</b></p>
<p>An array of keywords which augments either the built-in keywords or the keywords of the keywords entry for this emoji.</p>
<p>Example:</p>
 <pre>{
  &quot;🍁&quot;: {
    &quot;extra-keywords&quot;: [&quot;canada&quot;, &quot;laurentides&quot;]
  },
  &quot;😃&quot;: {
    &quot;keywords&quot;: [&quot;yay&quot;, &quot;hourra&quot;]
  },
  &quot;🚬&quot;: {
    &quot;extra-keywords&quot;: [&quot;claude poirier&quot;]
  },
  &quot;🫚&quot;: {
    &quot;extra-keywords&quot;: [&quot;canada dry&quot;, &quot;martin deschamps&quot;]
  }
}</pre> <h3>Server mode</h3>
<p>jome features a server mode to avoid creating a process (a Qt window can be quite long to create) every time you need to pick an emoji. With this mode, you can view the jome window instantaneously.</p>
<p>To start jome in server mode, use the <b>-s</b> option to specify the server name:</p>
 <pre>$ jome -s mein-server</pre> <p>This creates a local server named <b>mein-server</b>. On Unix, it creates the socket file <b>/tmp/mein-server</b>.</p>

<p><br/>
<b>Important</b></p><p>On Unix, the server mode won’t work if the socket file <br/> already exists. Remove the file before you start jome in server mode:</p>
 <pre>$ rm -f /tmp/mein-server
$ jome -s mein-server</pre>  <p>When jome starts in server mode, it doesn’t show its window. Instead, it waits for a command sent by the client, <b>jome-ctl</b>(1). To show the window:</p>
 <pre>$ jome-ctl mein-server</pre> <p>When you accept an emoji, <b>jome-ctl</b>(1) prints what jome also prints to the standard output and quits with exit code 0. Therefore, the options passed to <b>jome</b>(1) control the output format of <b>jome-ctl</b>(1).</p>
<p>If you cancel jome (press <b>Escape</b> or <b>Ctrl</b>+<b>C</b>, or close the window), <b>jome-ctl</b>(1) prints nothing and returns with exit code 1.</p>
<p>In server mode, jome doesn’t quit once you accept an emoji or cancel: it hides the window and keeps listening. To make it quits gracefully, which also removes the socket file:</p>
 <pre>$ jome-ctl mein-server quit</pre> <p>You don’t need to use what <b>jome-ctl</b>(1) prints to the standard output. You can use jome in server mode with the <b>-c</b> option to make jome execute a command itself. For example:</p>
 <pre>$ rm -f /tmp/mein-server
$ jome -s mein-server -c 'xdotool type'</pre> <p>Then, bind a keyboard shortcut to:</p>
 <pre>$ jome-ctl mein-server</pre> <h3>Type the accepted emoji</h3>
<p>Here are Bash scripts to type the accepted emoji with <b><a href="/docs/linux/man/1-xdotool/">xdotool</a></b>(1).</p>
<p>Direct mode</p> 
<p>With <b>xdotool key</b></p> 
 <pre>#!/usr/bin/bash
codepoints=$(jome -f cp -p U)
if (($? != 0)); then
    exit 1
fi
xdotool key --delay 20 &quot;$codepoints&quot;</pre> <p>With <b>xdotool type</b></p> 
 <pre>#!/usr/bin/bash
emoji=$(jome)
if (($? != 0)); then
    exit 1
fi
xdotool type &quot;$emoji&quot;</pre> <p>Server mode</p> 
<p>With <b>xdotool key</b></p> 
 <pre>#!/usr/bin/bash
socket_name=jome.socket.$(id -u)
if [[ ! -e &quot;/tmp/$socket_name&quot; ]]; then
    jome -s &quot;$socket_name&quot; -n -w48 -f cp -p U &amp; disown
    until [[ -e &quot;/tmp/$socket_name&quot; ]]; do
        sleep .1
    done
fi
codepoints=$(jome-ctl &quot;$socket_name&quot;)
if (($? == 0)); then
    sleep .02
    xdotool key --delay 20 &quot;$codepoints&quot;
fi</pre> <p>With <b>xdotool type</b></p> 
 <pre>#!/usr/bin/bash
socket_name=jome.socket.$(id -u)
if [[ ! -e &quot;/tmp/$socket_name&quot; ]]; then
    jome -s &quot;$socket_name&quot; -n -w48 &amp; disown
    until [[ -e &quot;/tmp/$socket_name&quot; ]]; do
        sleep .1
    done
fi
emoji=$(jome-ctl &quot;$socket_name&quot;)
if (($? == 0)); then
    sleep .02
    xdotool type &quot;$emoji&quot;
fi</pre> <h2>OPTIONS</h2> <h3>Output</h3>
<p><b>-f</b> <i>FMT</i></p>
<p>Set the output format to <i>FMT</i>:</p><p><b>utf-8</b> (default)</p>
<p>UTF-8 emoji.</p>
<p><b>cp</b></p>
<p>Space-separated Unicode codepoints (hexadecimal).</p><p>Example: <b>1f645 200d 2642 fe0f</b></p>
<p>Prepend a prefix to each codepoint with the <b>-p</b> option.</p> <p><b>-p</b> <i>PREFIX</i></p>
<p>Set the prefix to be prepended to each Unicode codepoint with <b>-f</b> <b>cp</b>.</p><p>For example, with <b>-f</b> <b>cp</b> and <b>-p</b> <b>U+</b>:</p>
 <pre>U+1f645 U+200d U+2642 U+fe0f</pre> <p><b>-n</b></p>
<p>Do not print a newline after printing the emoji or codepoints.</p>
<p><b>-V</b></p>
<p>Do not print <i>Variation Selector-16</i> &lt;https://emojipedia.org/variation-selector-16&gt; (VS-16) codepoints.</p><p>VS-16 is a suffix codepoint which specifies that the preceding character should be displayed with emoji presentation. For example, ♥ (which predates Unicode emojis) followed with VS-16 becomes a red heart.</p>
<p>There are applications/fonts which don’t like VS-16.</p> <p><b>-t</b> <i>TONE</i></p>
<p>Set the default skin tone to <i>TONE</i> instead of none:</p><p><b>L</b></p>
<p>Light.</p>
<p><b>ML</b></p>
<p>Medium-light.</p>
<p><b>M</b></p>
<p>Medium.</p>
<p><b>MD</b></p>
<p>Medium-dark.</p>
<p><b>D</b></p>
<p>Dark.</p>
<p>The <b>F1</b> to <b>F5</b> keys still acept an emoji with a specific skin tone.</p> <h3>Action</h3>
<p><b>-c</b> <i>CMD</i></p>
<p>When you accept an emoji, execute the command <i>CMD</i> 20 ms after closing the jome window.</p><p>jome interprets <i>CMD</i> like a shell does, so you can have arguments too.</p>
<p><i>CMD</i> receives the UTF-8 emoji or the Unicode codepoints (depending on the <b>-f</b> option) with their optional prefix as its last argument(s).</p>
<p>Examples with xdotool:</p>
 <pre>$ jome -c 'xdotool type'
$ jome -f cp -p U -c 'xdotool key --delay 20'</pre> <p><b>-b</b></p>
<p>When you accept an emoji, copy the UTF-8 emoji or the Unicode codepoints (depending on the <b>-f</b> option) to the clipboard.</p>
<p><br/>
<b>Warning</b></p><p>This uses <b>QClipboard</b> and is known not to always work, <br/> depending on your window manager.</p>
 <p><b>-q</b></p>
<p>Do not quit when you accept an emoji.</p><p>By default, when you accept an emoji (with the keyboard or with the mouse), jome:</p>

<p>1.Prints the accept emoji or its codepoints to the standard output.</p>

<p>2.Hides its window.</p>

<p>3.<b>Optional</b>: Copies the accept emoji/codepoints to the clipboard (see the <b>-b</b> option).</p>

<p>4.<b>Optional</b>: Executes a command (see the <b>-c</b> option) after 20 ms.</p>

<p>5.If not running in server mode, quits (see the <b>-s</b> option).</p>
<p>With the <b>-q</b> option, jome doesn’t hide its window and doesn’t quit when you accept an emoji so that you can make it print multiple emojis and/or execute a command multiple time with multiple emojis without restarting the application.</p>
<p>You cannot specify the <b>-q</b> and <b>-s</b> options together.</p> <p><b>-s</b> <i>NAME</i></p>
<p>Start jome in server mode and set the server name to <i>NAME</i>.</p><p>On Unix, this creates the socket file <b>/tmp/</b><i>NAME</i> which must NOT exist before you start jome.</p>
<p>You cannot specify the <b>-s</b> and <b>-q</b> options together.</p> <h3>User interface</h3>
<p><b>-d</b></p>
<p>Use a dark background for emojis.</p>
<p><b>-C</b></p>
<p>Hide the category list.</p>
<p><b>-L</b></p>
<p>Hide the category labels in the emoji grid.</p>
<p><b>-R</b></p>
<p>Hide the “Recent” category.</p>
<p><b>-r</b></p>
<p>Include the recently accepted emojis in the results when finding emojis.</p><p>In this case, jome shows the recently accepted emojis first within the result grid.</p> <p><b>-k</b></p>
<p>Hide the keyword list.</p>
<p><b>-w</b> <i>WIDTH</i></p>
<p>Set the width of individual emojis to <i>WIDTH</i> pixels, amongst 16, 24, 32 (default), 40, or 48.</p>
<p><b>-P</b> <i>PERIOD</i></p>
<p>Set the flashing period of the selection box to <i>PERIOD</i> ms (greater than or equal to 32).</p><p>The selection box doesn’t flash by default.</p> <p><b>-H</b> <i>COUNT</i></p>
<p>Set the maximum number of recently accepted emojis to <i>COUNT</i> instead of 30.</p> <h2>FILES</h2>
<p><b>~/.config/jome/emojis.json</b></p>
<p>User-defined emoji keywords.</p><p>See the “User-defined emoji keywords” section above.</p> <h2>EXIT STATUS</h2>
<p><b>0</b> when you accept an emoji or <b>1</b> otherwise.</p> <h2>ABOUT</h2>
<p><b>jome</b> was originally written by and is maintained by, as of jome 1.5.0, Philippe Proulx (<b>eepp</b>).</p>
<p>GitHub project: ⟨https://github.com/eepp/jome⟩.</p> <h2>SEE ALSO</h2>
<p><b>jome-ctl</b>(1)</p>
