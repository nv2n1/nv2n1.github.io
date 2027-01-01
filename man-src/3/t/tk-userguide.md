---
title: "Tk::UserGuide(3)"
name: "tk-userguide"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-userguide/"
description: "Tk::UserGuide – Writing Tk applications in Perl 5"
---

<p>Tk::UserGuide – Writing Tk applications in Perl 5</p> <h2>DESCRIPTION</h2>
<p>This document is for beginners. It assumes you know some <b>Perl</b>, and have it and Tk running. If you are <i>not</i> currently reading this document courtesy of the <b>widget</b> demonstration program, please be sure to run <b>widget</b>, as it will show you the various widget types supported by Tk and how to use them. <b>widget</b> should be installed in your default path, so type <i>widget</i> at a command prompt.</p>
<p>Here are links to other novice tutorials:</p>
<p>&lt;http://www.lehigh.edu/~sol0/ptk/tpj1.html&gt; &lt;http://www.lehigh.edu/~sol0/ptk/perlmonth01/pm1.html&gt;</p>
<p><i>Mastering Perl/Tk</i> is the definitive book on Perl/Tk:</p>
<p>&lt;http://www.oreilly.com/catalog/mastperltk&gt;</p> <h2>Some Background</h2>
<p>Tk GUI programming is event-driven. (This may already be familiar to you.) In event-driven programs, the main GUI loop is outside of the user program and inside the GUI library. This loop - initiated by calling <b>MainLoop</b> - watches all events of interest and activates the correct handler procedures to handle these events. Some of these handler procedures may be user-supplied; others will be part of the library.</p>
<p>For a programmer, this means that you're not watching what is happening; instead, you are requested by the toolkit to perform actions whenever necessary. So, you're not watching for 'raise window / close window / redraw window' requests, but you tell the toolkit which routine will handle such cases, and the toolkit will call the procedures when required. These procedures are known as <i>callbacks</i>, and some of them you write yourself.</p> <h2>First Requirements</h2>
<p><b>Perl</b> programs that use Tk need to include &quot;use Tk&quot;. A program should also use &quot;use strict&quot; and the <b>-w</b> switch to ensure the program is working without common errors.</p>
<p>Any Perl/Tk application starts by creating the Tk <b>MainWindow</b>. You then create items inside the <b>MainWindow</b>, and/or create new windows called <b>Toplevel</b>s that also contain child items, before starting the <b>MainLoop</b>, which is the last logical statment in your program. You can also create more items and windows while you're running, using callbacks. Items are only shown on the display after they have been arranged by a <i>geometry manager</i> like <b>pack</b>; more information on this later. <b>MainLoop</b> starts the GUI and handle all events. That's all there is to it! A trivial one-window example is shown below:</p>

<pre>    #!/usr/bin/perl -w  
    use Tk;
    use strict;
    my $mw = MainWindow-&gt;new;
    $mw-&gt;Label(-text =&gt; 'Hello, world!')-&gt;pack;
    $mw-&gt;Button(
        -text    =&gt; 'Quit',
        -command =&gt; sub { exit },
    )-&gt;pack;
    MainLoop;
</pre>
<p>Please run this example. It shows you two widget types, a <b>Label</b> and a <b>Button</b>, and how they are packed. When clicked, the <b>Button</b> widget invokes the callback specified by the &quot;-command&quot; option. Finally, note the typical Tk style using &quot;-option&quot; =&gt; &quot;value&quot; pairs.</p> <h2>Widget creation</h2>
<p>Tk windows and widgets are hierarchical, i.e. one window includes one or more other windows. You create the first Tk window using &quot;MainWindow-&gt;new&quot;. This returns a window handle, assigned to $mw in the example above. Keep track of the main handle, commonly called a <i>widget reference</i>.</p>
<p>You can use any Tk handle to create child widgets within the window (or widget). This is done by calling the Tk constructor method on the variable. In the example above, the &quot;Label&quot; method called from $mw creates a <b>Label</b> widget inside the <b>MainWindow</b>. In the constructor call, you can specify various options; you can later add or change options for any widget using the <b>configure</b> method, which takes the same parameters as the constructor. The one exception to the hierarchical structure is the <b>Toplevel</b> constructor, which creates a new outermost window.</p>
<p>After you create any widget (other than the <b>MainWindow</b> or <b>Toplevel</b>s, you must render it by calling <b>pack</b>. (This is not entirely true; more later)). If you do not need to refer to the widget after construction and packing, call <b>pack</b> off the constructor results, as shown for the <b>Label</b> and <b>Button</b> in the example above. Note that the result of the compound call is the result of <b>pack</b>, which is a valid Tk handle.</p>
<p>Windows and widgets are deleted by calling <b>destroy</b> on them; this will delete and un-draw the widget and all its children.</p> <h2>Standard Tk widgets</h2>
<p>Here is an itemize of the standard Tk widget set.</p>
<dl> 
<dt>Button</dt> 
 
<dt>Canvas</dt> 
 
<dt>Checkbutton</dt> 
 
<dt>Entry</dt> 
 
<dt>Frame</dt> 
 
<dt>Label</dt> 
 
<dt>Labelframe</dt> 
 
<dt>Listbox</dt> 
 
<dt>Menu</dt> 
 
<dt>Menubutton</dt> 
 
<dt>Message</dt> 
 
<dt>Panedwindow</dt> 
 
<dt>Radiobutton</dt> 
 
<dt>Scale</dt> 
 
<dt>Scrollbar</dt> 
 
<dt>Spinbox</dt> 
 
<dt>Text</dt> 
 
<dt>Toplevel</dt> 

</dl>
<p>Perl/Tk provides an equal number of new widgets, above and beyond this core set.</p>
<dl> 
<dt>Adjuster</dt> 
 
<dt>Balloon</dt> 
 
<dt>BrowseEntry</dt> 
 
<dt>ColorEditor</dt> 
 
<dt>Dialog</dt> 
 
<dt>DialogBox</dt> 
 
<dt>DirTree</dt> 
 
<dt>ErrorDialog</dt> 
 
<dt>FBox</dt> 
 
<dt>FileSelect</dt> 
 
<dt>HList</dt> 
 
<dt>LabEntry</dt> 
 
<dt>LabFrame</dt> 
 
<dt>NoteBook</dt> 
 
<dt>Optionmenu</dt> 
 
<dt>Pane</dt> 
 
<dt>ProgressBar</dt> 
 
<dt>ROText</dt> 
 
<dt>Table</dt> 
 
<dt>TextUndo</dt> 
 
<dt>Tiler</dt> 
 
<dt>TList</dt> 
 
<dt>Tree</dt> 

</dl> <h2>Variables and callback routines</h2>
<p>Most graphical interfaces are used to set up a set of values and conditions, and then perform the appropriate action. The Tk toolkit is different from your average text-based prompting or menu driven system in that you do not collect settings yourself, and decide on an action based on an input code; instead, you leave these values to your toolkit and only get them when the action is performed.</p>
<p>So, where a traditional text-based system would look like this:</p>

<pre>    #!/usr/bin/perl -w
    use strict;
    print &quot;Please type a font name\n&quot;;
    my $font = &lt;&gt;; chomp $font;
    # Validate font
    print &quot;Please type a file name\n&quot;;
    my $filename = &lt;&gt;; chomp $filename;
    # Validate filename
    print &quot;Type &lt;1&gt; to fax, &lt;2&gt; to print\n&quot;;
    my $option = &lt;&gt;; chomp $option;
    if ($option eq 1) {
        print &quot;Faxing $filename in font $font\n&quot;;
    } elsif ($option eq 2) {
        print &quot;Now sending $filename to printer in font $font\n&quot;;
    }
</pre>
<p>The slightly larger example below shows how to do this in Tk. Note the use of callbacks. Note, also, that Tk handles the values, and the subroutine uses the method <b>get</b> to get at the values. If a user changes his mind and wants to change the font again, the application never notices; it's all handled by Tk.</p>

<pre>    #!/usr/bin/perl -w
    use Tk;
    use strict;
    my $mw = MainWindow-&gt;new;
    $mw-&gt;Label(-text =&gt; 'File Name')-&gt;pack;
    my $filename = $mw-&gt;Entry(-width =&gt; 20);
    $filename-&gt;pack;
    $mw-&gt;Label(-text =&gt; 'Font Name')-&gt;pack;
    my $font = $mw-&gt;Entry(-width =&gt; 10);
    $font-&gt;pack;
    $mw-&gt;Button(
        -text =&gt; 'Fax',
        -command =&gt; sub{do_fax($filename, $font)}
    )-&gt;pack;
    $mw-&gt;Button(
        -text =&gt; 'Print',
        -command =&gt; sub{do_print($filename, $font)}
    )-&gt;pack;
    MainLoop;
    sub do_fax {
        my ($file, $font) = @_;
        my $file_val = $file-&gt;get;
        my $font_val = $font-&gt;get;
        print &quot;Now faxing $file_val in font $font_val\n&quot;;
    }
    sub do_print {
        my ($file, $font) = @_;
        my $file_val = $file-&gt;get;
        my $font_val = $font-&gt;get;
        print &quot;Sending file $file_val to printer in font $font_val\n&quot;;
    }
</pre> <h2>The packer - grouping with Frame widgets</h2>
<p>In the examples above, you must have noticed the <b>pack</b> calls. This is one of the more complicated parts of Tk. The basic idea is that any window or widget should be subject to a Tk geometry manager; the <i>packer</i> is one of the placement managers, and <b>grid</b> is another.</p>
<p>The actions of the packer are rather simple: when applied to a widget, the packer positions that widget on the indicated position within the remaining space in its parent. By default, the position is on top; this means the next items will be put below. You can also specify the left, right, or bottom positions. Specify position using <b>-side =&gt; 'right'</b>.</p>
<p>Additional packing parameters specify the behavior of the widget when there is some space left in the <b>Frame</b> or when the window size is increased. If widgets should maintain a fixed size, specify nothing; this is the default. For widgets that you want to fill up the current horizontal and/or vertical space, specify <b>-fill =&gt; 'x'</b>, <b>'y'</b>, or <b>'both'</b>; for widgets that should grow, specify <b>-expand =&gt; 1</b>. These parameters are not shown in the example below; see the <b>widget</b> demonstration.</p>
<p>If you want to group some items within a window that have a different packing order than others, you can include them in a Frame. This is a do-nothing window type that is meant for packing or filling (and to play games with borders and colors).</p>
<p>The example below shows the use of pack and Frames:</p>

<pre>    #!/usr/bin/perl -w
    use Tk;
    use strict;
    # Take top and the bottom - now implicit top is in the middle
    my $mw = MainWindow-&gt;new;
    $mw-&gt;title( 'The MainWindow' );
    $mw-&gt;Label(-text =&gt; 'At the top (default)')-&gt;pack;
    $mw-&gt;Label(-text =&gt; 'At the bottom')-&gt;pack(-side =&gt; 'bottom');
    $mw-&gt;Label(-text =&gt; 'The middle remains')-&gt;pack;
    # Since left and right are taken, bottom will not work...
    my $top1 = $mw-&gt;Toplevel;
    $top1-&gt;title( 'Toplevel 1' );
    $top1-&gt;Label(-text =&gt; 'Left')-&gt;pack(-side =&gt; 'left');
    $top1-&gt;Label(-text =&gt; 'Right')-&gt;pack(-side =&gt; 'right');
    $top1-&gt;Label(-text =&gt; '?Bottom?')-&gt;pack(-side =&gt; 'bottom');
    # But when you use Frames, things work quite alright
    my $top2 = $mw-&gt;Toplevel;
    $top2-&gt;title( 'Toplevel 2' );
    my $frame = $top2-&gt;Frame;
    $frame-&gt;pack;
    $frame-&gt;Label(-text =&gt; 'Left2')-&gt;pack(-side =&gt; 'left');
    $frame-&gt;Label(-text =&gt; 'Right2')-&gt;pack(-side =&gt; 'right');
    $top2-&gt;Label(-text =&gt; 'Bottom2')-&gt;pack(-side =&gt; 'bottom');
    MainLoop;
</pre> <h2>More than one window</h2>
<p>Most real applications require more than one window. As you just saw, you can create more outermost windows by using a <b>Toplevel</b> widget. Each window is independent; destroying a <b>Toplevel</b> window does not affect the others as long as they are not a child of the closed <b>Toplevel</b>. However, exiting the <b>MainWindow</b> will destroy all remaining <b>Toplevel</b> widgets and end the application. The example below shows a trivial three-window application:</p>

<pre>    #!/usr/bin/perl -w
    use Tk;
    use strict;
    my $mw = MainWindow-&gt;new;
    fill_window($mw, 'Main');
    my $top1 = $mw-&gt;Toplevel;
    fill_window($top1, 'First top-level');
    my $top2 = $mw-&gt;Toplevel;
    fill_window($top2, 'Second top-level');
    MainLoop;
    sub fill_window {
        my ($window, $header) = @_;
        $window-&gt;Label(-text =&gt; $header)-&gt;pack;
        $window-&gt;Button(
            -text    =&gt; 'close',
            -command =&gt; [$window =&gt; 'destroy']
        )-&gt;pack(-side =&gt; 'left');
        $window-&gt;Button(
            -text    =&gt; 'exit',
            -command =&gt; [$mw =&gt; 'destroy']
        )-&gt;pack(-side =&gt; 'right');
    }
</pre> <h2>More callbacks</h2>
<p>So far, all callback routines shown called a user procedure. You can also have a callback routine call another Tk routine. This is the way that scroll bars are implemented: scroll-bars can call a Tk item or a user procedure, whenever their position has changed. The Tk item that has a scrollbar attached calls the scrollbar when its size or offset has changed. In this way, the items are linked. You can still ask a scrollbar's position, or set it by hand - but the defaults will be taken care of.</p>
<p>The example below shows a <b>Listbox</b> with a scroll bar. Moving the scrollbar moves the <b>Listbox</b>. Scanning a <b>Listbox</b> (dragging an item with the left mouse button) moves the scrollbar.</p>

<pre>     #!/usr/bin/perl -w
     use Tk;
     use strict;
     my $mw = MainWindow-&gt;new;
     my $box = $mw-&gt;Listbox(
         -relief =&gt; 'sunken',
         -height  =&gt; 5,
         -setgrid =&gt; 1,
    );
    my @items = qw(One Two Three Four Five Six Seven
                   Eight Nine Ten Eleven Twelve);
    foreach (@items) {
       $box-&gt;insert('end', $_);
    }
    my $scroll = $mw-&gt;Scrollbar(-command =&gt; ['yview', $box]);
    $box-&gt;configure(-yscrollcommand =&gt; ['set', $scroll]);
    $box-&gt;pack(-side =&gt; 'left', -fill =&gt; 'both', -expand =&gt; 1);
    $scroll-&gt;pack(-side =&gt; 'right', -fill =&gt; 'y');
    MainLoop;
</pre>
<p>Note that there's a convenience method <b>Scrolled</b> which helps constructing widgets with automatically managed scrollbars.</p> <h2>Canvases and tags</h2>
<p>One of the most powerful widgets in Tk is the <b>Canvas</b> window. In a <b>Canvas</b> window, you can draw simple graphics and include other widgets. The <b>Canvas</b> area may be larger than the visible window, and may then be scrolled. Any item you draw on the canvas has its own id, and may optionally have one or more <i>tags</i>. You may refer to any item by its id, and may refer to any group of items by a common tag; you can move, delete, or change groups of items using these tags, and you can <i>bind</i> actions to tags. For a properly designed (often structured) <b>Canvas</b>, you can specify powerful actions quite simply.</p>
<p>In the example below, actions are bound to circles (single click) and blue items (double-click); obviously, this can be extended to any tag or group of tags.</p>

<pre>    #!/usr/bin/perl -w
    use Tk;
    use strict;
    # Create B&lt;MainWindow&gt; and canvas
    my $mw = MainWindow-&gt;new;
    my $canvas = $mw-&gt;Canvas;
    $canvas-&gt;pack(-expand =&gt; 1, -fill =&gt; 'both');
    # Create various items
    create_item($canvas, 1, 1, 'circle', 'blue', 'Jane');
    create_item($canvas, 4, 4, 'circle', 'red', 'Peter');
    create_item($canvas, 4, 1, 'square', 'blue', 'James');
    create_item($canvas, 1, 4, 'square', 'red', 'Patricia');
    # Single-clicking with left on a 'circle' item invokes a procedure
    $canvas-&gt;bind('circle', '&lt;1&gt;' =&gt; sub {handle_circle($canvas)});
    # Double-clicking with left on a 'blue' item invokes a procedure
    $canvas-&gt;bind('blue', '&lt;Double-1&gt;' =&gt; sub {handle_blue($canvas)});
    MainLoop;
    # Create an item; use parameters as tags (this is not a default!)
    sub create_item {
        my ($can, $x, $y, $form, $color, $name) = @_;
        my $x2 = $x + 1;
        my $y2 = $y + 1;
        my $kind;
        $kind = 'oval' if ($form eq 'circle');
        $kind = 'rectangle' if ($form eq 'square');
        $can-&gt;create(
            ($kind, &quot;$x&quot; . 'c', &quot;$y&quot; . 'c',
            &quot;$x2&quot; . 'c', &quot;$y2&quot; . 'c'),
            -tags =&gt; [$form, $color, $name],
            -fill =&gt; $color);
    }
    # This gets the real name (not current, blue/red, square/circle)
    # Note: you'll want to return a list in realistic situations...
    sub get_name {
        my ($can) = @_;
        my $item = $can-&gt;find('withtag', 'current');
        my @taglist = $can-&gt;gettags($item);
        my $name;
        foreach (@taglist) {
            next if ($_ eq 'current');
            next if ($_ eq 'red' or $_ eq 'blue');
            next if ($_ eq 'square' or $_ eq 'circle');
            $name = $_;
            last;
        }
        return $name;
    }
    sub handle_circle {
        my ($can) = @_;
        my $name = get_name($can);
        print &quot;Action on circle $name...\n&quot;;
    }
    sub handle_blue {
        my ($can) = @_;
        my $name = get_name($can);
        print &quot;Action on blue item $name...\n&quot;;
    }
</pre> <h2>Perl/Tk and Unicode</h2>
<p>Perl/Tk follows Perl's model of handling Unicode. That is, if a string is correctly flagged as a &quot;character&quot; string in the sense like described in &quot;TERMINOLOGY&quot; in Encode, then Perl/Tk will very probably display and handle this string correctly.</p>
<p>Note that every variable which is passed somehow into a Perl/Tk method will be implicitely changed into an internally utf8-flagged variable. Semantically nothing changes, as the series of codepoints stays the same, but things will change when variables with high-bit iso-8859-1 characters will be passed to the &quot;outer&quot; world. In this case you have to explicitly mark the encoding of your output stream if using IO, or encode the variables using Encode for other style of communication.</p>
<p>This is the theory, now some examples.</p>
<p>If you use non-iso-8859-1 characters in the source code, then use either the &quot;use utf8;&quot; or &quot;use encoding '<i>encodingname</i>'&quot; pragma:</p>

<pre>     use utf8;
     use Tk;
     my $x = &quot;some characters using utf8 encoding&quot;;
     tkinit-&gt;Label(-text =&gt; $x)-&gt;pack;
     MainLoop;
</pre>
<p>For data that comes from a file you have to specify the encoding unless it's encoded as ascii or iso-8559-1:</p>

<pre>     use Tk;
     open my $FH, &quot;&lt;:encoding(utf-8)&quot;, &quot;filename&quot; or die $!;
     # or for utf-16 data: open my $FH, &quot;&lt;:encoding(utf-16)&quot;, &quot;filename&quot; or die $!;
     my $data = &lt;$FH&gt;;
     tkinit-&gt;Label(-text =&gt; $data)-&gt;pack;
     MainLoop;
</pre>
<p>Likewise, the encoding must be specified for all data which is read from Tk widgets and that shall be output into a file. For the output, the encoding should be always specified, even if it is iso-8859-1:</p>

<pre>     use Tk;
     $mw = tkinit;
     $mw-&gt;Entry(-textvariable =&gt; \$input)-&gt;pack;
     $mw-&gt;Button(
         -text =&gt; &quot;Write to file&quot;,
         -command =&gt; sub {
             open my $FH, &quot;&gt;:encoding(iso-8859-1)&quot;, &quot;filename&quot; or die $!;
             print $FH $input;
         },
     )-&gt;pack;
     MainLoop;
</pre>
<p>Note that Tk is Unicode-capable. So you need to be prepared that the user has the appropriate input methods activated to enter non-ascii characters. If an output encoding is used which does not cover the whole of Unicode codepoints then a warning will be issued when writing the file, like this:</p>

<pre>    &quot;\x{20ac}&quot; does not map to iso-8859-1 at /usr/local/lib/perl5/site_perl/5.8.8/mach/Tk.pm line 250.
</pre>
<p>Also, the same hexadecimal notation will be used as replacements for the unhandled characters.</p>
<p>Handling encoding in I/O is pretty simple using the &quot;encoding&quot; PerlIO layer, as described above. In other cases, such as when dealing with databases, encoding the data usually has to be done manually, unless the database driver has some means for automatically do this for you. So when working with a MySQL database, one could use:</p>

<pre>     use Tk;
     use DBI;
     use Encode qw(encode);
     $mw = tkinit;
     $mw-&gt;Entry(-textvariable =&gt; \$input)-&gt;pack;
     $mw-&gt;Button(
         -text =&gt; &quot;Write to database&quot;,
         -command =&gt; sub {
             my $dbh = DBI-&gt;connect(&quot;dbi:mysql:test&quot;, &quot;root&quot;, &quot;&quot;) or die;
             my $encoded_input = encode(&quot;iso-8859-1&quot;, $input);
             $dbh-&gt;do(&quot;INSERT INTO testtable VALUES (?)&quot;, undef, $encoded_input) or die;
         },
     )-&gt;pack;
     MainLoop;
</pre>
<p>Unfortunately, there are still places in Perl ignorant of Unicode. One of these places are filenames. Consequently, the file selectors in Perl/Tk do not handle encoding of filenames properly. Currently they suppose that filenames are in iso-8859-1 encoding, at least on Unix systems. As soon as Perl has a concept of filename encodings, then Perl/Tk will also implement such schemes.</p>
