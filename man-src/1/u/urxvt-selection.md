---

title: "urxvt-selection(1)"
name: "urxvt-selection"
section: "1"
letter: "u"
url: "/docs/linux/man/1-urxvt-selection/"
description: "selection – more intelligent selection"
---

<p>selection – more intelligent selection</p> <h2>DESCRIPTION</h2>
<p>This extension tries to be more intelligent when the user extends selections (double-click and further clicks). Right now, it tries to select words, urls and complete shell-quoted arguments, which is very convenient, too, if your <i>ls</i> supports &quot;--quoting-style=shell&quot;.</p>
<p>A double-click usually selects the word under the cursor, further clicks will enlarge the selection.</p>
<p>The selection works by trying to match a number of regexes and displaying them in increasing order of length. You can add your own regexes by specifying resources of the form:</p>

<pre>   URxvt.selection.pattern-0: perl-regex
   URxvt.selection.pattern-1: perl-regex
   ...
</pre>
<p>The index number (0, 1...) must not have any holes, and each regex must contain at least one pair of capturing parentheses, which will be used for the match. For example, the following adds a regex that matches everything between two vertical bars:</p>

<pre>   URxvt.selection.pattern-0: \\|([^|]+)\\|
</pre>
<p>Another example: Programs I use often output &quot;absolute path: &quot; at the beginning of a line when they process multiple files. The following pattern matches the filename (note, there is a single space at the very end):</p>

<pre>   URxvt.selection.pattern-0: ^(/[^:]+):\
</pre>
<p>You can look at the source of the selection extension to see more interesting uses, such as parsing a line from beginning to end.</p>
<p>This extension also offers the following actions:</p>
<dl> 
<dt>rot13</dt> 
<dd>Rot-13 the selection when activated. <p>Example:</p>  <pre>   URxvt.keysym.C-M-r: selection:rot13
    </pre> </dd>
</dl>
