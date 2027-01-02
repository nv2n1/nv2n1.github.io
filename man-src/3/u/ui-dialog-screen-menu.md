---
title: "UI::Dialog::Screen::Menu(3)"
name: "ui-dialog-screen-menu"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ui-dialog-screen-menu/"
description: "UI::Dialog::Screen::Menu – wrapper to screen dialogs."
---

<p>UI::Dialog::Screen::Menu – wrapper to screen dialogs.</p> <h2>SYNOPSIS</h2>
<pre><code>  use UI::Dialog::Screen::Menu;
  # $d is an existing instance of UI::Dialog
  my $screen = new UI::Dialog::Screen::Menu ( dialog =&gt; $d );
  $screen-&gt;add_menu_item("This is the label", sub { print "Hello\n"; });
  # $rv is 0 if the user canceled, 1 if any menu item was selected.
  my $rv = $screen-&gt;run();</code></pre><h2>ABSTRACT</h2>
<p>UI::Dialog::Screen::Menu is a helper class which enables a clean and modular code flow for menu driven applications using UI::Dialog. Using callbacks assigned to menu items, a reactionary model to scripting with UI::Dialog becomes rapidly easy.</p> <h2>DESCRIPTION</h2>
<p>UI::Dialog::Screen::Menu is actually &quot;external&quot; to the UI::Dialog core usage. The class simply wraps around an existing UI::Dialog instance for rendering a menu-driven flow of screens.</p>
<p>Using this class, you define a number of screen instances and assign callbacks to each of the menu items. Once defined, simply call <b>run()</b> (or <b>loop()</b> to execute <b>run()</b> indefinitely). When a user selects one of the menu items, the assigned function will be executed. From within those functions, simply call other UI::Dialog::Screen::Menu instances and that's how you branch your user's experience from one screen to the next. See the <b>EXAMPLES</b></p> <h2>EXPORT</h2>
<p>None</p> <h2>INHERITS</h2>
<p>None</p> <h2>CONSTRUCTOR</h2> <h3>new( %options )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> # Have UI::Dialog::Screen::Menu use an existing UI::Dialog instance
 # to render the user interface.
 my $s = new( dialog =&gt; $d );
 # Also accepts UI::Dialog constructor arguments, so that it can create
 # it's own instance of UI::Dialog if none is provided.
 my $s = new( title =&gt; 'Default Title', backtitle =&gt; 'Backtitle',
              width =&gt; 65, height =&gt; 20, listheight =&gt; 5,
              order =&gt; [ 'zenity', 'xdialog', 'gdialog' ] );
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>This is the Class Constructor method. It accepts a list of key =&gt; value pairs and uses them as the defaults when interacting with the various widgets.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>A blessed object reference of the UI::Dialog::Screen::Menu class.</p> 
<dl> 
<dt>OPTIONS</dt> 
<dd>The (...)'s after each option indicate the default for the option. An * denotes support by all the widget methods on a per-use policy defaulting to the values decided during object creation.</dd>
</dl> <dl> 
<dt><b>dialog = UI::Dialog</b> (undef)</dt> 
 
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

</dl>  <h2>STATE METHODS</h2> <h3>run( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> my $rv = $s-&gt;run();
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>Render the screen menu immediately. This method blocks until the user input has been received and acted upon.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>TRUE if the user selected an item from the menu, FALSE otherwise.</p>  <h3>loop( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> $s-&gt;loop();
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>Calls the <b>run()</b> method immediately. Once <b>run()</b> completes it's execution, the <b>loop()</b> decides whether or not to display again. If the return value of <b>run()</b> is TRUE, the <b>loop()</b> will continue. If the use pressed Cancel (or Escape) or any other action other than one of the menu items; the <b>loop()</b> will end. The <b>loop()</b> will also end if the <b>break_loop()</b> method is called.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>TRUE if the user selected an item from the menu, FALSE otherwise.</p>  <h3>is_looping( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> if ($s-&gt;is_looping()) {
     print &quot;Currently in a UI::Dialog::Screen::Menu loop\n&quot;;
 }
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>Returns TRUE if the given screen is in a menu <b>loop()</b>, FALSE otherwise.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>a single SCALAR.</p>  <h3>break_loop( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> $s-&gt;break_loop();
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>Flags the screen menu to stop looping. This does not close or otherwise clear the screen. This simply flags the loop to exit at the end of it's current run.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>None.</p>  <h2>SCREEN METHODS</h2> <h3>add_menu_item( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> my $index = $s-&gt;add_menu_item( &quot;Menu Item Label&quot;, \%some_function );
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>Append a new item to the menu list.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>Returns the list index (starting from 0) of the item that was just appended to the list.</p>  <h3>get_menu_items( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> my @items = $s-&gt;get_menu_items();
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>Returns an array of hashrefs. Each hash contains a &quot;label&quot; and &quot;func&quot; key/value pairs.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>An ARRAY.</p>  <h3>del_menu_item( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> my $old_item = $d-&gt;del_menu_item( $index );
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>Remove a specific item from the menu, addressed by it's list index (starting from 0), and return the menu item as a hashref.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>A HASH containing the 'label' and 'func' of the menu item that was just removed from the menu list.</p>  <h3>set_menu_item( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> # Modify the 'label' and 'func' for a specific menu item
 my $original_item = $s-&gt;set_menu_item( $index, $label, $func );
 # Modify just the label of a menu item
 my $original_item = $s-&gt;set_menu_item( $index, $label, undef );
 # Modify just the func of a menu item
 my $original_item = $s-&gt;set_menu_item( $index, undef, $func );
 # Effectively do nothing
 my $original_item = $s-&gt;set_menu_item( $index, undef, undef );
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>Modify the menu item addressed by the given index (starting from 0). If the 'label' and/or 'func' arguments are undef then the previous value is kept.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>A HASH of the original values for the modified menu item.</p>  <h2>EXAMPLE USAGE</h2>
<p>The below example assumed that $d is an instances of UI::Dialog.</p>

<pre> # Create our first screen
 my $s1 = new UI::Dialog::Screen::Menu ( dialog =&gt; $d );
 $s1-&gt;add_menu_item( &quot;Just an option&quot;, \&amp;some_function );
 # Add a menu item that updates it's own label every time
 # it is selected.
 our $counter = 0;
 $s1-&gt;add_menu_item
  ( &quot;Counter: &quot;.$counter,
    sub {
      my ($self,$dialog,$index) = @_;
      $counter++;
      $self-&gt;set_menu_item($index,&quot;Counter: &quot;.$counter, undef);
    }
  );
 # Create a second screen
 my $s2 = new UI::Dialog::Screen::Menu ( dialog =&gt; $d );
 $s2-&gt;add_menu_item( &quot;Another item&quot;, \&amp;another_function );
 # Link the second screen to an option of the first
 $s1-&gt;add_menu_item( &quot;Goto Screen 2&quot;, sub { $s2-&gt;loop(); } );
 # Start a menu loop and actually display the first screen
 $s1-&gt;loop();
</pre>
<p>Users can get to second menu from selecting the third item on the first menu screen. As long as the user continues to select items from the second menu, it will continue to loop. If the user cancels the second screen, the will return to the first which will itself continue to loop.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>PERLDOC</dt> 
<dd> <pre> UI::Dialog
 UI::Dialog::GNOME
 UI::Dialog::KDE
 UI::Dialog::Console
 UI::Dialog::Screen::Druid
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
