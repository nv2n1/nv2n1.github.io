---
title: "Tk::chooseDirectory(3)"
name: "tk-choosedirectory"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-choosedirectory/"
description: "Tk::chooseDirectory – pops up a dialog box for the user to select a directory."
---

<p>Tk::chooseDirectory – pops up a dialog box for the user to select a directory.</p> <h2>SYNOPSIS</h2>
<pre><code>$widget-&gt;chooseDirectory( ?option value ...? );</code></pre><h2>DESCRIPTION</h2>
<p>The method <b>chooseDirectory</b> is implemented as a perl wrapper on the core tk &quot;command&quot; <b>tk_chooseDirectory</b>, and <i>$widget</i><i></i> is passed as the argument to the hidden <b>-parent</b> option.</p>
<p>The <b>chooseDirectory</b> method pops up a dialog box for the user to select a directory. The following <i>option-value</i> pairs are possible as command line arguments:</p>
<dl> 
<dt><b>-initialdir</b> <i>dirname</i></dt> 
<dd>Specifies that the directories in <i>directory</i> should be displayed when the dialog pops up. If this parameter is not specified, then the directories in the current working directory are displayed. If the parameter specifies a relative path, the return value will convert the relative path to an absolute path. This option may not always work on the Macintosh. This is not a bug. Rather, the <i>General Controls</i> control panel on the Mac allows the end user to override the application default directory.</dd> 
<dt><b>-parent</b> $widget</dt> 
<dd>Makes $widget the logical parent of the dialog. The dialog is displayed on top of its parent window.</dd> 
<dt><b>-title</b> <i>titleString</i></dt> 
<dd>Specifies a string to display as the title of the dialog box. If this option is not specified, then a default title will be displayed.</dd> 
<dt><b>-mustexist</b> <i>boolean</i></dt> 
<dd>Specifies whether the user may specify non-existant directories. If this parameter is true, then the user may only select directories that already exist. The default value is <i>false</i>.</dd>
</dl> <h2>CAVEATS</h2>
<p>Perl does not have a concept of encoded filesystems yet. This means that operations on filenames like &quot;opendir&quot; and &quot;open&quot; still use byte semantics. Tk however uses character semantics internally, which means that you can get filenames with the UTF-8 flag set in functions like &quot;chooseDirectory&quot;, &quot;getOpenFile&quot; and similar. It's the user's responsibility to determine the encoding of the underlying filesystem and convert the result into bytes, e.g.</p>

<pre>    use Encode;
    ...
    my $dir = $mw-&gt;chooseDirectory;
    $dir = encode(&quot;windows-1252&quot;, $dir);
    opendir DIR, $dir or die $!;
    ...
</pre>
<p>See also &quot;When Unicode Does Not Happen&quot; in perlunicode and &quot;Unicode in Filenames&quot; in perltodo.</p> <h2>EXAMPLE</h2>
<pre>    my $dir = $mw-&gt;chooseDirectory(-initialdir =&gt; '~',
                                   -title =&gt; 'Choose a directory');
    if (!defined $dir) {
        warn 'No directory selected';
    } else {
        warn &quot;Selected $dir&quot;;
    }
</pre> <h2>SEE ALSO</h2>
<p>Tk::getOpenFile, Tk::getOpenFile</p> <h2>KEYWORDS</h2>
<p>directory selection dialog</p>
