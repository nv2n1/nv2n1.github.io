---
title: "Curses::UI::Listbox(3)"
name: "curses-ui-listbox"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curses-ui-listbox/"
description: "Curses::UI::Listbox – Create and manipulate listbox widgets"
---

<p>Curses::UI::Listbox – Create and manipulate listbox widgets</p> <h2>CLASS HIERARCHY</h2>
<pre> Curses::UI::Widget
 Curses::UI::Searchable
    |
    +----Curses::UI::Listbox
</pre> <h2>SYNOPSIS</h2>
<pre><code>    use Curses::UI;
    my $cui = new Curses::UI;
    my $win = $cui-&gt;add('window_id', 'Window');
    my $listbox = $win-&gt;add(
        'mylistbox', 'Listbox',
        -values    =&gt; [1, 2, 3],
        -labels    =&gt; { 1 =&gt; 'One', 
                        2 =&gt; 'Two', 
                        3 =&gt; 'Three' },
        -radio     =&gt; 1,
    );
    $listbox-&gt;focus();
    my $selected = $listbox-&gt;get();</code></pre><h2>DESCRIPTION</h2>
<p>Curses::UI::Listbox is a widget that can be used to create a couple of different kinds of listboxes. These are:</p>
<ul> <li><b>default listbox</b> <p>A list of values through which can be browsed. One of these values can be selected. The selected value will be highlighted. This kind of listbox looks somewhat like this:</p>  <pre> +------+
 |One   |
 |Two   |
 |Three |
 +------+
    </pre> </li> <li><b>multi-select listbox</b> <p>This is also a list of values, but now more than one value can be selected at once. This kind of listbox looks somewhat like this:</p>  <pre> +----------+
 |[X] One   |
 |[ ] Two   |
 |[X] Three |
 +----------+
    </pre> </li> <li><b>radiobutton listbox</b> <p>This looks a lot like the default listbox (only one value can be selected), but now there is clear visual feedback on which value is selected. Before each value &quot;&lt; &gt;&quot; is printed. If a value is selected, &quot;&lt;o&gt;&quot; is printed instead. This kind of listbox looks somewhat like this:</p>  <pre> +----------+
 |&lt; &gt; One   |
 |&lt;o&gt; Two   |
 |&lt; &gt; Three |
 +----------+
    </pre> </li> <li><b>Listbox Markup</b> <p>The listbox supports a primitive markup language to emphasize entries: <br/> &lt;reverse&gt;reverse text&lt;/reverse&gt; <br/> &lt;bold&gt;bold text&lt;/bold&gt; <br/> &lt;underline&gt;underlined text&lt;/underline&gt; <br/> &lt;blink&gt;blinking text&lt;/blink&gt; <br/> &lt;dim&gt;dim text&lt;/dim&gt; By using this markup tokens in the values array, you can make the listbox draw the text in the according way. To enable the parser, you have to create the listbox with the -htmltext option.</p> </li>
</ul> <h2>STANDARD OPTIONS</h2>
<p><b>-parent</b>, <b>-x</b>, <b>-y</b>, <b>-width</b>, <b>-height</b>, <b>-pad</b>, <b>-padleft</b>, <b>-padright</b>, <b>-padtop</b>, <b>-padbottom</b>, <b>-ipad</b>, <b>-ipadleft</b>, <b>-ipadright</b>, <b>-ipadtop</b>, <b>-ipadbottom</b>, <b>-title</b>, <b>-titlefullwidth</b>, <b>-titlereverse</b>, <b>-onfocus</b>, <b>-onblur</b></p>
<p>For an explanation of these standard options, see Curses::UI::Widget.</p> <h2>WIDGET-SPECIFIC OPTIONS</h2>
<ul> <li><b>-values</b> &lt; ARRAYREF &gt; <p>This option sets the values to use. Unless a label is set for the value (see <b>-labels</b>), this value will be shown in the list.</p> </li> <li><b>-labels</b> &lt; HASHREF &gt; <p>The keys of this hash reference correspond to the values of the listbox (see <b>-values</b>). The values of the hash are the labels to show in the listbox. It's not obligatory to have a label defined for each value. You may even omit -labels completely.</p> </li> <li><b>-selected</b> &lt; INDEX &gt; <p>In case the <b>-multi</b> option is not set, INDEX is the index of the value that should be selected.</p> <p>In case the <b>-multi</b> option is set, INDEX is a hash reference in which the keys are the indices of the <b>-values</b> which are selected and the values are any true value.</p> </li> <li><b>-multi</b> &lt; BOOLEAN &gt; <p>If BOOLEAN has a true value, the listbox will be a multi-select listbox (see DESCRIPTION).</p> </li> <li><b>-radio</b> &lt; BOOLEAN &gt; <p>If BOOLEAN has a true value, the listbox will be a radiobutton listbox (see DESCRIPTION).</p> </li> <li><b>-wraparound</b> &lt; BOOLEAN &gt; <p>If BOOLEAN has a true value, wraparound is enabled. This means that if the listbox is on its last value and a key is pressed to go to the next value, the first value will be selected. Also the last value will be selected if this first value is selected and &quot;goto previous value&quot; is pressed.</p> </li> <li><b>-onchange</b> &lt; CODEREF &gt; <p>This sets the onChange event handler for the listbox widget. If a new item is selected, the code in CODEREF will be executed. It will get the widget reference as its argument.</p> </li> <li><b>-onselchange</b> &lt; CODEREF &gt; <p>This sets the onSelectionChange event handler for the listbox widget. If a new item is marked as active CODEREF will be executed. It will get the widget reference as its argument.</p> </li> <li><b>-htmltext</b> &lt; BOOLEAN &gt; <p>Make the Listbox parse primitive markup to change the items appearance. See above.</p> </li>
</ul> <h2>METHODS</h2>
<ul> <li><b>new</b> ( OPTIONS )</li> <li><b>layout</b> ( )</li> <li><b>draw</b> ( BOOLEAN )</li> <li><b>intellidraw</b> ( )</li> <li><b>focus</b> ( )</li> <li><b>onFocus</b> ( CODEREF )</li> <li><b>onBlur</b> ( CODEREF ) <p>These are standard methods. See Curses::UI::Widget for an explanation of these.</p> </li> <li><b>get</b> ( ) <p>This method will return the values of the currently selected items in the list. If the listbox is not a multi-select listbox only one value will be returned of course.</p> </li> <li><b>id</b> ( ) <p>This method will return the index of the currently selected items in the list. If the listboy is not a multi-select listbox it will only return one value.</p> </li> <li><b>get_active_value</b> ( ) <p>This method will return the value of the currently active (i.e highlighted line).</p> </li> <li><b>get_active_id</b> ( ) <p>This method will return the index of the currently active (i.e highlighted line).</p> </li> <li><b>set_selection</b> ( LIST ) <p>This method marks the items at the positions specified in LIST as selected. In a multi-select listbox you can set multiple items with giving multiple values, in a single-select listbox only the last item in LIST will be selected</p> </li> <li><b>clear_selection</b> ( ) <p>This method clears the selected objects of a multi and radiobutton listbox.</p> </li> <li><b>values</b> ( ARRAYREF ) <p>This method sets the values to use.</p> </li> <li><b>insert_at</b> &lt; POS, ARRAYREF|SCALAR &gt; <p>This method adds ARRAYREF or SCALAR into the list of values at pos.</p> </li> <li><b>labels</b> [ HASHREF ] <p>This method sets the labels to use.</p> </li> <li><b>add_labels</b> [ HASHREF ] <p>This method adds the given labels to the already defined ones.</p> </li> <li><b>onChange</b> ( CODEREF ) <p>This method can be used to set the <b>-onchange</b> event handler (see above) after initialization of the listbox.</p> </li> <li><b>onSelectionChange</b> ( CODEREF ) <p>This method can be used to set the <b>-onselchange</b> event handler (see above) after initialization of the listbox.</p> </li>
</ul> <h2>DEFAULT BINDINGS</h2>
<ul> <li>&lt;<b>cursor-left</b>&gt;, &lt;<b>h</b>&gt;, &lt;<b>tab</b>&gt; <p>Call the 'loose-focus' routine. This will have the widget loose its focus.</p> </li> <li>&lt;<b>cursor-right</b>, &lt;<b>l</b>&gt;, &lt;<b>enter</b>&gt;, &lt;<b>space</b>&gt; <p>Call the 'option-select' routine. This will select the active item in the listbox.</p> </li> <li>&lt;<b>1</b>&gt;, &lt;<b>y</b>&gt; <p>Call the 'option-check' routine. If the listbox is a multi-select listbox, the active item will become checked and the next item will become active.</p> </li> <li>&lt;<b>0</b>&gt;, &lt;<b>n</b>&gt; <p>Call the 'option-uncheck' routine. If the listbox is a multi-select listbox, the active item will become unchecked and the next item will become active.</p> </li> <li>&lt;<b>cursor-down</b>&gt;, &lt;<b>j</b>&gt; <p>Call the 'option-next' routine. This will make the next item of the list active.</p> </li> <li>&lt;<b>cursor-up</b>&gt;, &lt;<b>k</b>&gt; <p>Call the 'option-prev' routine. This will make the previous item of the list active.</p> </li> <li>&lt;<b>page-up</b>&gt; <p>Call the 'option-prevpage' routine. This will make the item on the previous page active.</p> </li> <li>&lt;<b>page-down</b>&gt; <p>Call the 'option-nextpage' routine. This will make the item on the next page active.</p> </li> <li>&lt;<b>home</b>&gt;, &lt;<b>CTRL+A</b>&gt; <p>Call the 'option-first' routine. This will make the first item of the list active.</p> </li> <li>&lt;<b>end</b>&gt;, &lt;<b>CTRL+E</b>&gt; <p>Call the 'option-last' routine. This will make the last item of the list active.</p> </li> <li>&lt;<b>/</b>&gt; <p>Call the 'search-forward' routine. This will make a 'less'-like search system appear in the listbox. A searchstring can be entered. After that the user can search for the next occurance using the 'n' key or the previous occurance using the 'N' key.</p> </li> <li>&lt;<b>?</b>&gt; <p>Call the 'search-backward' routine. This will do the same as the 'search-forward' routine, only it will search in the opposite direction.</p> </li>
</ul> <h2>SEE ALSO</h2>
<p>Curses::UI, Curses::UI::Widget, Curses::UI::Common</p> <h2>AUTHOR</h2>
<p>Copyright (c) 2001-2002 Maurice Makaay. All rights reserved.</p>
<p>Maintained by Marcus Thiesen (marcus@cpan.thiesenweb.de)</p>
<p>This package is free software and is provided &quot;as is&quot; without express or implied warranty. It may be used, redistributed and/or modified under the same terms as perl itself.</p>
