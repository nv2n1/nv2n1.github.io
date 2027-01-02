---
title: "UI::Dialog::Backend::KDialog(3)"
name: "ui-dialog-backend-kdialog"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ui-dialog-backend-kdialog/"
description: "UI::Dialog::Backend::KDialog – backend for the KDE dialog variant."
---

<p>UI::Dialog::Backend::KDialog – backend for the KDE dialog variant.</p> <h2>SYNOPSIS</h2>
<pre><code>  use UI::Dialog::Backend::KDialog;
  my $d = new UI::Dialog::Backend::KDialog ( backtitle =&gt; 'Demo',
                                             title =&gt; 'Default' );
  $d-&gt;msgbox( title =&gt; 'Welcome!', text =&gt; 'Welcome one and all!' );</code></pre><h2>ABSTRACT</h2>
<p>UI::Dialog::Backend::KDialog is the UI::Dialog backend for the KDE dialog variant. While this module is used through UI::Dialog or any other loader module only the compatible methods are ever accessible. However, when using this module directly in your application (as in the SYNOPSIS example) you are given access to all the options and features of the real <b>kdialog</b>(1) application.</p> <h2>DESCRIPTION</h2>
<p>Although this dialog variant doesn't have any progress meters, it does have the benefits of many different file/uri/directory widgets. It's a shame that this is the only dialog variant for KDE.</p> <h2>EXPORT</h2>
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

</dl> <p>A blessed object reference of the UI::Dialog::Backend::KDialog class.</p> 
<dl> 
<dt>OPTIONS</dt> 
<dd>The (...)'s after each option indicate the default for the option. An * denotes support by all the widget methods on a per-use policy defaulting to the values decided during object creation.</dd>
</dl> <dl> 
<dt><b>debug = 0,1,2</b> (0)</dt> 
 
<dt><b>literal = 0,1</b> (0)</dt> 
 
<dt><b>backtitle = &quot;backtitle&quot;</b> ('') *</dt> 
 
<dt><b>title = &quot;title&quot;</b> ('') *</dt> 
 
<dt><b>nocancel = 0,1</b> (0) *</dt> 
 
<dt><b>defaultno = 0,1</b> (0) *</dt> 
 
<dt><b>beepbefore = 0,1</b> (0) *</dt> 
 
<dt><b>beepafter = 0,1</b> (0) *</dt> 
 
<dt><b>extrabutton = 0,1</b> (0) *</dt> 
 
<dt><b>extralabel = &quot;extra label&quot;</b> (0) *</dt> 
 
<dt><b>helpbutton = 0,1</b> (0) *</dt> 
 
<dt><b>helplabel = &quot;help label&quot;</b> (0) *</dt> 
 
<dt><b>maxinput = \d+</b> (0) *</dt> 

</dl>  <h2>WIDGET METHODS</h2> <h3>yesno( ) yesnocancel( ) warningyesno( ) warningyesnocancel( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> # if ($d-&gt;warningyesnocancel( text =&gt; 'A question?') ) {
 # if ($d-&gt;warningyesno( text =&gt; 'A question?') ) {
 # if ($d-&gt;yesnocancel( text =&gt; 'A question?') ) {
 if ($d-&gt;yesno( text =&gt; 'A binary type question?') ) {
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

</dl> <p>TRUE (1) for a response of OK or FALSE (0) for anything else.</p>  <h3>password( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> my $string = $d-&gt;password( text =&gt; 'Enter some (hidden) text.' );
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>Present the end user with a text input field that doesn't reveal the input (except to the script) and a message.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>a SCALAR if the response is OK and FALSE (0) for anything else.</p>  <h3>inputbox( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> my $string = $d-&gt;inputbox( text =&gt; 'Enter some text.',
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

</dl> <p>a SCALAR of the chosen tag if the response is OK and FALSE (0) for anything else.</p>  <h3>fselect( ) getopenfilename( ) getsavefilename( ) getopenurl( ) getsaveurl( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> # my $text = $d-&gt;getsaveurl( path =&gt; '/path/' );
 # my $text = $d-&gt;getopenurl( path =&gt; '/path/' );
 # my $text = $d-&gt;getsavefilename( path =&gt; '/path/' );
 # my $text = $d-&gt;getopenfilename( path =&gt; '/path/' );
 my $text = $d-&gt;fselect( path =&gt; '/path/to/a/file/or/directory' );
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>Present the user with a file selection widget preset with the given path.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>a SCALAR if the response is OK and FALSE (0) for anything else.</p>  <h3>dselect( ) getexistingdirectory( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> # my $text = $d-&gt;getexistingdirectory( path =&gt; '/path/to/a/dir' );
 my $text = $d-&gt;dselect( path =&gt; '/path/to/a/directory' );
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>Present the user with a file selection widget preset with the given path. Unlike <b>fselect()</b> this widget will only return a directory selection.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>a SCALAR if the response is OK and FALSE (0) for anything else.</p>  <h2>SEE ALSO</h2>
<dl> 
<dt>PERLDOC</dt> 
<dd> <pre> UI::Dialog
 UI::Dialog::KDE
 UI::Dialog::Backend
 UI::Dialog::Backend::XOSD
    </pre> </dd> 
<dt>MAN FILES</dt> 
<dd>None. Use `kdialog --help` from a command line.</dd>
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
