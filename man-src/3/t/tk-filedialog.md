---
title: "Tk::FileDialog(3)"
name: "tk-filedialog"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-filedialog/"
description: "Tk::FileDialog – A highly configurable File Dialog widget for Perl/Tk."
---

<p>Tk::FileDialog – A highly configurable File Dialog widget for Perl/Tk.</p> <h2>DESCRIPTION</h2>
<p>The widget is composed of a number of sub-widgets, namely, a listbox for files and (optionally) directories, an entry for filename, an (optional) entry for pathname, an entry for a filter pattern, a 'ShowAll' checkbox (for enabling display of .* files and directories), and three buttons, namely OK, Rescan, and Cancel. Note that the labels for all subwidgets (including the text for the buttons and Checkbox) are configurable for foreign language support. The Listboxes will respond to characters typed over them with scrolling to the first line that starts with the given character (or next etc. if this character is not present).</p> <h2>SYNOPSIS</h2>
<h3>Usage Description</h3><p>To use FileDialog, simply create your FileDialog objects during initialization (or at least before a Show). When you wish to display the FileDialog, invoke the 'Show' method on the FileDialog object; The method will return either a file name, a path name, or undef. undef is returned only if the user pressed the Cancel button.</p><h3>Example Code</h3><p>The following code creates a FileDialog and calls it. Note that perl5.002gamma is required.</p><pre><code> #!/usr/bin/perl -w
 use Tk;
 use Tk::FileDialog;
 use strict;
 my($main) = MainWindow-&gt;new;
 my($Horiz) = 1;
 my($fname);
 my($LoadDialog) = $main-&gt;FileDialog(-Title =&gt;'This is my title',
                                    -Create =&gt; 0);
 print "Using FileDialog Version ",$LoadDialog-&gt;Version,"\n";
 $LoadDialog-&gt;configure(-FPat =&gt; '*pl',
                       -ShowAll =&gt; 'NO');
 $main-&gt;Entry(-textvariable =&gt; \$fname)
        -&gt;pack(-expand =&gt; 1,
               -fill =&gt; 'x');
 $main-&gt;Button(-text =&gt; 'Kick me!',
              -command =&gt; sub {
                  $fname = $LoadDialog-&gt;Show(-Horiz =&gt; $Horiz);
                  if (!defined($fname)) {
                      $fname = "Fine,Cancel, but no Chdir anymore!!!";
                      $LoadDialog-&gt;configure(-Chdir =&gt;'NO');
                  }
              })
        -&gt;pack(-expand =&gt; 1,
               -fill =&gt; 'x');
 $main-&gt;Checkbutton(-text =&gt; 'Horizontal',
                   -variable =&gt; \$Horiz)
        -&gt;pack(-expand =&gt; 1,
               -fill =&gt; 'x');
 $main-&gt;Button(-text =&gt; 'Exit',
              -command =&gt; sub {
                  $main-&gt;destroy;
              })
        -&gt;pack(-expand =&gt; 1,
               -fill =&gt; 'x');
 MainLoop;
 print "Exit Stage right!\n";
 exit;</code></pre><h2>METHODS</h2>
<p>The following non-standard methods may be used with a FileDialog object</p> <h3>Show</h3>
<p>Displays the file dialog box for the user to operate. Additional configuration items may be passed in at Show-time In other words, this code snippet:</p>

<pre>  $fd-&gt;Show(-Title =&gt; 'Ooooh, Preeeeeety!');
</pre>
<p>is the same as this code snippet:</p>

<pre>  $fd-&gt;configure(-Title =&gt; 'Ooooh, Preeeeeety!');
  $fd-&gt;Show;
</pre> <h3>Version</h3>
<p>Returns the current Version of FileDialog</p> <h2>CONFIGURATION</h2>
<p>Any of the following configuration items may be set via the configure (or Show) method, or retrieved via the cget method.</p> <h3><i>Flags</i></h3>
<p>Flags may be configured with either 1,'true', or 'yes' for 1, or 0, 'false', or 'no' for 0. Any portion of 'true', 'yes', 'false', or 'no' may be used, and case does not matter.</p>
<dl> 
<dt>-Chdir</dt> 
<dd>Enable the user to change directories. The default is 1. If disabled, the directory list box will not be shown.</dd> 
<dt>-Create</dt> 
<dd>Enable the user to specify a file that does not exist. If not enabled, and the user specifies a non-existent file, a dialog box will be shown informing the user of the error (This Dialog Box is configurable via the EDlg* switches, below). <p>default: 1</p> </dd> 
<dt>-ShowAll</dt> 
<dd>Determines whether hidden files (.*) are displayed in the File and Directory Listboxes. The default is 0. The Show All Checkbox reflects the setting of this switch.</dd> 
<dt>-DisableShowAll</dt> 
<dd>Disables the ability of the user to change the status of the ShowAll flag. The default is 0 (the user is by default allowed to change the status).</dd> 
<dt>-Grab</dt> 
<dd>Enables the File Dialog to do an application Grab when displayed. The default is 1.</dd> 
<dt>-Horiz</dt> 
<dd>True sets the File List box to be to the right of the Directory List Box. If 0, the File List box will be below the Directory List box. The default is 1.</dd> 
<dt>-SelDir</dt> 
<dd>If True, enables selection of a directory rather than a file, and disables the actions of the File List Box. The default is 0.</dd>
</dl> <h3><i>Special</i></h3>
<dl> 
<dt>-FPat</dt> 
<dd>Sets the default file selection pattern. The default is '*'. Only files matching this pattern will be displayed in the File List Box.</dd> 
<dt>-Geometry</dt> 
<dd>Sets the geometry of the File Dialog. Setting the size is a dangerous thing to do. If not configured, or set to '', the File Dialog will be centered.</dd> 
<dt>-SelHook</dt> 
<dd>SelHook is configured with a reference to a routine that will be called when a file is chosen. The file is called with a sole parameter of the full path and file name of the file chosen. If the Create flag is disabled (and the user is not allowed to specify new files), the file will be known to exist at the time that SelHook is called. Note that SelHook will also be called with directories if the SelDir Flag is enabled, and that the FileDialog box will still be displayed. The FileDialog box should <b>not</b> be destroyed from within the SelHook routine, although it may generally be configured. <p>SelHook routines return 0 to reject the selection and allow the user to reselect, and any other value to accept the selection. If a SelHook routine returns non-zero, the FileDialog will immediately be withdrawn, and the file will be returned to the caller.</p> <p>There may be only one SelHook routine active at any time. Configuring the SelHook routine replaces any existing SelHook routine. Configuring the SelHook routine with 0 removes the SelHook routine. The default SelHook routine is undef.</p> </dd>
</dl> <h3><i>Strings</i></h3>
<p>The following two switches may be used to set default variables, and to get final values after the Show method has returned (but has not been explicitly destroyed by the caller)</p>
<dl> 
<dt>-File</dt> 
<dd>The file selected, or the default file. The default is ''.</dd> 
<dt>-Path</dt> 
<dd>The path of the selected file, or the initial path. The default is $ENV{'HOME'}.</dd>
</dl> <h3><i>Labels and Captions</i></h3>
<p>For support of internationalization, the text on any of the subwidgets may be changed.</p>
<dl> 
<dt>-Title</dt> 
<dd>The Title of the dialog box. The default is 'Select File:'.</dd> 
<dt>-DirLBCaption</dt> 
<dd>The Caption above the Directory List Box. The default is 'Directories'.</dd> 
<dt>-FileLBCaption</dt> 
<dd>The Caption above the File List Box. The default is 'Files'.</dd> 
<dt>-FileEntryLabel</dt> 
<dd>The label to the left of the File Entry. The Default is 'Filename:'.</dd> 
<dt>-PathEntryLabel</dt> 
<dd>The label to the left of the Path Entry. The default is 'Pathname:'.</dd> 
<dt>-FltEntryLabel</dt> 
<dd>The label to the left of the Filter entry. The default is 'Filter:'.</dd> 
<dt>-ShowAllLabel</dt> 
<dd>The text of the Show All Checkbutton. The default is 'Show All'.</dd>
</dl> <h3><i>Button Text</i></h3>
<p>For support of internationalization, the text on the three buttons may be changed.</p>
<dl> 
<dt>-OKButtonLabel</dt> 
<dd>The text for the OK button. The default is 'OK'.</dd> 
<dt>-RescanButtonLabel</dt> 
<dd>The text for the Rescan button. The default is 'Rescan'.</dd> 
<dt>-CancelButtonLabel</dt> 
<dd>The text for the Cancel button. The default is 'Cancel'.</dd>
</dl> <h3><i>Error Dialog Switches</i></h3>
<p>If the Create switch is set to 0, and the user specifies a file that does not exist, a dialog box will be displayed informing the user of the error. These switches allow some configuration of that dialog box.</p>
<dl> 
<dt>-EDlgTitle</dt> 
<dd>The title of the Error Dialog Box. The default is 'File does not exist!'.</dd> 
<dt>-EDlgText</dt> 
<dd>The message of the Error Dialog Box. The variables $path, $file, and $filename (the full path and filename of the selected file) are available. The default is <i>&quot;You must specify an existing file.\n(\$filename not found)&quot;</i></dd>
</dl> <h2>Author</h2>
<p><b>Brent B. Powers, Merrill Lynch (B2Pi)</b></p>
<p>powers@ml.com</p>
<p>This code may be distributed under the same conditions as Perl itself.</p>
