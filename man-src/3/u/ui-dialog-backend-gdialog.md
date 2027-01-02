---
title: "UI::Dialog::Backend::GDialog(3)"
name: "ui-dialog-backend-gdialog"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ui-dialog-backend-gdialog/"
description: "UI::Dialog::Backend::GDialog – backend for the antiquated GNOME dialog variant."
---

<p>UI::Dialog::Backend::GDialog – backend for the antiquated GNOME dialog variant.</p> <h2>SYNOPSIS</h2>
<pre><code>  use UI::Dialog::Backend::GDialog;
  my $d = new UI::Dialog::Backend::GDialog ( backtitle =&gt; 'Demo',
                                             title =&gt; 'Default' );
  $d-&gt;msgbox( title =&gt; 'Welcome!', text =&gt; 'Welcome one and all!' );</code></pre><h2>ABSTRACT</h2>
<p>UI::Dialog::Backend::GDialog is the UI::Dialog backend for the antiquated GNOME dialog variant. While this module is used through UI::Dialog or any other loader module only the compatible methods are ever accessible. However, when using this module directly in your application (as in the SYNOPSIS example) you are given access to all the options and features of the real <b>gdialog</b>(1) application.</p> <h2>DESCRIPTION</h2>
<p>GDialog is being phased out by the much more satisfying Zenity, but we support it's usage via this backend anyways!</p> <h2>EXPORT</h2>
<p>None</p> <h2>INHERITS</h2>
<p>UI::Dialog::Backend</p> <h2>CONSTRUCTOR</h2> <h3>new( @options )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> my $d = new( title =&gt; 'Default Title', backtitle =&gt; 'Backtitle',
              width =&gt; 65, height =&gt; 20, listheight =&gt; 5 );
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>This is the Class Constructor method. It accepts a list of key =&gt; value pairs and uses them as the defaults when interacting with the various widgets.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>A blessed object reference of the UI::Dialog::Backend::GDialog class.</p> 
<dl> 
<dt>OPTIONS</dt> 
<dd>The (...)'s after each option indicate the default for the option. An * denotes support by all the widget methods on a per-use policy defaulting to the values decided during object creation.</dd>
</dl> <dl> 
<dt><b>debug = 0,1,2</b> (0)</dt> 
 
<dt><b>literal = 0,1</b> (0)</dt> 
 
<dt><b>backtitle = &quot;backtitle&quot;</b> ('') *</dt> 
 
<dt><b>title = &quot;title&quot;</b> ('') *</dt> 
 
<dt><b>height = \d+</b> (0) *</dt> 
 
<dt><b>width = \d+</b> (0) *</dt> 
 
<dt><b>beepbefore = 0,1</b> (0) *</dt> 
 
<dt><b>beepafter = 0,1</b> (0) *</dt> 

</dl>  <h2>WIDGET METHODS</h2> <h3>yesno( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> if ($d-&gt;yesno( text =&gt; 'A binary type question?') ) {
     # user pressed yes
 } else {
     # user pressed no or cancel
 }
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>Present the end user with a message box that has two buttons, yes and no.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>TRUE (1) for a response of YES or FALSE (0) for anything else.</p>  <h3>msgbox( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> $d-&gt;msgbox( text =&gt; 'A simple message' );
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>Pesent the end user with a message box that has an OK button.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>TRUE (1) for a response of OK or FALSE (0) for anything else.</p>  <h3>infobox( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> $d-&gt;infobox( text =&gt; 'A simple 6 second message.', timeout =&gt; 6000 );
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>Pesent the end user with a message box for a limited duration of time. The timeout is specified in thousandths of a second, ie: 1000 = 1 second.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>TRUE (1) for a response of OK or FALSE (0) for anything else.</p>  <h3>password( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> my $string = $d-&gt;password( text =&gt; 'Enter some (hidden) text.' );
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>Present the end user with a text input field that doesn't reveal the input (except to the script) and a message. GDialog does not actually support a (hidden input text field) inputbox other than the plain one.</p><p>UI::Dialog::Backend::GDialog instead warns the user that their password will be visible and presents them with a plain inputbox.</p>
<p>Future versions of this module will use gnome-ssh-askpass or x11-ssh-askpass instead of the plain text widget. The end user will be notified that the ssh-askpass program is going to ask them for their password instead of the regular <b>inputbox()</b>.</p>
<p>The lack of a proper password box for gdialog is my first reason for being thankful that <b><a href="/docs/linux/man/1-zenity/">zenity</a></b>(1) is so 'now' and gdialog is being left back in 'then'!</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>a SCALAR if the response is OK and FALSE (0) for anything else.</p>  <h3>inputbox( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> my $string = $d-&gt;inputbox( text =&gt; 'Please enter some text...',
                            entry =&gt; 'this is the input field' );
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>Present the end user with a text input field and a message.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>a SCALAR if the response is OK and FALSE (0) for anything else.</p>  <h3>textbox( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> $d-&gt;textbox( path =&gt; '/path/to/a/text/file' );
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>Present the end user with a simple scrolling box containing the contents of the given text file.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>TRUE (1) if the response is OK and FALSE (0) for anything else.</p>  <h3>menu( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> my $selection1 = $d-&gt;menu( text =&gt; 'Select one:',
                            list =&gt; [ 'tag1', 'item1',
                                      'tag2', 'item2',
                                      'tag3', 'item3' ]
                          );
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>Present the user with a selectable list.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>a SCALAR of the chosen tag if the response is OK and FALSE (0) for anything else.</p>  <h3>checklist( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> my @selection = $d-&gt;checklist( text =&gt; 'Select one:',
                                list =&gt; [ 'tag1', [ 'item1', 0 ],
                                          'tag2', [ 'item2', 1 ],
                                          'tag3', [ 'item3', 1 ] ]
                              );
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>Present the user with a selectable checklist.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>an ARRAY of the chosen tags if the response is OK and FALSE (0) for anything else.</p>  <h3>radiolist( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> my $selection = $d-&gt;radiolist( text =&gt; 'Select one:',
                                list =&gt; [ 'tag1', [ 'item1', 0 ],
                                          'tag2', [ 'item2', 1 ],
                                          'tag3', [ 'item3', 0 ] ]
                              );
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>Present the user with a selectable radiolist.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>a SCALAR of the chosen tag if the response is OK and FALSE (0) for anything else.</p>  <h3>fselect( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> my $text = $d-&gt;fselect( path =&gt; '/path/to/a/file/or/directory' );
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>Present the user with a file selection widget preset with the given path.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>a SCALAR if the response is OK and FALSE (0) for anything else.</p>  <h3>dselect( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> my $text = $d-&gt;dselect( path =&gt; '/path/to/a/directory' );
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>Present the user with a file selection widget preset with the given path. Unlike <b>fselect()</b> this widget will only return a directory selection.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>a SCALAR if the response is OK and FALSE (0) for anything else.</p>  <h3>gauge_start( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> $d-&gt;gauge_start( text =&gt; 'gauge...', percentage =&gt; 1 );
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>Display a meter bar to the user. This get's the widget realized but requires the use of the other gauge_*() methods for functionality.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>TRUE (1) if the widget loaded fine and FALSE (0) for anything else.</p>  <h3>gauge_inc( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> $d-&gt;gauge_inc( 1 );
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>Increment the meter by the given amount.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>TRUE (1) if the widget incremented fine and FALSE (0) for anything else.</p>  <h3>gauge_set( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> $d-&gt;gauge_set( 99 );
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>Set the meter bar to the given amount.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>TRUE (1) if the widget set fine and FALSE (0) for anything else.</p>  <h3>gauge_end( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> $d-&gt;gauge_end();
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>End the meter bar widget process. One of the flaws with gdialog is that the gauge widget does not close properly and requies the end user to close the gauge window when 100% has been reached. This is the second reason why I'm glad gdialog is going the way of the dodo.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>TRUE (1) if the widget closed fine and FALSE (0) for anything else.</p>  <h2>SEE ALSO</h2>
<dl> 
<dt>PERLDOC</dt> 
<dd> <pre> UI::Dialog
 UI::Dialog::GNOME
 UI::Dialog::Backend
 UI::Dialog::Backend::Nautilus
 UI::Dialog::Backend::XOSD
    </pre> </dd> 
<dt>MAN FILES</dt> 
<dd><b>gdialog</b>(1)</dd>
</dl> <h2>BUGS</h2>
<p>Please email the author with any bug reports. Include the name of the module in the subject line.</p> <h2>AUTHOR</h2>
<p>Kevin C. Krinke, &lt;kevin@krinke.ca&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<pre> Copyright (C) 2004-2016  Kevin C. Krinke &lt;kevin@krinke.ca&gt;
 This library is free software; you can redistribute it and/or
 modify it under the terms of the GNU Lesser General Public
 License as published by the Free Software Foundation; either
 version 2.1 of the License, or (at your option) any later version.
 This library is distributed in the hope that it will be useful,
 but WITHOUT ANY WARRANTY; without even the implied warranty of
 MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the GNU
 Lesser General Public License for more details.
 You should have received a copy of the GNU Lesser General Public
 License along with this library; if not, write to the Free Software
 Foundation, Inc., 59 Temple Place, Suite 330, Boston, MA  02111-1307 USA
</pre>
