---
title: "Curses::UI::Notebook(3)"
name: "curses-ui-notebook"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curses-ui-notebook/"
description: "Curses::UI::Notebook – Create and manipulate notebook widgets."
---

<p>Curses::UI::Notebook – Create and manipulate notebook widgets.</p> <h2>CLASS HIERARCHY</h2>
<pre> Curses::UI::Widget
    |
    +----Curses::UI::Container
            |
            +----Curses::UI::Notebook
</pre> <h2>SYNOPSIS</h2>
<pre><code>    use Curses::UI;
    my $cui = new Curses::UI;
    my $win = $cui-&gt;add(undef, 'Window');
    my $notebook = $win-&gt;add(undef, 'Notebook');
    my $page1 = $notebook-&gt;add_page('page 1');
    $page1-&gt;add(
        undef, 'Label',
        -x    =&gt; 15,
        -y    =&gt; 6,
        -text =&gt; "Page #1.",
    );
    my $page2 = $notebook-&gt;add_page('page 2');
    $page2-&gt;add(
        undef, 'Label',
        -x    =&gt; 15,
        -y    =&gt; 6,
        -text =&gt; "Page #2.",
    );
    my $page3 = $notebook-&gt;add_page('page 3', -on_activate =&gt; \&amp;sub );
    $page3-&gt;add(
        undef, 'Label',
        -x    =&gt; 15,
        -y    =&gt; 6,
        -text =&gt; "Page #3.",
    );
    $notebook-&gt;focus;
    $cui-&gt;mainloop;</code></pre><h2>DESCRIPTION</h2>
<p>This package implements a <i>notebook widget</i> similar to that found in Motif. A <i>notebook</i> holds several windows, or <i>pages</i>, only one of which is visible at any given time; tabs at the top of the widget list the pages that are available. In this way, a great deal of information can be fit into a relatively small screen area. [Windows users might recognize this as a <i>tabbed dialog</i>.]</p> <h2>STANDARD OPTIONS</h2>
<p><b>-x</b>, <b>-y</b>, <b>-width</b>, <b>-height</b>, <b>-pad</b>, <b>-padleft</b>, <b>-padright</b>, <b>-padtop</b>, <b>-padbottom</b>, <b>-ipad</b>, <b>-ipadleft</b>, <b>-ipadright</b>, <b>-ipadtop</b>, <b>-ipadbottom</b>, <b>-border</b>, <b>-sbborder</b>, <b>-bg</b>, <b>-fg</b>, <b>-intellidraw</b>, <b>-onchange</b>, <b>-onblur</b>.</p>
<p>See Curses::UI::Widget for a discussion of each of these options.</p>
<p>Note that <b>-border</b> is enabled and both <b>-ipadleft</b> and <b>-ipadright</b> are set to 1 by default when creating notebook objects.</p> <h2>WIDGET-SPECIFIC OPTIONS</h2>
<ul> <li><b>-bindings</b> &lt; HASHREF &gt; <p>The keys in this hash reference are keystrokes and the values are routines to which they should be bound. In the event a key is empty, the corresponding routine will become the default routine that <b>process_bindings</b> applies to unmatched keystrokes it receives.</p> <p>By default, the following mappings are used:</p>  <pre>    KEY                 ROUTINE
    ------------------  ----------
    KEY_HOME, Ctrl-A    first_page
    KEY_END, Ctrl-E     last_page
    KEY_NPAGE, Ctrl-N   next_page
    KEY_PPAGE, Ctrl-P   prev_page
    </pre> </li> <li><b>-routines</b> &lt; HASHREF &gt; <p>The keys in this hash reference are routines and the values are either scalar values or code references. <b>process_bindings</b> maps keystrokes to routines and then to either a scalar value, which it returns, or a code reference, which it executes.</p> <p>By default, the following mappings are used:</p>  <pre>    ROUTINE         ACTION
    ----------      -------------------------
    first_page      make first page active
    last_page       make last page active
    next_page       make next page active
    prev_page       make previous page active
    </pre> </li> <li><b>-wraparound</b> &lt; BOOLEAN &gt; <p>If BOOLEAN has a true value, wraparound is enabled. This means that advancing to the next page will cycle from the last back to the first page and similarly, advancing to the previous page will cycle from the first back to the last page.</p> <p>By default, it is true.</p> </li>
</ul> <h2>METHODS</h2>
<ul> <li><b>new</b> ( OPTIONS ) <p>Constructs a new notebook object using options in the hash OPTIONS.</p> </li> <li><b>layout</b> ( ) <p>Lays out the notebook object, makes sure it fits on the available screen, and creates the curses windows for the border / tab labels as well as the effective drawing area.</p> </li> <li><b>draw</b> ( BOOLEAN ) <p>Draws the notebook object along with the active page's window. If BOOLEAN is true, the screen is not updated after drawing.</p> <p>By default, BOOLEAN is true so the screen is updated.</p> </li> <li><b>intellidraw</b> ( )</li> <li><b>focus</b> ( )</li> <li><b>onFocus</b> ( CODEREF )</li> <li><b>onBlur</b> ( CODEREF ) <p>See Curses::UI::Widget for explanations of these methods.</p> </li> <li><b>add_page</b> ( PAGE [ , -on_activate =&gt; sub_ref ] [, -on_delete =&gt; ] ) <p>Adds the specified page to the notebook object and creates an associated window object. Returns the window object or undef on failure.</p> <p>Note: the add fails if the page would otherwise cause the tab window to overflow or is already part of the notebook object.</p> <p>The &quot;-on_activate&quot; parameter specifies an optional call-back that will be invoked when the page is activated. This call-back will be called with the notebook widget and page name as parameter.</p> <p>Likewise for &quot;-on_delete&quot; call-back. This one is invoked when the page is deleted.</p> </li> <li><b>delete_page</b> ( PAGE ) <p>Deletes the specified page from the notebook object and destroys its associated window object. If the page was active, the first page is made active.</p> </li> <li><b>active_page</b> ( ) <p>Returns the currently active page in the notebook object.</p> </li> <li><b>first_page</b> ( ) <p>Returns the first page in the notebook object.</p> </li> <li><b>last_page</b> ( ) <p>Returns the last page in the notebook object.</p> </li> <li><b>prev_page</b> ( ) <p>Returns the previous page in the notebook object.</p> </li> <li><b>next_page</b> ( ) <p>Returns the next page in the notebook object.</p> </li> <li><b>activate_page</b> ( PAGE ) <p>Makes the specified page in the notebook object active and returns it, redrawing the notebook object in the process.</p> </li> <li><b>mouse_button1</b> ( ) <p>Processes mouse button #1 clicks. If the user left-clicks on one of the tabs, <b>activate_page</b> is called with the corresponding page to make it active; otherwise, the click is passed along to the active window.</p> </li>
</ul> <h2>SEE ALSO</h2>
<p>Curses::UI, Curses::UI::Container, Curses::UI::Widget</p> <h2>AUTHOR</h2>
<p>George A. Theall, &lt;theall@tifaware.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2004, George A. Theall. All rights reserved.</p>
<p>This script is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
