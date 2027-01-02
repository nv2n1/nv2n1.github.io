---
title: "UI::Dialog(3)"
name: "ui-dialog"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ui-dialog/"
description: "UI::Dialog – wrapper for various dialog applications."
---

<p>UI::Dialog – wrapper for various dialog applications.</p> <h2>SYNOPSIS</h2>
<pre><code>  use UI::Dialog;
  my $d = new UI::Dialog ( backtitle =&gt; 'Demo', title =&gt; 'Default',
                           height =&gt; 20, width =&gt; 65 , listheight =&gt; 5,
                           order =&gt; [ 'zenity', 'xdialog' ] );
  # Either a Zenity or Xdialog msgbox widget should popup,
  # with a preference for Zenity.
  $d-&gt;msgbox( title =&gt; 'Welcome!', text =&gt; 'Welcome one and all!' );</code></pre><h2>ABSTRACT</h2>
<p>UI::Dialog is a OOPerl wrapper for the various dialog applications. These dialog backends are currently supported: Zenity, XDialog, GDialog, KDialog, CDialog, and Whiptail. There is also an ASCII backend provided as a last resort interface for the console based dialog variants. UI::Dialog is a class that provides a strict interface to these various backend modules. By using UI:Dialog (with it's imposed limitations on the widgets) you can ensure that your Perl program will function with any available interfaces.</p> <h2>DESCRIPTION</h2>
<p>UI::Dialog supports priority ordering of the backend detection process. So if you'd prefer that Xdialog should be used first if available, simply designate the desired order when creating the new object. The default order for detecting and utilization of the backends are as follows: <br/> (with DISPLAY env): Zenity, GDialog, XDialog, KDialog <br/> (without DISPLAY): CDialog, Whiptail, ASCII</p>
<p>UI::Dialog is the result of a complete re-write of the UDPM CPAN module. This was done to break away from the bad choice of name (UserDialogPerlModule) and to implement a cleaner, more detached, OOPerl interface.</p> <h2>EXPORT</h2>
<p>None</p> <h2>INHERITS</h2>
<p>None</p> <h2>CONSTRUCTOR</h2> <h3>new( @options )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> my $d = new( title =&gt; 'Default Title', backtitle =&gt; 'Backtitle',
              width =&gt; 65, height =&gt; 20, listheight =&gt; 5,
              order =&gt; [ 'zenity', 'xdialog', 'gdialog' ] );
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>This is the Class Constructor method. It accepts a list of key =&gt; value pairs and uses them as the defaults when interacting with the various widgets.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>A blessed object reference of the UI::Dialog class.</p> 
<dl> 
<dt>OPTIONS</dt> 
<dd>The (...)'s after each option indicate the default for the option. An * denotes support by all the widget methods on a per-use policy defaulting to the values decided during object creation.</dd>
</dl> <dl> 
<dt><b>debug = 0,1,2</b> (0)</dt> 
 
<dt><b>order = [ zenity, xdialog, gdialog, kdialog, cdialog, whiptail, ascii ]</b> (as indicated)</dt> 
 
<dt><b>PATH = [ /bin, /usr/bin, /usr/local/bin, /opt/bin ]</b> (as indicated)</dt> 
 
<dt><b>backtitle = &quot;backtitle&quot;</b> ('') *</dt> 
 
<dt><b>title = &quot;title&quot;</b> ('') *</dt> 
 
<dt><b>beepbefore = 0,1</b> (0) *</dt> 
 
<dt><b>beepafter = 0,1</b> (0) *</dt> 
 
<dt><b>height = \d+</b> (20) *</dt> 
 
<dt><b>width = \d+</b> (65) *</dt> 
 
<dt><b>listheight = \d+</b> (5) *</dt> 

</dl>  <h2>STATE METHODS</h2> <h3>state( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> if ($d-&gt;state() eq &quot;OK&quot;) {
     $d-&gt;msgbox( text =&gt; &quot;that went well&quot; );
 }
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>Returns the state of the last dialog widget command. The value can be one of &quot;OK&quot;, &quot;CANCEL&quot;, &quot;ESC&quot;. The return data is based on the exit codes (return value) of the last widget displayed.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>a single SCALAR.</p>  <h3>ra( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> my @array = $d-&gt;ra();
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>Returns the last widget's data as an array.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>an ARRAY.</p>  <h3>rs( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> my $string = $d-&gt;rs();
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>Returns the last widget's data as a (possibly multiline) string.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>a SCALAR.</p>  <h3>rv( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> my $string = $d-&gt;rv();
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>Returns the last widget's exit status, aka: return value.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>a SCALAR.</p>  <h2>WIDGET METHODS</h2> <h3>yesno( )</h3>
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

</dl> <p>TRUE (1) for a response of OK or FALSE (0) for anything else.</p>  <h3>inputbox( )</h3>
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

</dl> <p>a SCALAR if the response is OK and FALSE (0) for anything else.</p>  <h3>password( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> my $string = $d-&gt;password( text =&gt; 'Enter some hidden text.' );
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>Present the end user with a text input field, that has hidden input, and a message.</p><p>Note that the GDialog backend will provide a regular inputbox instead of a password box because gdialog doesn't support passwords. GDialog is on it's way to the proverbial software heaven so this isn't a real problem. Use Zenity instead :)</p> 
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
                                      'tag3', 'item3' ] );
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>Present the user with a selectable list.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>a SCALAR of the chosen tag if the response is OK and FALSE (0) for anything else.</p>  <h3>checklist( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> my @selection1 = $d-&gt;checklist( text =&gt; 'Select one:',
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

</dl> <pre> my $selection1 = $d-&gt;radiolist( text =&gt; 'Select one:',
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

</dl> <pre> my $text = $d-&gt;dselect( path =&gt; '/path/to/a/file/or/directory' );
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>Present the user with a file selection widget preset with the given path. Unlike <b>fselect()</b> this widget will only return a directory selection.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>a SCALAR if the response is OK and FALSE (0) for anything else.</p>  <h2>SEE ALSO</h2>
<dl> 
<dt>PERLDOC</dt> 
<dd> <pre> UI::Dialog::GNOME
 UI::Dialog::KDE
 UI::Dialog::Console
 UI::Dialog::Backend
 UI::Dialog::Backend::ASCII
 UI::Dialog::Backend::CDialog
 UI::Dialog::Backend::GDialog
 UI::Dialog::Backend::KDialog
 UI::Dialog::Backend::Nautilus
 UI::Dialog::Backend::Whiptail
 UI::Dialog::Backend::XDialog
 UI::Dialog::Backend::XOSD
 UI::Dialog::Backend::Zenity
    </pre> </dd> 
<dt>MAN FILES</dt> 
<dd> <pre> dialog(1), whiptail(1), zenity(1), gdialog(1), Xdialog(1),
 osd_cat(1), kdialog(1) and nautilus(1)
    </pre> </dd>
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
