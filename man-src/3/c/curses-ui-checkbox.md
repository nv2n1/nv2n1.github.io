---
title: "Curses::UI::Checkbox(3)"
name: "curses-ui-checkbox"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curses-ui-checkbox/"
description: "Curses::UI::Checkbox – Create and manipulate checkbox widgets"
---

<p>Curses::UI::Checkbox – Create and manipulate checkbox widgets</p> <h2>VERSION</h2>
<p>Version 1.11</p> <h2>CLASS HIERARCHY</h2>
<pre> Curses::UI::Widget
    |
    +----Curses::UI::Container
            |
            +----Curses::UI::Checkbox
</pre> <h2>SYNOPSIS</h2>
<pre><code>    use Curses::UI;
    my $cui = new Curses::UI;
    my $win = $cui-&gt;add('window_id', 'Window');
    my $checkbox = $win-&gt;add(
        'mycheckbox', 'Checkbox',
        -label     =&gt; 'Say hello to the world',
        -checked   =&gt; 1,
    );
    $checkbox-&gt;focus();
    my $checked = $checkbox-&gt;get();</code></pre><h2>DESCRIPTION</h2>
<p>Curses::UI::Checkbox provides a checkbox widget.</p>
<p>A checkbox is a control for a boolean value (an on/off toggle). It consists of a box which will either be empty (indicating <b>off</b> or <b>false</b>) or contain an &quot;X&quot; (indicating <b>on</b> or <b>true</b>). Following this is a text label which described the value being controlled.</p>

<pre>    [X] This checkbox is on/true/checked/selected
    [ ] This checkbox is off/false/unchecked/deselected
</pre>
<p>See exampes/demo-Curses::UI::Checkbox in the distribution for a short demo.</p> <h2>STANDARD OPTIONS</h2>
<pre>    -x  -y   -width    -height
    -pad     -padleft  -padright  -padtop  -padbottom
    -ipad    -ipadleft -ipadright -ipadtop -ipadbottom
    -title   -titlefullwidth      -titlereverse
    -onfocus -onblur
    -parent
</pre>
<p>See Curses::UI::Widget for an explanation of these.</p> <h2>WIDGET-SPECIFIC OPTIONS</h2> <h3>-label</h3>
<p>Sets the initial label for the checkbox widget to the passed string or value.</p> <h3>-checked</h3>
<p>Takes a boolean argument. Determines if the widget's initial state is checked or unchecked. The default is false (unchecked).</p> <h3>-onchange</h3>
<p>Expects a coderef and sets it as a callback for the widget. When the checkbox's state is changed, the given code will be executed.</p> <h2>STANDARD METHODS</h2>
<pre>    layout draw    intellidraw
    focus  onFocus onBlur
</pre>
<p>See Curses::UI::Widget for an explanation of these.</p> <h2>WIDGET-SPECIFIC METHODS</h2> <h3>get</h3>
<p>Returns the current state of the checkbox (0 == unchecked, 1 == checked).</p> <h3>check</h3>
<p>Sets the checkbox to &quot;checked&quot;.</p> <h3>uncheck</h3>
<p>Sets the checkbox to &quot;unchecked&quot;.</p> <h3>toggle</h3>
<p>Flip-flops the checkbox to its &quot;other&quot; state. If the checkbox is unchecked then it will become checked, and vice versa.</p> <h3>onChange</h3>
<p>This method can be used to set the &quot;-onchange&quot; event handler (see above) after initialization of the checkbox. It expects a coderef as its argument.</p> <h2>DEFAULT BINDINGS</h2>
<dl> 
<dt>&quot;[TAB]&quot;, &quot;[ENTER}&quot;</dt> 
<dd>Call the 'loose-focus' routine, causing the widget to lose focus.</dd> 
<dt>&quot;[SPACE]&quot;</dt> 
<dd>Call the &quot;toggle&quot; method.</dd> 
<dt>0, &quot;n&quot;</dt> 
<dd>Call the &quot;uncheck&quot; method.</dd> 
<dt>1, &quot;y&quot;</dt> 
<dd>Call the &quot;check&quot; method.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Curses::UI, Curses::UI::Widget, Curses::UI::Common</p> <h2>AUTHOR</h2>
<p>Shawn Boyette &quot;&lt;mdxi@cpan.org&gt;&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2001-2002 Maurice Makaay; 2003-2006 Marcus Thiesen; 2007 Shawn Boyette. All Rights Reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>This package is free software and is provided &quot;as is&quot; without express or implied warranty. It may be used, redistributed and/or modified under the same terms as perl itself.</p>
