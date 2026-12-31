---

title: "codeblocks(1)"
name: "codeblocks"
section: "1"
letter: "c"
url: "/docs/linux/man/1-codeblocks/"
description: "Code::Blocks – The open-source, cross-platform IDE"
---

<p>Code::Blocks – The open-source, cross-platform IDE</p> <h2>SYNOPSIS</h2>
<pre><code>codeblocks [-h] [-ns] [-d] [--prefix &lt;str&gt;] [-p &lt;str&gt;] [--profile &lt;str&gt;] [--rebuild] [--build] [--target &lt;str&gt;] [--no-batch-window-close] [--batch-build-notify] [filename(s)...]</code></pre><h2>DESCRIPTION</h2>
<p><b>codeblocks</b> launches the Code::Blocks IDE. Its various command-line arguments are listed below.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Displays the list of accepted command-line arguments.</dd> 
<dt><b>-ns</b></dt> 
<dd>Do not display a splash screen on startup. The splash screen can be completely disabled in the program's environment options.</dd> 
<dt><b>-d</b></dt> 
<dd>Enable the debugging log.</dd> 
<dt><b>--prefix</b></dt> 
<dd>Specify an alternate path for Code::Blocks to find its shared files.</dd> 
<dt><b>-p, --profile</b></dt> 
<dd>Set which profile to use. If you set the profile to <b>ask</b> , Code::Blocks will display a list with all the known profiles to choose from.</dd> 
<dt><b>--rebuild</b></dt> 
<dd>Start a batch rebuild (i.e. &quot;clean&quot; and &quot;build&quot;) job on the filenames passed as arguments. The filenames can be either projects or workspaces.</dd> 
<dt><b>--build</b></dt> 
<dd>Start a batch build (i.e. no &quot;clean&quot;) job on the filenames passed as arguments. The filenames can be either projects or workspaces.</dd> 
<dt><b>--target</b></dt> 
<dd>Specify a single build target to build in the batch build (or rebuild) job.</dd> 
<dt><b>--no-batch-window-close</b></dt> 
<dd>When the batch job ends, the log window closes too. This option keeps it open until you manually close it.</dd> 
<dt><b>--batch-build-notify</b></dt> 
<dd>Display a message when the batch job finishes.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>Batch build myproject.cpp, only the &quot;Debug&quot; target and keep the batch job window open when finished:</p>
<pre>codeblocks --build --target=&quot;Debug&quot; --no-batch-window-close myproject.cbp
Batch rebuild everything in myproject.cbp:
codeblocks --rebuild myproject.cbp</pre> <h2>AUTHOR</h2>
<pre>Yiannis &quot;mandrav&quot; Mandravellos (mandrav@codeblocks.org)</pre> <h2>HISTORY</h2>
<p>2006 - Initial version</p>
