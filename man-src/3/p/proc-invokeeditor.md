---
title: "Proc::InvokeEditor(3)"
name: "proc-invokeeditor"
section: "3"
letter: "p"
url: "/docs/linux/man/3-proc-invokeeditor/"
description: "Proc::InvokeEditor – Perl extension for starting a text editor"
---

<p>Proc::InvokeEditor – Perl extension for starting a text editor</p> <h2>SYNOPSIS</h2>
<pre><code>  use Proc::InvokeEditor;
  my $edited_text = Proc::InvokeEditor-&gt;edit($unedited_text);</code></pre><h2>DESCRIPTION</h2>
<p>This module provides the ability to supply some text to an external text editor, have it edited by the user, and retrieve the results.</p>
<p>The File::Temp module is used to provide secure, safe temporary files, and File::Temp is set to its highest available level of security. This may cause problems on some systems where no secure temporary directory is available.</p>
<p>When the editor is started, no subshell is used. Your path will be scanned to find the binary to use for each editor if the string given does not exist as a file, and if a named editor contains whitespace, eg) if you try to use the editor &quot;xemacs -nw&quot;, then the string will be split on whitespace and anything after the editor name will be passed as arguments to your editor. A shell is not used but this should cover most simple cases.</p> <h2>METHODS</h2> <h3>new(editors =&gt; [ editor list ], cleanup =&gt; 1)</h3>
<p>This method creates a new Proc::InvokeEditor object. It takes two optional arguments in key =&gt; value form:</p>
<dl> 
<dt>&quot;editors&quot;</dt> 
<dd>This should be a reference to an array of possible editor filenames to use. Each editor listed will be tried in turn until a working editor is found. If this argument is not supplied, an internal default list will be used.</dd> 
<dt>&quot;cleanup&quot;</dt> 
<dd>This specifies whether the temporary file created should be unlinked when the program exits. The default is to unlink the file.</dd> 
<dt>&quot;keep_file&quot;</dt> 
<dd>This specifies whether to reuse the same temporary file between invocations of &quot;edit&quot; on the same Proc::InvokeEditor object. The default is to use a new file each time.</dd>
</dl> <h3><b>editors()</b></h3>
<p>This method gets or sets the list of editors to use. If no argument is supplied, it returns the current value from the object, if an argument is supplied, it changes the value and returns the new value. The argument should be a reference to a list of text editor filenames.</p> <h3>editors_env($arrayref)</h3>
<p>Takes a reference to an array of %ENV keys to use as possible editors. Each $ENV{$key} value is only used if that key exits in %ENV and the value is defined. The new values are prepended to the currently stored list of editors to use.</p> <h3>editors_prepend($arrayref)</h3>
<p>Takes a reference to an array of editors to use, and prepends them to the currently stored list.</p> <h3><b>cleanup()</b></h3>
<p>This method gets or sets whether to cleanup temporary files after the program exits. If no argument is supplied, it returns the current value from the object. If an argument is supplied, it changes the value and returns the new object. The argument should be any true or false value.</p> <h3><b>keep_file()</b></h3>
<p>This method gets or sets whether to reuse temporary files. If no argument is supplied, it returns the current value from the object. If an argument is supplied, it changes the value and returns the new object. The argument should be any true or false value.</p> <h3><b>first_usable()</b></h3>
<p>This method can be called either as a class method, in which it returns the first usable editor of the default list of editors, or as an object method, in which case it returns the first usable editor of the currently configured list.</p>
<p>The return is a reference to an array, the first element of which is a filename, and the other elements of which are appropriate arguments to the the command.</p>
<p>If this method can not find any usable editor, it will die.</p> <h3>edit($unedited_text)</h3>
<p>This can be called as either a class method or an object method.</p>
<p>When called as a class method, it starts an external text editor in the text supplied, and returns the result to you. The text to edit can be supplied either as a scalar, in which case it will be treated as a simple string, or as a reference to an array, in which case it will be treated as an array of lines.</p>
<p>Example use of this form is as follows:</p>

<pre>  my $result = Proc::InvokeEditor-&gt;edit($string);
  my @lines = Proc::InvokeEditor-&gt;edit(\@unedited_lines);
  my @lines = Proc::InvokeEditor-&gt;edit($string);
</pre>
<p>When called as an object method, it behaves identically, but uses configuration parameters from the object:</p>

<pre>  my $editor = new Proc::InvokeEditor(editors =&gt; [ '/usr/bin/emacs' ]);
  $editor-&gt;cleanup(0);
  my $result = $editor-&gt;edit($string);
</pre>
<p>A optional second argument is available $suff - example usage:</p>

<pre>        my $reuslt = Proc::InvokeEditor-&gt;edit($string, '.xml');
</pre>
<p>This specifies a filename suffix to be used when the editor is launched - this can be useful if the data in the file is of a particular type and you want to trigger an editor's syntax highlighting mode.</p> <h2>WINDOWS SUPPORT</h2>
<p>On Windows, the parsing is a bit different and uses shell parsing respecting double quoted paths as the first item for the editor.</p>
<p>The following might work to use Notepad++ as your editor with this module or &quot;git&quot;</p>

<pre>    set EDITOR=&quot;c:\Program Files\Notepad++\notepad++.exe&quot; -multiInst -nosession -notabbar
</pre> <h2>TODO</h2>
<dl> 
<dt>•</dt> 
<dd>Write a test suite.</dd>
</dl> <h2>AUTHOR</h2>
<p>Michael Stevens &lt;mstevens@etla.org&gt;. Also incorporating suggestions and feedback from Leon Brocard and Phil Pennock.</p>
<p>Patches supplied by Tim Booth.</p> <h2>SEE ALSO</h2>
<p>perl.</p> <h2>LICENSE</h2>
<p>This is free software; you can redistribute it and/or modify it under the same terms as Perl 5.</p>
