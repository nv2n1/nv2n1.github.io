---
title: "Tk::TextUndo(3)"
name: "tk-textundo"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-textundo/"
description: "Tk::TextUndo – perl/tk text widget with bindings to undo changes."
---

<p>Tk::TextUndo – perl/tk text widget with bindings to undo changes.</p> <h2>SYNOPSIS</h2>
<pre><code>use Tk::TextUndo;
$testundo = $parent-&gt;TextUndo(?-option=&gt;value, ...?);</code></pre><h2>DESCRIPTION</h2>
<p>This IS-A text widget with an unlimited 'undo' history but without a re'undo' capability.</p> <h3>Bindings</h3>
<p>The &quot;TextUndo&quot; widget has the same bindings as the Text widget. In addition there are the following bindings:</p>
<dl> 
<dt>Event &lt;L4&gt; &lt;&lt;Undo&gt;&gt;</dt> 
<dd>undo the last change. Pressing &lt;L4&gt; several times undo step by step the changes made to the text widget.</dd>
</dl> <h3>Methods</h3>
<p>The &quot;TextUndo&quot; widget has the same methods as &quot;Text&quot; widget. Additional methods for the &quot;TextUndo&quot; widget are:</p>
<dl> 
<dt>$text-&gt;Load($filename);</dt> 
<dd>Loads the contents of the $filename into the text widget. <b>Load()</b> delete the previous contents of the text widget as well as its undo history of the previous file.</dd> 
<dt>$text-&gt;Save(?$otherfilename?)</dt> 
<dd>Save contents of the text widget to a file. If the $otherfilename is not specified, the text widget contents writes the file of $filename used in the last <b>Load()</b> call. If no file was previously <b>Load()</b>'ed an error message pops up. The default filename of the last <b>Load()</b> call is not overwriten by $otherfilename.</dd> 
<dt>$text-&gt;FileName(?$otherfilename?)</dt> 
<dd>If passed an argument sets the file name associated with the loaded document. Returns the current file name associated with the document.</dd>
</dl> <h2>KEYS</h2>
<p>widget, text, undo</p> <h2>SEE ALSO</h2>
<p>Tk::Text, Tk::ROText</p>
