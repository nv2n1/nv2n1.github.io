---
title: "Curses::UI(3)"
name: "curses-ui"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curses-ui/"
description: "Curses::UI – A curses based OO user interface framework"
---

<p>Curses::UI – A curses based OO user interface framework</p> <h2>VERSION</h2>
<p>Version 0.9609</p> <h2>SYNOPSIS</h2>
<pre><code>    use Curses::UI;
    # create a new C::UI object
    my $cui = Curses::UI-&gt;new( -clear_on_exit =&gt; 1,
                               -debug =&gt; $debug, );
    # this is where we gloss over setting up all the widgets and data
    # structures :)
    # start the event loop
    $cui-&gt;mainloop;</code></pre><h2>DESCRIPTION</h2>
<p>Curses::UI is an object-oriented user interface framework for Perl.</p>
<p>It contains basic widgets (like buttons and text areas), more &quot;advanced&quot; widgets (like UI tabs and a fully-functional basic text editor), and some higher-level classes like pre-fab error dialogues.</p>
<p>See Curses::UI::Tutorial and the &quot;examples&quot; directory of the source distribution for more introductory material.</p> <h2>CONSTRUCTOR</h2>
<p>Create a new Curses::UI object:</p>

<pre>    my $cui = Curses::UI-&gt;new( OPTIONS );
</pre>
<p>where &quot;OPTIONS&quot; is one or more of the following.</p> <h3>-clear_on_exit</h3>
<p>If true, Curses::UI will call &quot;clear&quot; on exit. Defaults to false.</p> <h3>-color_support</h3>
<p>If true, Curses::UI tries to enable color for the application. Defaults to false.</p> <h3>-compat</h3>
<p>If true, Curses::UI will run in compatibility mode, meaning that only very simple characters will be used for creating the widgets. Defaults to false.</p> <h3>-keydelay</h3>
<p>If set to a positive integer, Curses::UI will track elapsed seconds since the user's last keystroke, preventing timer events from occurring for the specified number of seconds afterwards. By default this option is set to '0' (disabled).</p> <h3>-mouse_support</h3>
<p>Curses::UI attempts to auto-discover if mouse support should be enabled or not. This option allows a hard override. Expects a boolean value.</p> <h3>-userdata</h3>
<p>Takes a scalar (frequently a hashref) as its argument, and stows that scalar inside the Curses::UI object where it can be retrieved with the #userdata method. Handy inside callbacks and the like.</p> <h3>-default_colors</h3>
<p>Directs the underlying Curses library to allow use of default color pairs on terminals. Is preset to true and you almost certainly don't want to twiddle it. See &quot;man use_default_colors&quot; if you think you do.</p> <h2>EVENT HANDLING METHODS</h2> <h3>mainloop</h3>
<p>The Curses::UI event handling loop. Call once setup is finished to &quot;start&quot; a C::UI program.</p> <h3>mainloopExit</h3>
<p>This exits the main loop.</p> <h3>schedule_event</h3>
<p>Pushes its argument (a coderef) onto the scheduled event stack</p> <h2>WINDOW/LAYOUT METHODS</h2> <h3>layout</h3>
<p>The layout method of Curses::UI tries to find the size of the screen then calls the &quot;layout&quot; method of every contained object (i.e. window or widget). It is not normally necessary to call this method directly.</p> <h2>CONVENIENCE DIALOG METHODS</h2> <h3>dialog</h3>
<p>Use the &quot;dialog&quot; method to show a dialog window. If you only provide a single argument, this argument will be used as the message to show. Example:</p>

<pre>    $cui-&gt;dialog(&quot;Hello, world!&quot;);
</pre>
<p>If you want to have some more control over the dialog window, you will have to provide more arguments (for an explanation of the arguments that can be used, see Curses::UI::Dialog::Basic. Example:</p>

<pre>    my $yes = $cui-&gt;dialog(
        -message =&gt; &quot;Hello, world?&quot;,
        -buttons =3D&gt; ['yes','no'],
        -values  =&gt; [1,0],
        -title   =&gt; 'Question',
    );
    if ($yes) {
        # whatever
    }
</pre> <h3>error</h3>
<p>The &quot;error&quot; method will create an error dialog. This is basically a Curses::UI::Dialog::Basic, but it has an ASCII-art exclamation sign drawn left to the message. For the rest it's just like &quot;dialog&quot;. Example:</p>

<pre>    $cui-&gt;error(&quot;It's the end of the\n&quot;
               .&quot;world as we know it!&quot;);
</pre> <h3>filebrowser</h3>
<p>Creates a file browser dialog. For an explanation of the arguments that can be used, see Curses::UI::Dialog::Filebrowser. Example:</p>

<pre>    my $file = $cui-&gt;filebrowser(
        -path =&gt; &quot;/tmp&quot;,
        -show_hidden =&gt; 1,
    );
    # Filebrowser will return undef
    # if no file was selected.
    if (defined $file) {
        unless (open F, &quot;&gt;$file&quot;) {
            print F &quot;Hello, world!\n&quot;;
            close F;
    } else {
        $cui-&gt;error(qq(Error on writing to &quot;$file&quot;:\n$!));
    }
</pre> <h3>loadfilebrowser, savefilebrowser</h3>
<p>These two methods will create file browser dialogs as well. The difference is that these will have the dialogs set up correctly for loading and saving files. Moreover, the save dialog will check if the selected file exists or not. If it does exist, it will show an overwrite confirmation to check if the user really wants to overwrite the selected file.</p> <h3>status, nostatus</h3>
<p>Using these methods it's easy to provide status information for the user of your program. The status dialog is a dialog with only a label on it. The status dialog doesn't really get the focus. It's only used to display some information. If you need more than one status, you can call &quot;status&quot; subsequently. Any existing status dialog will be cleaned up and a new one will be created.</p>
<p>If you are finished, you can delete the status dialog by calling the &quot;nostatus&quot; method. Example:</p>

<pre>    $cui-&gt;status(&quot;Saying hello to the world...&quot;);
    # code for saying &quot;Hello, world!&quot;
    $cui-&gt;status(&quot;Saying goodbye to the world...&quot;);
    # code for saying &quot;Goodbye, world!&quot;
    $cui-&gt;nostatus;
</pre> <h3>progress, setprogress, noprogress</h3>
<p>Using these methods it's easy to provide progress information to the user. The progress dialog is a dialog with an optional label on it and a progress bar. Similar to the status dialog, this dialog does not get the focus.</p>
<p>Using the &quot;progress&quot; method, a new progress dialog can be created. This method takes the same arguments as the Curses::IU::Dialog::Progress class.</p>
<p>After that the progress can be set using &quot;setprogress&quot;. This method takes one or two arguments. The first argument is the current position of the progressbar. The second argument is the message to show in the label. If one of these arguments is undefined, the current value will be kept.</p>
<p>If you are finished, you can delete the progress dialog by calling the &quot;noprogress&quot; method.</p>

<pre>    $cui-&gt;progress(
        -max =&gt; 10,
        -message =&gt; &quot;Counting 10 seconds...&quot;,
    );
    for my $second (0..10) {
        $cui-&gt;setprogress($second)
        sleep 1;
    }
    $cui-&gt;noprogress;
</pre> <h2>OTHER METHODS</h2>
<dl> 
<dt><b>leave_curses</b> ( )</dt> 
<dd>Temporarily leaves curses mode and recovers normal terminal mode.</dd> 
<dt><b>reset_curses</b> ( )</dt> 
<dd>Return to curses mode after <b>leave_curses()</b>.</dd> 
<dt><b>add</b> ( ID, CLASS, OPTIONS )</dt> 
<dd>The <b>add</b> method of Curses::UI is almost the same as the <b>add</b> method of Curses::UI::Container. The difference is that Curses::UI will only accept classes that are (descendants) of the Curses::UI::Window class. For the rest of the information see Curses::UI::Container.</dd> 
<dt><b>add_callback</b> ( ID, CODE)</dt> 
<dd>This method lets you add a callback into the mainloop permanently. The code is executed after the input handler has run.</dd> 
<dt><b>delete_callback</b> ( ID )</dt> 
<dd>This method deletes the CODE specified by ID from the mainloop.</dd> 
<dt><b>usemodule</b> ( CLASSNAME )</dt> 
<dd>Loads the with CLASSNAME given module.</dd> 
<dt><b>userdata</b> ( [ SCALAR ] )</dt> 
<dd>This method will return the user internal data stored in the UI object. If a SCALAR parameter is specified it will also set the current user data to it.</dd> 
<dt><b>keydelay</b> ( )</dt> 
<dd>This method is used internally to control timer events when the <b>-keydelay</b> option is set, but it can be called directly it to find out if the required amount of time has passed since the user's last action. <b>keydelay</b>() will return 0 if insufficent time has passed, and will return the number of elapsed seconds otherwise.</dd> 
<dt><b>compat</b> ( [BOOLEAN] )</dt> 
<dd>The <b>-compat</b> option will be set to the BOOLEAN value, unless BOOLEAN is omitted. The method returns the current value for <b>-compat</b>.</dd> 
<dt><b>clear_on_exit</b> ( [BOOLEAN] )</dt> 
<dd>The <b>-clear_on_exit</b> option will be set to the BOOLEAN value, unless BOOLEAN is omitted. The method returns the current value for <b>-clear_on_exit</b>.</dd> 
<dt><b>color</b> ( )</dt> 
<dd>Returns the currently used Curses::UI::Color object</dd> 
<dt><b>set_color</b> ( OBJECT )</dt> 
<dd>Replaces the currently used Color object with another. This can be used to fast change all colors in a Curses::UI application.</dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>Curses</dt> 
 
<dt>Curses::UI::POE (a POE eventsystem and mainloop for Curses::UI)</dt> 
 
<dt>&lt;http://curses-ui.googlecode.com/&gt; (SVN repo, info, and links)</dt> 

</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-curses-ui@rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Curses-UI&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>AUTHOR</h2>
<p>Shawn Boyette &quot;&lt;mdxi@cpan.org&gt;&quot;</p>
<p>See the CREDITS file for additional information.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2001-2002 Maurice Makaay; 2003-2006 Marcus Thiesen; 2007, 2008 Shawn Boyette. All Rights Reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>This package is free software and is provided &quot;as is&quot; without express or implied warranty. It may be used, redistributed and/or modified under the same terms as perl itself.</p> <h2>CLASS LISTING</h2> <h3>Widgets</h3>
<dl> 
<dt>Curses::UI::Buttonbox</dt> 
 
<dt>Curses::UI::Calendar</dt> 
 
<dt>Curses::UI::Checkbox</dt> 
 
<dt>Curses::UI::Label</dt> 
 
<dt>Curses::UI::Listbox</dt> 
 
<dt>Curses::UI::Menubar</dt> 
 
<dt>Curses::UI::MenuListbox (used by Curses::UI::Menubar)</dt> 
 
<dt>Curses::UI::Notebook</dt> 
 
<dt>Curses::UI::PasswordEntry</dt> 
 
<dt>Curses::UI::Popupmenu</dt> 
 
<dt>Curses::UI::Progressbar</dt> 
 
<dt>Curses::UI::Radiobuttonbox</dt> 
 
<dt>Curses::UI::SearchEntry (used by Curses::UI::Searchable)</dt> 
 
<dt>Curses::UI::TextEditor</dt> 
 
<dt>Curses::UI::TextEntry</dt> 
 
<dt>Curses::UI::TextViewer</dt> 
 
<dt>Curses::UI::Window</dt> 

</dl> <h3>Dialogs</h3>
<dl> 
<dt>Curses::UI::Dialog::Basic</dt> 
 
<dt>Curses::UI::Dialog::Error</dt> 
 
<dt>Curses::UI::Dialog::Filebrowser</dt> 
 
<dt>Curses::UI::Dialog::Status</dt> 

</dl> <h3>Base and Support Classes</h3>
<dl> 
<dt>Curses::UI::Widget</dt> 
 
<dt>Curses::UI::Container</dt> 
 
<dt>Curses::UI::Color</dt> 
 
<dt>Curses::UI::Common</dt> 
 
<dt>Curses::UI::Searchable</dt> 

</dl>
