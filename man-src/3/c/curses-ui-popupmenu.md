---
title: "Curses::UI::Popupmenu(3)"
name: "curses-ui-popupmenu"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curses-ui-popupmenu/"
description: "Curses::UI::Popupmenu – Create and manipulate popupbox widgets"
---

<p>Curses::UI::Popupmenu – Create and manipulate popupbox widgets</p> <h2>CLASS HIERARCHY</h2>
<pre> Curses::UI::Widget
    |
    +----Curses::UI::Popupmenu
</pre> <h2>SYNOPSIS</h2>
<pre><code>    use Curses::UI;
    my $cui = new Curses::UI;
    my $win = $cui-&gt;add('window_id', 'Window');
    my $popupbox = $win-&gt;add(
        'mypopupbox', 'Popupmenu',
        -values    =&gt; [1, 2, 3],
        -labels    =&gt; { 1 =&gt; 'One', 
                        2 =&gt; 'Two', 
                        3 =&gt; 'Three' },
    );
    $popupbox-&gt;focus();
    my $value = $popupbox-&gt;get();</code></pre><h2>DESCRIPTION</h2>
<p>Curses::UI::Popupmenu is a widget that can be used to create something very similar to a basic Curses::UI::Listbox. The difference is that the widget will show only the currently selected value (or &quot;-------&quot; if no value is yet selected). The list of possible values will be shown as a separate popup window if requested.</p>
<p>Normally the widget will look something like this:</p>

<pre> [Current value ]
</pre>
<p>If the popup window is opened, it looks something like this:</p>

<pre> [Current value ]
 +--------------+
 |Other value   |
 |Current value | 
 |Third value   |
 +--------------+
</pre> <h2>STANDARD OPTIONS</h2>
<p><b>-parent</b>, <b>-x</b>, <b>-y</b>, <b>-width</b>, <b>-height</b>, <b>-pad</b>, <b>-padleft</b>, <b>-padright</b>, <b>-padtop</b>, <b>-padbottom</b>, <b>-ipad</b>, <b>-ipadleft</b>, <b>-ipadright</b>, <b>-ipadtop</b>, <b>-ipadbottom</b>, <b>-title</b>, <b>-titlefullwidth</b>, <b>-titlereverse</b>, <b>-onfocus</b>, <b>-onblur</b></p>
<p>For an explanation of these standard options, see Curses::UI::Widget.</p> <h2>WIDGET-SPECIFIC OPTIONS</h2>
<ul> <li><b>-values</b> &lt; LIST &gt;</li> <li><b>-labels</b> &lt; HASHREF &gt;</li> <li><b>-selected</b> &lt; INDEX &gt;</li> <li><b>-wraparound</b> &lt; BOOLEAN &gt; <p>These options are exactly the same as the options for the Listbox widget. So for an explanation of these, take a look at Curses::UI::Listbox.</p> </li> <li><b>-onchange</b> &lt; CODEREF &gt; <p>This sets the onChange event handler for the popupmenu widget. If a new item is selected, the code in CODEREF will be executed. It will get the widget reference as its argument.</p> </li>
</ul> <h2>METHODS</h2>
<ul> <li><b>new</b> ( OPTIONS )</li> <li><b>layout</b> ( )</li> <li><b>draw</b> ( BOOLEAN )</li> <li><b>intellidraw</b> ( )</li> <li><b>focus</b> ( )</li> <li><b>onFocus</b> ( CODEREF )</li> <li><b>onBlur</b> ( CODEREF ) <p>These are standard methods. See Curses::UI::Widget for an explanation of these.</p> </li> <li><b>get</b> ( ) <p>This method will return the currently selected value.</p> </li> <li><b>onChange</b> ( CODEREF ) <p>This method can be used to set the <b>-onchange</b> event handler (see above) after initialization of the popupmenu.</p> </li>
</ul> <h2>DEFAULT BINDINGS</h2>
<p>There are bindings for the widget itself and bindings for the popup listbox that can be opened by this widget.</p> <h3>The widget itself</h3>
<ul> <li>&lt;<b>tab</b>&gt; <p>Call the 'loose-focus' routine. This will have the widget loose its focus.</p> </li> <li>&lt;<b>enter</b>&gt;, &lt;<b>cursor-right</b>, &lt;<b>l</b>&gt;, &lt;<b>space</b>&gt; <p>Call the 'open-popup' routine. This will show the popup listbox and bring the focus to this listbox. See <b>The popup listbox</b> below for a description of the bindings for this listbox.</p> </li> <li>&lt;<b>cursor-down</b>&gt;, &lt;<b>j</b>&gt; <p>Call the 'select-next' routine. This will select the item in the list that is after the currently selected item (unless the last item is already selected). If no item is selected, the first item in the list will get selected.</p> </li> <li>&lt;<b>cursor-up</b>&gt;, &lt;<b>k</b>&gt; <p>Call the 'select-prev' routine. This will select the item in the list that is before the currently selected item (unless the first item is already selected). If no item is selected, the first item in the list will get selected.</p> </li>
</ul> <h3>The popup listbox</h3>
<p>The bindings for the popup listbox are the same as the bindings for the Listbox widget. So take a look at Curses::UI::Listbox for a description of these. The difference is that the 'loose-focus' and 'option-select' routine will have the popup listbox to close. If the routine 'option-select' is called, the active item will get selected.</p> <h2>SEE ALSO</h2>
<p>Curses::UI, Curses::UI::Listbox Curses::UI::Widget, Curses::UI::Common</p> <h2>AUTHOR</h2>
<p>Copyright (c) 2001-2002 Maurice Makaay. All rights reserved.</p>
<p>Maintained by Marcus Thiesen (marcus@cpan.thiesenweb.de)</p>
<p>This package is free software and is provided &quot;as is&quot; without express or implied warranty. It may be used, redistributed and/or modified under the same terms as perl itself.</p>
