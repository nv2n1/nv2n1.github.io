---

title: "latexrevise(1)"
name: "latexrevise"
section: "1"
letter: "l"
url: "/docs/linux/man/1-latexrevise/"
description: "latexrevise – selectively remove markup and text from latexdiff output"
---

<p>latexrevise – selectively remove markup and text from latexdiff output</p> <h2>SYNOPSIS</h2>
<pre><code>latexrevise [ OPTIONS ] [ diff.tex ] &gt; revised.tex</code></pre><h2>DESCRIPTION</h2>
<p><i>latexrevise</i> reads a file &quot;diff.tex&quot; (output of <i>latexdiff</i>), and remove the markup commands. If no filename is given the input is read from standard input. The command can be used in <i>ACCEPT</i>, <i>DECLINE</i>, or <i>SIMPLIFY</i> mode, or can be used to remove user-defined latex commands from the input (see <b>-c</b>, <b>-e</b>, <b>-m</b>, and <b>-n</b> below). In <i>ACCEPT</i> mode, all appended text fragments (or preamble lines) are kept, and all discarded text fragments (or preamble lines) are deleted. In <i>DECLINE</i> mode, all discarded text fragments are kept, and all appended text fragments are deleted. If you wish to keep some changes, edit the diff.tex file in advance, and manually remove those tokens which would otherwise be deleted. Note that <i>latexrevise</i> only pays attention to the &quot;\DIFaddbegin&quot;, &quot;\DIFaddend&quot;, &quot;\DIFdelbegin&quot;, and &quot;\DIFdelend&quot; tokens and corresponding FL varieties. All &quot;\DIFadd&quot; and &quot;\DIFdel&quot; commands (but not their contents) are simply deleted. The commands added by latexdiff to the preamble are also removed. In <i>SIMPLIFY</i> mode, &quot;\DIFaddbegin, \DIFaddend, \DIFdelbegin, \DIFdelend&quot; tokens and their corresponding &quot;FL&quot; varieties are kept but all other markup (e.g. &quot;DIFadd&quot; and &lt;\DIFdel&gt;) is removed. The result will not in general be valid latex-code but it will be easier to read and edit in preparation for a subsequent run in <i>ACCEPT</i> or <i>DECLINE</i> mode. In <i>SIMPLIFY</i> mode the preamble is left unmodified.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b> or <b>--accept</b></dt> 
<dd>Run in <i>ACCEPT</i> mode (delete all blocks marked by &quot;\DIFdelbegin&quot; and &quot;\DIFdelend&quot;).</dd> 
<dt><b>-d</b> or <b>--decline</b></dt> 
<dd>Run in <i>DECLINE</i> mode (delete all blocks marked by &quot;\DIFaddbegin&quot; and &quot;\DIFaddend&quot;).</dd> 
<dt><b>-s</b> or <b>--simplify</b></dt> 
<dd>Run in <i>SIMPLIFY</i> mode (Keep all &quot;\DIFaddbegin&quot;, &quot;\DIFaddend&quot;, &quot;\DIFdelbegin&quot;, &quot;\DIFdelend&quot; tokens, but remove all other latexdiff markup from body).</dd>
</dl>
<p>Note that the three mode options are mutually exclusive. If no mode option is given, <i>latexrevise</i> simply removes user annotations and markup according to the following four options. These functions can be very useful outside the latexdiff context, too</p>
<dl> 
<dt><b>-c cmd</b> or <b>--comment=cmd</b></dt> 
<dd>Remove &quot;\cmd{...}&quot; sequences. &quot;cmd&quot; is supposed to mark some explicit annotations which should be removed from the file before release.</dd> 
<dt><b>-e envir</b> or <b>--comment-environment=envir</b></dt> 
<dd>Remove explicit annotation environments from the text, i.e. remove  <pre>            \begin{envir}
            ...
            \end{envir}
    </pre> <p>blocks.</p> </dd> 
<dt><b>-m cmd</b> or <b>--markup=cmd</b></dt> 
<dd>Remove the markup command &quot;\cmd&quot; but leave its argument, i.e. turn &quot;\cmd{abc}&quot; into &quot;abc&quot;.</dd> 
<dt><b>-n envir</b> or <b>--markup-environment=envir</b></dt> 
<dd>Similarly, remove &quot;\begin{envir}&quot; and &quot;\end{envir}&quot; commands but leave content of the environment in the text.</dd> 
<dt><b>-r cmd</b> or <b>--replace=cmd</b></dt> 
<dd>For constructions &quot;\\cmd{..}{..}&quot;, remove the command, leave the content of first argument, and delete second argument, i.e. turn &quot;\cmd{abc}{def}&quot; into &quot;abc&quot;.</dd> 
<dt><b>-V</b> or <b>--verbose</b></dt> 
<dd>Verbose output</dd> 
<dt><b>-q</b> or <b>--no-warnings</b></dt> 
<dd>Do not warn users about &quot;\DIDadd{..}&quot; or &quot;\DIFdel{..}&quot; statements which should have been removed already.</dd>
</dl> <h2>BUGS</h2>
<p>The current version is a beta version which has not yet been extensively tested. It has not been actively maintained so might not process output of newer versions of latexdiff entirely correctly. Please submit bug reports using the issue tracker of the github repository page <i>https://github.com/ftilmann/latexdiff.git</i>, or send them to <i>tilmann -- AT -- gfz-potsdam.de</i>. Include the serial number of <i>latexrevise</i> (Option --version). If you come across latexdiff output which is not processed correctly by <i>latexrevise</i> please include the problem file as well as the old and new files on which it is based, ideally edited to only contain the offending passage as long as that still reproduces the problem.</p>
<p>Note that <i>latexrevise</i> gets confused by commented &quot;\begin{document}&quot; or &quot;\end{document}&quot; statements</p> <h2>SEE ALSO</h2>
<p>latexdiff</p> <h2>PORTABILITY</h2>
<p><i>latexrevise</i> does not make use of external commands and thus should run on any platform supporting PERL v5 or higher.</p> <h2>AUTHOR</h2>
<p>Copyright (C) 2004 Frederik Tilmann</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License Version 3</p>
