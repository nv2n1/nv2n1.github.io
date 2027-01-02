---
title: "UI::Dialog::Backend::ASCII(3)"
name: "ui-dialog-backend-ascii"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ui-dialog-backend-ascii/"
description: "UI::Dialog::Backend::ASCII – Dialog backend for the native Perl mode of basic text."
---

<p>UI::Dialog::Backend::ASCII – Dialog backend for the native Perl mode of basic text.</p> <h2>SYNOPSIS</h2>
<pre><code>  use UI::Dialog::Backend::ASCII;
  my $d = new UI::Dialog::Backend::ASCII ( backtitle =&gt; 'Demo',
                                           title =&gt; 'Default' );
  $d-&gt;msgbox( title =&gt; 'Welcome!', text =&gt; 'Welcome one and all!' );</code></pre><h2>ABSTRACT</h2>
<p>UI::Dialog::Backend::ASCII is the UI::Dialog backend for the native Perl mode of basic text. The widgets are very much &quot;rigid&quot; in that the width and height arguments are completely ignored.</p> <h2>DESCRIPTION</h2>
<p>This backend is intended as a last resort mechanism in that no other dialog variant has been found and so this, the most absolute of bargain basement dialog variant interfaces, is used instead.</p> <h2>EXPORT</h2>
<dl> 
<dt>None</dt> 

</dl> <h2>INHERITS</h2>
<dl> 
<dt>UI::Dialog::Backend</dt> 

</dl> <h2>CONSTRUCTOR</h2> <h3>new( @options )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> my $d = new UI::Dialog::Backend::ASCII ( title =&gt; 'Default Title',
                                          backtitle =&gt; 'Backtitle'
                                        );
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>This is the Class Constructor method. It accepts a list of key =&gt; value pairs and uses them as the defaults when interacting with the various widgets.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>A blessed object reference of the UI::Dialog::Backend::ASCII class.</p> 
<dl> 
<dt>OPTIONS</dt> 
<dd>The (...)'s after each option indicate the default for the option.</dd>
</dl> <dl> 
<dt><b>debug = 0,1,2</b> (0)</dt> 
 
<dt><b>literal = 0,1</b> (0)</dt> 
 
<dt><b>backtitle = &quot;backtitle&quot;</b> ('')</dt> 
 
<dt><b>title = &quot;title&quot;</b> ('')</dt> 
 
<dt><b>nocancel = 0,1</b> (0)</dt> 
 
<dt><b>defaultno = 0,1</b> (0)</dt> 
 
<dt><b>beepbefore = 0,1</b> (0)</dt> 
 
<dt><b>beepafter = 0,1</b> (0)</dt> 
 
<dt><b>extra-button = 0,1</b> (0)</dt> 
 
<dt><b>extra-label = &quot;extra label&quot;</b> (0)</dt> 
 
<dt><b>help-button = 0,1</b> (0)</dt> 
 
<dt><b>help-label = &quot;help label&quot;</b> (0)</dt> 
 
<dt><b>maxinput = \d+</b> (0)</dt> 
 
<dt><b>autoclear = 0,1</b> (0)</dt> 
 
<dt><b>pager = &quot;/usr/bin/pager&quot;</b> ('/usr/bin/pager')</dt> 
 
<dt><b>stty = &quot;/usr/bin/stty&quot;</b> ('/usr/bin/stty')</dt> 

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

</dl> <p>Present the end user with a text input field that doesn't reveal the input (except to the script) and a message.</p> 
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

</dl> <pre> my $text = $d-&gt;dselect( path =&gt; '/path/to/a/file/or/directory' );
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>Present the user with a file selection widget preset with the given path. Unlike <b>fselect()</b> this widget will only return a directory selection.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>a SCALAR if the response is OK and FALSE (0) for anything else.</p>  <h3>spinner( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> print STDOUT &quot;spinner... &quot;;
 for (20,40,60,80,100) { print $d-&gt;spinner(); sleep(1); }
 print STDOUT &quot;\bdone.\n&quot;;
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>Return the next character in the spin sequence prefixed with a backspace (\b) character. The spinner is made up of four ASCII characters; | (pipe), \ (back slash), / (forward slash), - (hyphen).</p><p>The complete sequence is as follows:</p>

<pre> |
 /
 -
 \
 |
 /
 -
 \
</pre> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>A two character SCALAR.</p>  <h3>draw_gauge( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> foreach my $i (20,40,60,80,100) {
   last unless $d-&gt;draw_gauge( bar =&gt; &quot;-&quot;, mark =&gt; &quot;|&quot;, length =&gt; 74,
                               percent =&gt; $i );
   sleep(1);
 }
 foreach my $i (200,500,10000,12000,12345) {
   last unless $d-&gt;draw_gauge( bar =&gt; &quot;-&quot;, mark =&gt; &quot;|&quot;, length =&gt; 74,
                               current =&gt; $i, total =&gt; 12345 );
   sleep(1);
 }
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>Draw a meter bar with a position indicator. You can specify alternate characters for use as the meter bar itself (default is &quot;-&quot;) and the positional marker (default to &quot;|&quot;) as well as an arbitrary length to the bar itself.</p><p>There are two different ways to present the bar, either by specifying the percentage to display or by specifying the current and total values and and the widget will figure out the percentage for you.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>None.</p>  <h3>end_gauge( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> $d-&gt;end_gauge();
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>Simply print a newline for use when the finished with the <b>draw_gauge()</b> widget as that leaves the cursor at the end of the last line of output.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>None.</p>  <h2>SEE ALSO</h2>
<dl> 
<dt>PERLDOC</dt> 
<dd> <pre> UI::Dialog
 UI::Dialog::Backend
 UI::Dialog::Console
    </pre> </dd> 
<dt>MAN FILES</dt> 
<dd><b><a href="/docs/linux/man/1-pager/">pager</a></b>(1), <b><a href="/docs/linux/man/1-less/">less</a></b>(1), <b><a href="/docs/linux/man/1-more/">more</a></b>(1), <b><a href="/docs/linux/man/1-stty/">stty</a></b>(1)</dd>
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
