---
title: "ctags-universal-lang-iPythonCell(7)"
name: "ctags-universal-lang-ipythoncell"
section: "7"
letter: "c"
url: "/docs/linux/man/7-ctags-universal-lang-ipythoncell/"
description: "ctags-lang-iPythonCell – The man page of the iPythonCell parser for Universal Ctags"
---

<p>ctags-lang-iPythonCell - The man page of the iPythonCell parser for Universal Ctags</p> <h2>SYNOPSIS</h2>
<pre><code>ctags ... --extras=+{subparser} --languages=+iPythonCell,Python \
[--extras-IPythonCell=+{doubleSharps}] \
[--regex-IPythonCell=/&lt;PATTERN&gt;/\n/c/] ...</code></pre><h2>DESCRIPTION</h2>
<p>iPythonCell parser is a subparser stacked on top of the Python parser. It works when:</p> <ul> <li>the Python parser is enabled,</li> <li>the <b>subparser</b> extra is enabled, and</li> <li>the iPythonCell parser itself is enabled.</li>
</ul><p>The iPythonCell parser extracts cells explained as in vim-ipython-cell (&lt;https://github.com/hanschen/vim-ipython-cell/blob/master/README.md&gt;).</p> <h2>KIND(S)</h2>
<p>The iPythonCell parser defines only a <b>cell</b> kind.</p> <h2>EXTRA(S)</h2>
<p>Tagging cells staring with <b>##...</b> is disabled by default because the pattern is too generic; with that pattern unwanted tags can be extracted.</p>
<p>Enable <b>doubleSharps</b> language specific extra for tagging cells staring with <b>##...</b>.</p> <h2>CUSTOMIZING</h2>
<p>If your favorite cell pattern is not supported in the parser, you can define the pattern in your <b>.ctagd.d/your.ctags</b> or command lines. Here is an example how to support &quot;<b># CTAGS: ...</b>&quot;:</p>
<p>&quot;input.py&quot;</p> 
<pre>x=1
# CTAGS: DEFINE F
def F():
        # CTAGS: DO NOTING
        pass
</pre>
<p>&quot;output.tags&quot; with &quot;--options=NONE --sort=no --extras=+{subparser} --regex-IPythonCell=/[ t]*# CTAGS:[ ]?(.*)$/1/c/ -o - input.py&quot;</p> 
<pre>x    input.py        /^x=1$/;&quot;       v
DEFINE F     input.py        /^# CTAGS: DEFINE F$/;&quot; c
F    input.py        /^def F():$/;&quot;  f
DO NOTING    input.py        /^      # CTAGS: DO NOTING$/;&quot;  c
</pre>
<p>You can put &quot;<b>--regex-IPythonCell=/[ \t]*# CTAGS:[ ]?(.*)$/\1/c/</b>&quot; in <b>your.ctags</b> to avoid specifying the pattern repeatedly.</p> <h2>SEE ALSO</h2>
<p>ctags(1), ctags-client-tools(7), ctags-lang-python(7)</p>
