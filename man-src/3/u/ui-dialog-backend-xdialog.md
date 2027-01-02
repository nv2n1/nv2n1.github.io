---
title: "UI::Dialog::Backend::XDialog(3)"
name: "ui-dialog-backend-xdialog"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ui-dialog-backend-xdialog/"
description: "UI::Dialog::Backend::XDialog – backend for the Xdialog(1)"
---

<p>UI::Dialog::Backend::XDialog – backend for the Xdialog(1)</p> <h2>SYNOPSIS</h2>
<pre><code>  use UI::Dialog::Backend::XDialog;
  my $d = new UI::Dialog::Backend::XDialog ( backtitle =&gt; 'Demo',
                                             title =&gt; 'Default',
                                             height =&gt; 20, width=&gt;65,
                                             listheight =&gt; 5 );
  $d-&gt;msgbox( title =&gt; 'Welcome!', text =&gt; 'Welcome one and all!' );</code></pre><h2>ABSTRACT</h2>
<p>UI::Dialog::Backend::XDialog is the UI::Dialog backend for the <b>Xdialog</b>(1) application. While this module is used through UI::Dialog or any other meta module only the compatible methods are ever accessible. However, when using this module directly in your application (as in the SYNOPSIS example) you are given access to all the options and features of the real <b>Xdialog</b>(1) application.</p> <h2>DESCRIPTION</h2>
<p>This backend is a wrapper for the <b>Xdialog</b>(1) application and as such attempts to extend every facet of <b>Xdialog</b>(1) to you the Perl programmer. The best reference for finding out about the various widgets, please read the fine <b>Xdialog</b>(1) manual as it's got the definitive details on the Xdialog application itself. This perldoc simply briefly describes all the supported options and widgets.</p>
<p>Note that XDialog supports newlines (\n) within it's message text area, UI::Dialog strips the newlines in order to not break all the other backends. If you're using XDialog specifically, you can set the <b>literal</b> option to 1 and the message text will be left as it was literally given.</p> <h2>EXPORT</h2>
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

</dl> <p>A blessed object reference of the UI::Dialog::Backend::XDialog class.</p> 
<dl> 
<dt>OPTIONS</dt> 
<dd>The (...)'s after each option indicate the default for the option. An * denotes support by all the widget methods on a per-use policy defaulting to the values decided during object creation.</dd>
</dl> <dl> 
<dt><b>debug = 0,1,2</b> (0)</dt> 
 
<dt><b>literal = 0,1</b> (0)</dt> 
 
<dt><b>PATH = [ /bin, /usr/bin, /usr/local/bin, /opt/bin ]</b> (as indicated)</dt> 
 
<dt><b>wmclass = &quot;name&quot;</b> ('') *</dt> 
 
<dt><b>rc-file = &quot;/path/to/any/gtkrc&quot;</b> ('') *</dt> 
 
<dt><b>backtitle = &quot;backtitle&quot;</b> ('') *</dt> 
 
<dt><b>title = &quot;title&quot;</b> ('') *</dt> 
 
<dt><b>allowclose = 0,1</b> (0) *</dt> 
 
<dt><b>noclose = 0,1</b> (0) *</dt> 
 
<dt><b>screencenter = 0,1</b> (0) *</dt> 
 
<dt><b>undermouse = 0,1</b> (0) *</dt> 
 
<dt><b>autoplacement = 0,1</b> (0) *</dt> 
 
<dt><b>center = 0,1</b> (0) *</dt> 
 
<dt><b>right = 0,1</b> (0) *</dt> 
 
<dt><b>left = 0,1</b> (0) *</dt> 
 
<dt><b>fill = 0,1</b> (0) *</dt> 
 
<dt><b>nowrap = 0,1</b> (0) *</dt> 
 
<dt><b>wrap = 0,1</b> (0) *</dt> 
 
<dt><b>crwrap = 0,1</b> (0) *</dt> 
 
<dt><b>nocrwrap = 0,1</b> (0) *</dt> 
 
<dt><b>buttonsstyle = default,icon,text</b> (default) *</dt> 
 
<dt><b>fixedfont = 0,1</b> (0) *</dt> 
 
<dt><b>editable = 0,1</b> (0) *</dt> 
 
<dt><b>timestamp = 0,1</b> (0) *</dt> 
 
<dt><b>datestamp = 0,1</b> (0) *</dt> 
 
<dt><b>reverse = 0,1</b> (0) *</dt> 
 
<dt><b>keepcolors = 0,1</b> (0) *</dt> 
 
<dt><b>interval = \d+</b> (0) *</dt> 
 
<dt><b>notags = 0,1</b> (0) *</dt> 
 
<dt><b>itemhelp = 0,1</b> (0) *</dt> 
 
<dt><b>defaultitem = &quot;tag&quot;</b> ('') *</dt> 
 
<dt><b>icon = &quot;/path/to/file.xpm&quot;</b> ('') *</dt> 
 
<dt><b>nook = 0,1</b> (0) *</dt> 
 
<dt><b>nocancel = 0,1</b> (0) *</dt> 
 
<dt><b>nobuttons = 0,1</b> (0) *</dt> 
 
<dt><b>defaultno = 0,1</b> (0) *</dt> 
 
<dt><b>wizard = 0,1</b> (0) *</dt> 
 
<dt><b>help = &quot;help&quot;</b> ('') *</dt> 
 
<dt><b>print = &quot;lp0&quot;</b> ('') *</dt> 
 
<dt><b>check = &quot;label&quot;</b> ('') *</dt> 
 
<dt><b>oklabel = &quot;label&quot;</b> ('') *</dt> 
 
<dt><b>cancellabel = &quot;label&quot;</b> ('') *</dt> 
 
<dt><b>beepbin = &quot;/usr/bin/beep&quot;</b> ('/usr/bin/beep') *</dt> 
 
<dt><b>beepbefore = 0,1</b> (0) *</dt> 
 
<dt><b>beepafter = 0,1</b> (0) *</dt> 
 
<dt><b>begin = [ </b><b>$y</b><b>, </b><b>$x</b><b> ]</b> (0) *</dt> 
 
<dt><b>ignoreeof = 0,1</b> (0) *</dt> 
 
<dt><b>smooth = 0,1</b> (0) *</dt> 
 
<dt><b>height = \d+</b> (20) *</dt> 
 
<dt><b>width = \d+</b> (65) *</dt> 
 
<dt><b>listheight = \d+</b> (5) *</dt> 
 
<dt><b>percentage = \d+</b> (0)</dt> 

</dl>  <h2>WIDGET METHODS</h2> <h3>yesno( )</h3>
<dl> 
<dt>EXAMPLE</dt> 
<dd> <pre> if ($d-&gt;yesno( text =&gt; 'A binary type question?') ) {
     # user pressed yes
 } else {
     # user pressed no or cancel
 }
    </pre> </dd> 
<dt>DESCRIPTION</dt> 
<dd>Present the end user with a message box that has two buttons, yes and no.</dd> 
<dt>RETURNS</dt> 
<dd>TRUE (1) for a response of YES or FALSE (0) for anything else.</dd>
</dl> <h3>msgbox( )</h3>
<dl> 
<dt>EXAMPLE</dt> 
<dd> <pre> $d-&gt;msgbox( text =&gt; 'A simple message' );
    </pre> </dd> 
<dt>DESCRIPTION</dt> 
<dd>Pesent the end user with a message box that has an OK button.</dd> 
<dt>RETURNS</dt> 
<dd>TRUE (1) for a response of OK or FALSE (0) for anything else.</dd>
</dl> <h3>infobox( )</h3>
<dl> 
<dt>EXAMPLE</dt> 
<dd> <pre> $d-&gt;infobox( text =&gt; 'Information to convey.', timeout =&gt; 5000 );
    </pre> </dd> 
<dt>DESCRIPTION</dt> 
<dd>Present the end user with a message box that disappears after a certain length of time. The 'timeout' argument is representative of milliseconds. The default timeout is 5000 milliseconds (5 seconds). Yes this message will self destruct! You can also use the alternate timeout option of 'wait' in which is interpreted in seconds instead of milliseconds</dd> 
<dt>RETURNS</dt> 
<dd>TRUE (1) for a response of OK / normal timeout or FALSE (0) for anything else.</dd>
</dl> <h3>gauge_start( ) progress_start( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> $d-&gt;gauge_start( text =&gt; 'gauge...', percentage =&gt; 1 );
 $d-&gt;progress_start( text =&gt; 'progres...', percentage =&gt; 1 );
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>Display a meter bar to the user. This get's the widget realized but requires the use of the other gauge_*() methods for functionality. There are two such meter bars provided by <b>Xdialog</b>(1) and both are handled independantly of each other. This allows for an interesting situation... two progress meters up at the same time, both fully functional.</p>
<pre> #
 # Progressive Duality :)
 #
 $d-&gt;gauge_start( text =&gt; 'gauge...', begin =&gt; [ 10, 10 ] );
 $d-&gt;progress_start( text =&gt; 'progres...' );
 foreach my $i (10,20,30,40,50,60,70,80,90,100) {
     $d-&gt;gauge_set($i);
     sleep(1);
     $d-&gt;progress_set($i);
     sleep(1);
 }
 $d-&gt;gauge_stop();
 $d-&gt;progress_stop();
</pre> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>TRUE (1) if the widget loaded fine and FALSE (0) for anything else.</p>  <h3>gauge_inc( ) progress_inc( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> $d-&gt;gauge_inc( 1 );
 $d-&gt;progress_inc( 1 );
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>Increment the meter by the given amount.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>TRUE (1) if the widget incremented fine and FALSE (0) for anything else.</p>  <h3>gauge_dec( ) progress_dec( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> $d-&gt;gauge_dec( 1 );
 $d-&gt;progress_dec( 1 );
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>Decrement the meter by the given amount.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>TRUE (1) if the widget decremented fine and FALSE (0) for anything else.</p>  <h3>gauge_set( ) progress_set( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> $d-&gt;gauge_set( 99 );
 $d-&gt;progress_inc( 99 );
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>Set the meter bar to the given amount.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>TRUE (1) if the widget set fine and FALSE (0) for anything else.</p>  <h3>gauge_text( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> $d-&gt;gauge_text( 'string' );
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>Set the meter bar message to the given string.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>TRUE (1) if the widget set fine and FALSE (0) for anything else.</p>  <h3>gauge_stop( ) progress_stop( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> $d-&gt;gauge_stop();
 $d-&gt;progress_stop();
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>End the meter bar widget process.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>TRUE (1) if the widget closed fine and FALSE (0) for anything else.</p>  <h3>password( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> my $string = $d-&gt;password( text =&gt; 'Enter some (hidden) text.' );
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>Present the end user with a text input field that doesn't reveal the input (except to the script) and a message.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>a SCALAR if the response is OK and FALSE (0) for anything else.</p>  <h3>passwords2( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> my @strings = $d-&gt;passwords2( text =&gt; 'Enter some (hidden) text.',
                               label1 =&gt; 'first field label',
                               label2 =&gt; 'second field label' );
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>Present the end user with two (labeled) password input fields.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>an ARRAY of up to two elements if the response is OK and FALSE (0) for anything else.</p>  <h3>passwords3( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> my @strings = $d-&gt;passwords3( text =&gt; 'Enter some (hidden) text.',
                               label1 =&gt; 'first field label',
                               label2 =&gt; 'second field label',
                               label3 =&gt; 'third field label' );
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>Present the end user with three (labeled) passsword input fields.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>an ARRAY of up to three elements if the response is OK and FALSE (0) for anything else.</p>  <h3>inputbox( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> my $string = $d-&gt;inputbox( text =&gt; 'Enter some text...',
                            entry =&gt; 'this is the input field' );
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>Present the end user with a text input field and a message.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>a SCALAR if the response is OK and FALSE (0) for anything else.</p>  <h3>inputsbox2( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> my @strings = $d-&gt;inputsbox2( text =&gt; 'Enter some text.',
                               label1 =&gt; 'first field label',
                               input1 =&gt; '1st input field',
                               label2 =&gt; 'second field label',
                               input2 =&gt; '2nd input field' );
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>Present the end user with two (labeled) text input fields.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>an ARRAY of up to two elements if the response is OK and FALSE (0) for anything else.</p>  <h3>inputsbox3( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> my @strings = $d-&gt;inputsbox3( text =&gt; 'Enter some text.',
                               label1 =&gt; 'first field label',
                               input1 =&gt; '1st input field',
                               label2 =&gt; 'second field label',
                               input2 =&gt; '2nd input field',
                               label3 =&gt; 'third field label',
                               input3 =&gt; '3rd input field' );
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>Present the end user with three (labeled) text input fields.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>an ARRAY of up to three elements if the response is OK and FALSE (0) for anything else.</p>  <h3>combobox( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> my $string = $d-&gt;combobox( text =&gt; 'Enter some text.',
                            editable =&gt; 1, list =&gt; [ 'item1',
                                                     'item2' ] );
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>Present the end user with a (possibly editable) dropdown list.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>a SCALAR or TRUE (1) if the response is OK and FALSE (0) for anything else.</p>  <h3>rangebox( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> my $string = $d-&gt;rangebox( text =&gt; 'Pick a number...',
                            min =&gt; 0, max =&gt; 100, def =&gt; 50 );
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>Present the end user with a range slider and a message.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>a SCALAR if the response is OK and FALSE (0) for anything else.</p>  <h3>rangesbox2( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> my @strings = $d-&gt;rangesbox2( text =&gt; 'Pick a number...',
                               label1 =&gt; 'first slider label',
                               min1 =&gt; 0, max1 =&gt; 100, def1 =&gt; 50,
                               label2 =&gt; 'second slider label',
                               min1 =&gt; 0, max2 =&gt; 10, def2 =&gt; 5 );
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>Present the end user with two (labeled) text range fields.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>an ARRAY of up to two elements if the response is OK and FALSE (0) for anything else.</p>  <h3>rangesbox3( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> my @strings = $d-&gt;rangesbox3( text =&gt; 'Pick a number...',
                               label1 =&gt; 'first slider label',
                               min1 =&gt; 10, max1 =&gt; 100, def1 =&gt; 50,
                               label2 =&gt; 'second slider label',
                               min2 =&gt; 1, max2 =&gt; 10, def2 =&gt; 5,
                               label3 =&gt; 'third slider label',
                               min3 =&gt; 2, max3 =&gt; 7, def3 =&gt; 5 );
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>Present the end user with three (labeled) range sliders.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>an ARRAY of up to three elements if the response is OK and FALSE (0) for anything else.</p>  <h3>spinbox( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> my $string = $d-&gt;spinbox( text =&gt; 'Pick a number...',
                           min =&gt; 0, max =&gt; 100, def =&gt; 50 );
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>Present the end user with a spin slider and a message.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>a SCALAR if the response is OK and FALSE (0) for anything else.</p>  <h3>spinsbox2( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> my @strings = $d-&gt;spinsbox2( text =&gt; 'Pick a number...',
                              label1 =&gt; 'first slider label',
                              min1 =&gt; 0, max1 =&gt; 100, def1 =&gt; 50,
                              label2 =&gt; 'second slider label',
                              min1 =&gt; 0, max2 =&gt; 10, def2 =&gt; 5 );
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>Present the end user with two (labeled) text spin fields.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>an ARRAY of up to two elements if the response is OK and FALSE (0) for anything else.</p>  <h3>spinsbox3( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> my @strings = $d-&gt;spinsbox3( text =&gt; 'Pick a number...',
                              label1 =&gt; 'first slider label',
                              min1 =&gt; 10, max1 =&gt; 100, def1 =&gt; 50,
                              label2 =&gt; 'second slider label',
                              min2 =&gt; 1, max2 =&gt; 10, def2 =&gt; 5,
                              label3 =&gt; 'third slider label',
                              min3 =&gt; 25, max3 =&gt; 75, def3 =&gt; 50 );
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>Present the end user with three (labeled) spin sliders.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>an ARRAY of up to three elements if the response is OK and FALSE (0) for anything else.</p>  <h3>textbox( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> $d-&gt;textbox( path =&gt; '/path/to/a/text/file' );
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>Present the end user with a simple scrolling box containing the contents of the given text file.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>TRUE (1) if the response is OK and FALSE (0) for anything else.</p>  <h3>editbox( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> my $text = $d-&gt;editbox( path =&gt; '/path/to/a/text/file' );
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>Present the end user with an editable scrolling box containing the contents of the given text file.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>a multiline SCALAR if the response is OK and FALSE (0) for anything else.</p>  <h3>tailbox( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> $d-&gt;tailbox( path =&gt; '/path/to/a/text/file' );
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>Present the end user with a scrolling box containing the contents of the given text file. The contents of the window is constantly updated in a similar manner to that of the unix <b><a href="/docs/linux/man/1-tail/">tail</a></b>(1) command.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>TRUE (1) if the response is OK and FALSE (0) for anything else.</p>  <h3>logbox( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> $d-&gt;logbox( path =&gt; '/path/to/a/text/file',
             timestamp =&gt; 1, datestamp =&gt; 1, reverse =&gt; 0 );
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>Present the end user with a scrolling box containing the contents of the given text file. The contents of the window is constantly updated in a similar manner to that of the unix <b><a href="/docs/linux/man/1-tail/">tail</a></b>(1) command. In addition, this widget can also colourize the output based on any ASCII colour escape sequences found within the file.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>TRUE (1) if the response is OK and FALSE (0) for anything else.</p>  <h3>menu( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> my $selection1 = $d-&gt;menu( text =&gt; 'Select one:',
                            list =&gt; [ 'tag1', 'item1',
                                      'tag2', 'item2',
                                      'tag3', 'item3' ] );
 my $selection2 = $d-&gt;menu( text =&gt; 'Select one:',
                            itemhelp =&gt; 1,
                            list =&gt; [ 'tag1', 'item1', 'help1',
                                      'tag2', 'item2', 'help2',
                                      'tag3', 'item3', 'help3' ]
                          );
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>Present the user with a selectable list and optional help tips.</p> 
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
 my @selection2 = $d-&gt;checklist( text =&gt; 'Select one:',
                                 itemhelp =&gt; 1,
                                 list =&gt; [ 'tag1',
                                           [ 'item1', 0, 'help1' ],
                                           'tag2',
                                           [ 'item2', 1, 'help2' ],
                                           'tag3',
                                           [ 'item3', 1, 'help3' ]
                                         ]
                               );
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>Present the user with a selectable checklist and optional help tips.</p> 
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
 my $selection2 = $d-&gt;radiolist( text =&gt; 'Select one:',
                                 itemhelp =&gt; 1,
                                 list =&gt; [ 'tag1',
                                           [ 'item1', 0, 'help1' ],
                                           'tag2',
                                           [ 'item2', 1, 'help2' ],
                                           'tag3',
                                           [ 'item3', 0, 'help3' ]
                                         ]
                               );
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>Present the user with a selectable radiolist and optional help tips.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>a SCALAR of the chosen tag if the response is OK and FALSE (0) for anything else.</p>  <h3>buildlist( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> my $selection1 = $d-&gt;buildlist( text =&gt; 'Select one:',
                                 list =&gt; [ 'tag1', [ 'item1', 0 ],
                                           'tag2', [ 'item2', 1 ],
                                           'tag3', [ 'item3', 0 ] ]
                               );
 my $selection2 = $d-&gt;buildlist( text =&gt; 'Select one:',
                                 itemhelp =&gt; 1,
                                 list =&gt; [ 'tag1',
                                           [ 'item1', 0, 'help1' ],
                                           'tag2',
                                           [ 'item2', 1, 'help2' ],
                                           'tag3',
                                           [ 'item3', 0, 'help3' ]
                                         ]
                                );
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>Present the user with a buildable list and optional help tips.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>a SCALAR of the chosen tag if the response is OK and FALSE (0) for anything else.</p>  <h3>treeview( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> my $selection1 = $d-&gt;treeview( text =&gt; 'Select one:',
                                list =&gt; [ 'tag1',
                                          [ 'item1', 0, 1 ],
                                          'tag2',
                                          [ 'item2', 1, 2 ],
                                          'tag3',
                                          [ 'item3', 0, 2 ]
                                        ]
                              );
 my $selection2 = $d-&gt;treeview( text =&gt; 'Select one:',
                                itemhelp =&gt; 1,
                                list =&gt; [ 'tag1',
                                          [ 'item1',0,1,'help1' ],
                                          'tag2',
                                          [ 'item2',1,2,'help2' ],
                                          'tag3',
                                          [ 'item3',0,2,'help3' ]
                                        ]
                              );
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>Present the user with a treeview of items and optional help tips. The treeview list is made up of an array(ref) consisting of a name (which is returned upon user selection) and an array reference containg the details of the item. The details array is made up of a description string, a status indicator (1,0), the desired tree depth and the optional help string.</p>
<pre> [ 'ReturnName',
   [ 'Description of item',
     $status,
     $depth,
     'help string is ignored unless itemhelp is non-null.'
   ]
 }
</pre> 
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

</dl> <p>a SCALAR if the response is OK and FALSE (0) for anything else.</p>  <h3>calendar( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> my $date = $d-&gt;calendar( text =&gt; 'Pick a date...',
                          day =&gt; 1, month =&gt; 1, year =&gt; 1970 );
 my ($m,$d,$y) = split(/\//,$date);
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>Present the user with a calendar widget preset with the given date.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>a SCALAR if the response is OK and FALSE (0) for anything else.</p>  <h3>timebox( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> my $time = $d-&gt;timebox( text =&gt; 'What time?' );
 my ($h,$m,$s) = split(/\:/,$time);
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>Present the user with a time widget preset with the current time.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>a SCALAR if the response is OK and FALSE (0) for anything else.</p>  <h2>SEE ALSO</h2>
<dl> 
<dt>PERLDOC</dt> 
<dd> <pre> UI::Dialog
 UI::Dialog::GNOME
 UI::Dialog::Backend
 UI::Dialog::Backend::Nautilus
 UI::Dialog::Backend::XOSD
    </pre> </dd> 
<dt>MAN FILES</dt> 
<dd> <pre> Xdialog(1)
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
