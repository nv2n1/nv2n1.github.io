---
title: "Tickit::Test(3)"
name: "tickit-test"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit-test/"
description: "\"Tickit::Test\" – unit testing for \"Tickit\"-based code"
---

<p>&quot;Tickit::Test&quot; – unit testing for &quot;Tickit&quot;-based code</p> <h2>SYNOPSIS</h2>
<pre><code>   use Test::More tests =&gt; 2;
   use Tickit::Test;
   use Tickit::Widget::Static;
   my $win = mk_window;
   my $widget = Tickit::Widget::Static-&gt;new( text =&gt; "Message" );
   $widget-&gt;set_window( $win );
   flush_tickit;
   is_termlog( [ SETPEN,
                 CLEAR,
                 GOTO(0,0),
                 SETPEN,
                 PRINT("Message"),
                 SETBG(undef),
                 ERASECH(73) ] );
   is_display( [ "Message" ] );</code></pre><h2>DESCRIPTION</h2>
<p>This module helps write unit tests for Tickit-based code, such as Tickit::Widget subclasses. Primarily, it provides a mock terminal implementation, allowing the code under test to affect a virtual terminal, whose state is inspectable by the unit test script.</p>
<p>This module is used by the &quot;Tickit&quot; unit tests themselves, and provided as an installable module, so that authors of widget subclasses can use it too.</p> <h2>FUNCTIONS</h2> <h3>mk_term</h3>
<pre>   $term = mk_term
</pre>
<p>Constructs and returns the mock terminal to unit test with. This object will be cached and returned if this function is called again. Most unit tests will want a root window as well; for convenience see instead &quot;mk_term_and_window&quot;.</p>
<p>The mock terminal usually starts with a size of 80 columns and 25 lines, though can be overridden by passing named arguments.</p>

<pre>   $term = mk_term lines =&gt; 30, cols =&gt; 100;
</pre> <h3>mk_tickit</h3>
<pre>   $tickit = mk_tickit
</pre>
<p>Constructs and returns the mock toplevel Tickit instance to unit test with. This object will be cached and returned if the function is called again.</p>
<p>Note that this object is not a full implementation and in particular does not have a real event loop. Any later or timer watches are stored internally and flushed by the &quot;flush_tickit&quot; function. This helps isolate unit tests from real-world effects.</p> <h3>mk_window</h3>
<pre>   $win = mk_window
</pre>
<p>Construct a root window using the mock terminal, to unit test with.</p> <h3>mk_term_and_window</h3>
<pre>   ( $term, $win ) = mk_term_and_window
</pre>
<p>Constructs and returns the mock terminal and root window; equivalent to calling each of &quot;mk_term&quot; and &quot;mk_window&quot; separately.</p> <h3>flush_tickit</h3>
<pre>   flush_tickit( $timeskip )
</pre>
<p>Flushes any pending timer or later events in the testing &quot;Tickit&quot; object. Because the unit test script has no real event loop, this is required instead, to flush any pending events.</p>
<p>If the optional $timeskip argument has a nonzero value then any queued timers will experience the given amount of time passing; any that should now expire will be invoked.</p> <h3>drain_termlog</h3>
<pre>   drain_termlog
</pre>
<p>Drains any pending events from the method log used by the &quot;is_termlog&quot; test. Useful to clear up non-tested events before running a test.</p> <h3>clear_term</h3>
<pre>   clear_term
</pre>
<p>Clears the entire content form the mock terminal. Useful at the end of a section of tests before starting another one. Don't forget to &quot;drain_termlog&quot; afterwards.</p> <h3>resize_term</h3>
<pre>   resize_term( $lines, $cols )
</pre>
<p>Resize the virtual testing terminal to the size given</p> <h3>presskey</h3>
<pre>   presskey( $type, $str, $mod )
</pre>
<p>Fire a key event</p> <h3>pressmouse</h3>
<pre>   pressmouse( $type, $button, $line, $col, $mod )
</pre>
<p>Fire a mouse button event</p> <h2>TEST FUNCTIONS</h2>
<p>The following functions can be used like &quot;Test::More&quot; primitives, in unit test scripts.</p> <h3>is_termlog</h3>
<pre>   is_termlog( [ @log ], $name )
</pre>
<p>Asserts that the mock terminal log contains exactly the given sequence of methods. See also the helper functions below.</p>
<p>Because this test is quite fragile, relying on the exact nature and order of drawing methods invoked on the terminal, it should only be used rarely. Most normal cases of widget unit tests should instead only use &quot;is_display&quot;.</p>

<pre>   is_termlog( { $pos =&gt; \@log, ... }, $name )
</pre>
<p>The expectation HASH is keyed by strings giving a GOTO position, and the test asserts that a sequence of GOTO and other operations were performed equivalent to the expectations given in the HASH.</p>
<p>This differs from the simpler ARRAY reference form by being somewhat more robust against rendering order. It checks that every expectation sequence happens exactly once, but does not care which order the sections happen in.</p>

<pre>   is_termlog( { &quot;0,0&quot; =&gt; [ PRINT(&quot;Hello&quot;) ],
                 &quot;0,6&quot; =&gt; [ PRINT(&quot;World!&quot;) ] } );
</pre> <h3>is_display</h3>
<pre>   is_display( $lines, $name )
</pre>
<p>Asserts that the mock terminal display is exactly that as given by the content of $lines, which must be an ARRAY reference containing one value for each line of the display. Each item may either be a plain string, or an ARRAY reference.</p>
<p>If a plain string is given, it asserts that the characters on display are those as given by the string (trailing blanks may be omitted). The pen attributes of the characters do not matter in this case.</p>

<pre>   is_display( [ &quot;some lines of&quot;,
                 &quot;content here&quot; ] );
</pre>
<p>If an ARRAY reference is given, it should contain chunks of content from the &quot;TEXT&quot; function. Each chunk represents content on display for the corresponding columns.</p>

<pre>   is_display( [ [TEXT(&quot;some&quot;), TEXT(&quot; lines of&quot;)],
                 &quot;content here&quot; ] );
</pre>
<p>The &quot;TEXT&quot; function accepts pen attributes, to assert that the displayed characters have exactly the attributes given. In character cells containing spaces, only the &quot;bg&quot; attribute is tested.</p>

<pre>   is_display( [ [TEXT(&quot;This is &quot;,fg=&gt;2), TEXT(&quot;bold&quot;,fg=&gt;2,b=&gt;1) ] ] );
</pre>
<p>The &quot;BLANK&quot; function is a shortcut to providing a number of blank cells</p>

<pre>   BLANK(20,bg=&gt;1)  is   TEXT(&quot;                    &quot;,bg=&gt;1)
</pre>
<p>The &quot;BLANKLINE&quot; and &quot;BLANKLINES&quot; functions are a shortcut to providing an entire line, or several lines, of blank content. They yield an array reference or list of array references directly.</p>

<pre>   BLANKLINE      is   [TEXT(&quot;&quot;)]
   BLANKLINES(3)  is   [TEXT(&quot;&quot;)], [TEXT(&quot;&quot;)], [TEXT(&quot;&quot;)]
</pre> <h3>is_cursorpos</h3>
<pre>   is_cursorpos( $line, $col, $name )
</pre>
<p>Asserts that the mock terminal cursor is at the given position.</p> <h3>is_termctl</h3>
<pre>   is_termctl( $ctl, $value, $name )
</pre>
<p>Asserts that the mock terminal has the given value for the given terminal control. $ctl should be a value from the &quot;Tickit::Term::TERMPROP_*&quot; constants.</p> <h2>METHOD LOG HELPER FUNCTIONS</h2>
<p>The following functions can be used to help write the expected log for a call to &quot;is_termlog&quot;.</p>

<pre>   CLEAR
   GOTO($line,$col)
   ERASECH($count,$move_to_end)
   SCROLLRECT($top,$left,$lines,$cols,$downward,$rightward)
   PRINT($string)
   SETPEN(%attrs)
   SETBG($bg_attr)
</pre> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
