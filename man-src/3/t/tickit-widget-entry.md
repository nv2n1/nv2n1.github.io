---
title: "Tickit::Widget::Entry(3)"
name: "tickit-widget-entry"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit-widget-entry/"
description: "\"Tickit::Widget::Entry\" – a widget for entering text"
---

<p>&quot;Tickit::Widget::Entry&quot; – a widget for entering text</p> <h2>SYNOPSIS</h2>
<pre><code>   use Tickit;
   use Tickit::Widget::Entry;
   my $entry = Tickit::Widget::Entry-&gt;new(
      on_enter =&gt; sub {
         my ( $self, $line ) = @_;
         # process $line somehow
         $self-&gt;set_text( "" );
      },
   );
   Tickit-&gt;new( root =&gt; $entry )-&gt;run;</code></pre><h2>DESCRIPTION</h2>
<p>This class provides a widget which allows the user to enter a line of text.</p> <h2>STYLE</h2>
<p>The default style pen is used as the widget pen. The following style pen prefixes are also used:</p>
<dl> 
<dt>more =&gt; PEN</dt> 
<dd>The pen used for the &quot;more&quot; scroll markers</dd>
</dl>
<p>The following style keys are used:</p>
<dl> 
<dt>more_left =&gt; STRING</dt> 
 
<dt>more_right =&gt; STRING</dt> 
<dd>The text used to indicate that there is more content scrolled to the left or right, respectively</dd>
</dl> <h2>KEYBINDINGS</h2>
<p>The following keys are bound by default</p>
<ul> <li>Ctrl-K <p>Delete the entire line</p> </li> <li>Ctrl-U <p>Delete to the start of the line</p> </li> <li>Ctrl-W or Ctrl-Backspace <p>Delete one word backwards</p> </li> <li>Backspace <p>Delete one character backwards</p> </li> <li>Delete <p>Delete one character forwards</p> </li> <li>Ctrl-Delete <p>Delete one word forwards</p> </li> <li>End or Ctrl-E <p>Move the cursor to the end of the input line</p> </li> <li>Enter <p>Accept a line of input by running the &quot;on_enter&quot; action</p> </li> <li>Home or Ctrl-A <p>Move the cursor to the beginning of the input line</p> </li> <li>Insert <p>Toggle between overwrite and insert mode</p> </li> <li>Left <p>Move the cursor one character left</p> </li> <li>Ctrl-Left or Alt-B <p>Move the cursor one word left</p> </li> <li>Right <p>Move the cursor one character right</p> </li> <li>Ctrl-Right or Alt-F <p>Move the cursor one word right</p> </li>
</ul> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre>   $entry = Tickit::Widget::Entry-&gt;new( %args );
</pre>
<p>Constructs a new &quot;Tickit::Widget::Entry&quot; object.</p>
<p>Takes the following named arguments:</p>
<dl> 
<dt>text =&gt; STR</dt> 
<dd>Optional. Initial text to display in the box</dd> 
<dt>position =&gt; INT</dt> 
<dd>Optional. Initial position of the cursor within the text.</dd> 
<dt>on_enter =&gt; CODE</dt> 
<dd>Optional. Callback function to invoke when the &quot;&lt;Enter&gt;&quot; key is pressed.</dd>
</dl> <h2>ACCESSORS</h2> <h3>on_enter</h3>
<pre>   $on_enter = $entry-&gt;on_enter;
</pre> <h3>set_on_enter</h3>
<pre>   $entry-&gt;set_on_enter( $on_enter );
</pre>
<p>Return or set the CODE reference to be called when the &quot;key_enter_line&quot; action is invoked; usually bound to the &quot;Enter&quot; key.</p>

<pre>   $on_enter-&gt;( $entry, $line );
</pre> <h3>position</h3>
<pre>   $offset = $entry-&gt;position;
</pre>
<p>Returns the current entry position, in terms of characters within the text.</p> <h3>set_position</h3>
<pre>   $entry-&gt;set_position( $position );
</pre>
<p>Set the text entry position, moving the cursor</p> <h2>METHODS</h2> <h3>bind_keys</h3>
<pre>   $entry-&gt;bind_keys( $keystr =&gt; $value, ... );
</pre>
<p>Associate methods or CODE references with keypresses. On receipt of a the key the method or CODE reference will be invoked, being passed the stringified key representation and the underlying &quot;Term::TermKey::Key&quot; structure.</p>

<pre>   $ret = $entry-&gt;method( $keystr, $key );
   $ret = $coderef-&gt;( $entry, $keystr, $key );
</pre>
<p>This method takes a hash of keystring/value pairs. Binding a value of &quot;undef&quot; will remove it.</p> <h3>make_popup_at_cursor</h3>
<pre>   $win = $entry-&gt;make_popup_at_cursor( $top_offset, $left_offset, $lines, $cols );
</pre>
<p><i>Since version 0.33.</i></p>
<p>Creates a new popup window, as if calling &quot;make_popup&quot; in Tickit::Window on the widget's main window, but with an offset relative to the current cursor position.</p>
<p>An offet of (0, 0) will position the popup window's top left corner exactly over the cursor; this is likely not what you want.</p>
<p>To position the popup just below the widget, use a top offset of +1:</p>

<pre>   $win = $entry-&gt;make_popup_at_cursor( +1, 0, $lines, $cols );
</pre>
<p>To position the popup just above the widget, use a top offset of negative the number of lines:</p>

<pre>   $win = $entry-&gt;make_popup_at_cursor( -$lines, 0, $lines, $cols );
</pre> <h2>TEXT MODEL METHODS</h2>
<p>These methods operate on the text input buffer directly, updating the stored text and changing the rendered display to reflect the changes. They can be used by a program to directly manipulate the text.</p> <h3>text</h3>
<pre>   $text = $entry-&gt;text;
</pre>
<p>Returns the currently entered text.</p> <h3>set_text</h3>
<pre>   $entry-&gt;set_text( $text );
</pre>
<p>Replace the text in the entry box. This completely redraws the widget's window. It is largely provided for initialisation; for normal edits (such as from keybindings), it is preferable to use &quot;text_insert&quot;, &quot;text_delete&quot; or &quot;text_splice&quot;.</p> <h3>text_insert</h3>
<pre>   $entry-&gt;text_insert( $text, $pos_ch );
</pre>
<p>Insert the given text at the given character position.</p> <h3>text_delete</h3>
<pre>   $deleted = $entry-&gt;text_delete( $pos_ch, $len_ch );
</pre>
<p>Delete the given section of text. Returns the deleted text.</p> <h3>text_splice</h3>
<pre>   $deleted = $entry-&gt;text_splice( $pos_ch, $len_ch, $text );
</pre>
<p>Replace the given section of text with the given replacement. Returns the text deleted from the section.</p> <h3>find_bow_forward</h3>
<pre>   $pos = $entry-&gt;find_bow_forward( $initial, $else );
</pre>
<p>Search forward in the string, returning the character position of the next beginning of word from the initial position. If none is found, returns $else.</p> <h3>find_eow_forward</h3>
<pre>   $pos = $entry-&gt;find_eow_forward( $initial )
</pre>
<p>Search forward in the string, returning the character position of the next end of word from the initial position. If none is found, returns the length of the string.</p> <h3>find_bow_backward</h3>
<pre>   $pos = $entry-&gt;find_bow_backward( $initial );
</pre>
<p>Search backward in the string, returning the character position of the previous beginning of word from the initial position. If none is found, returns 0.</p> <h3>find_eow_backward</h3>
<pre>   $pos = $entry-&gt;find_eow_backward( $initial );
</pre>
<p>Search backward in the string, returning the character position of the previous end of word from the initial position. If none is found, returns &quot;undef&quot;.</p> <h2>TODO</h2>
<ul> <li>Plugin ability <p>Try to find a nice way to allow loaded plugins, possibly per-instance if not just globally or per-class. See how many of these TODO items can be done using plugins.</p> </li> <li>More readline behaviours <p>History. Isearch. History replay. Transpose. Transcase. Yank ring. Numeric prefixes.</p> </li> <li>Visual selection behaviour <p>Shift-movement, or vim-style. Mouse.</p> </li>
</ul> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
