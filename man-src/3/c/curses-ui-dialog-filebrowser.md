---
title: "Curses::UI::Dialog::Filebrowser(3)"
name: "curses-ui-dialog-filebrowser"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curses-ui-dialog-filebrowser/"
description: "Curses::UI::Dialog::Filebrowser – Create and manipulate filebrowser dialogs"
---

<p>Curses::UI::Dialog::Filebrowser – Create and manipulate filebrowser dialogs</p> <h2>CLASS HIERARCHY</h2>
<pre> Curses::UI::Widget
    |
    +----Curses::UI::Container
            |
            +----Curses::UI::Window
                    |
                    +----Curses::UI::Dialog::Filebrowser
</pre> <h2>SYNOPSIS</h2>
<pre><code>    use Curses::UI;
    my $cui = new Curses::UI;
    my $win = $cui-&gt;add('window_id', 'Window');
    # The hard way.
    # -------------
    my $dialog = $win-&gt;add(
        'mydialog', 'Dialog::Filebrowser'
    );
    $dialog-&gt;focus;
    my $file = $dialog-&gt;get();
    $win-&gt;delete('mydialog');
    # The easy way (see Curses::UI documentation).
    # --------------------------------------------
    $file = $cui-&gt;filebrowser();
    $file = $cui-&gt;loadfilebrowser();
    $file = $cui-&gt;savefilebrowser();</code></pre><h2>DESCRIPTION</h2>
<p>Curses::UI::Dialog::Filebrowser is a filebrowser dialog. This type of dialog can be used to select a file, anywhere on the filesystem.</p>
<p>See exampes/demo-Curses::UI::Dialog::Filebrowser in the distribution for a short demo.</p> <h2>OPTIONS</h2>
<ul> <li><b>-title</b> &lt; TEXT &gt; <p>Set the title of the dialog window to TEXT.</p> </li> <li><b>-path</b> &lt; PATH &gt; <p>Set the path to start with to PATH. If this path does not exist, the filebrowser will start in the rootdirectory.</p> </li> <li><b>-file</b> &lt; FILE &gt; <p>Set the filename to start with to FILE.</p> </li> <li><b>-editfilename</b> &lt; BOOLEAN &gt; <p>If BOOLEAN has a true value, the user may edit the filename. This is for example useful for a filebrowser that is used to select a filename to save to. By default this option is set to false.</p> </li> <li><b>-show_hidden</b> &lt; BOOLEAN &gt; <p>If BOOLEAN has a true value, hidden files (the filename starts with a dot) will also be shown. By default this option is set to false.</p> </li> <li><b>-mask</b> &lt; ARRAYREF &gt; <p>If <b>-mask</b> is defined, a filemask popupbox will be added to the filebrowser dialog window. This popupbox will filter the list of files that is displayed, using a regular expression (case insensitive). The ARRAYREF contains a list of array references. Each array reference has two elements: a regexp and a description. Here's an example <b>-mask</b>:</p>  <pre>    my $mask = [
        [ '.',        'All files (*)'       ],
        [ '\.txt$',   'Text files (*.txt)'  ]
        [ 'howto',    'HOWTO documentation' ],
        [ 'core',     'Core files'          ],
    ];
    </pre> </li> <li><b>-mask_selected</b> &lt; INDEX &gt; <p>Normally the first mask in the list of masks will be made active upon creation of the filebrowser. If you want another mask to be active, use the <b>-mask_selected</b> option. Set this value to the index of the mask you want to be active. For example: if you would want the &quot;howto&quot; mask in the above example to be active, you would use the value 2 for <b>-mask_selected</b>.</p> </li>
</ul> <h2>METHODS</h2>
<ul> <li><b>new</b> ( OPTIONS )</li> <li><b>layout</b> ( )</li> <li><b>draw</b> ( BOOLEAN )</li> <li><b>focus</b> ( ) <p>These are standard methods. See Curses::UI::Container for an explanation of these.</p> </li> <li><b>get</b> ( ) <p>This method will return the complete path to the file that was selected using the filebrowser. If no file was selected, this method will return an undefined value.</p> </li>
</ul> <h2>SPECIAL BINDINGS</h2>
<ul> <li><b>escape</b> <p>This will invoke the cancel button, so the filebrowser widget returns without selecting any file.</p> </li> <li><b>~</b> <p>If the directory- or filelistbox of the dialog window has the focus and the tilde (~) button is pressed, the filebrowser will chdir to the homedirectory of the current user.</p> </li>
</ul> <h2>SEE ALSO</h2>
<p>Curses::UI, Curses::UI::Container, Curses::UI::Buttonbox</p> <h2>AUTHOR</h2>
<p>Copyright (c) 2001-2002 Maurice Makaay. All rights reserved.</p>
<p>Maintained by Marcus Thiesen (marcus@cpan.thiesenweb.de)</p>
<p>This package is free software and is provided &quot;as is&quot; without express or implied warranty. It may be used, redistributed and/or modified under the same terms as perl itself.</p>
