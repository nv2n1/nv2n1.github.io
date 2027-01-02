---
title: "Analizo::Command::metrics(3)"
name: "analizo-command-metrics"
section: "3"
letter: "a"
url: "/docs/linux/man/3-analizo-command-metrics/"
description: "analizo-metrics – analizo's metric reporting tool"
---

<p>analizo-metrics – analizo's metric reporting tool</p> <h2>USAGE</h2>
<pre>  analizo metrics [OPTIONS] [&lt;input&gt;]
</pre> <h2>DESCRIPTION</h2>
<p>analizo metrics analyzes source code in <i>input</i> and produces a metrics report. If <i>input</i> is omitted, the current directory (<i>.</i>) is assumed.</p>
<p>The produced report is written to the standard output, or to a file using the <i>--output</i> option, using the YAML format (see <i>http://www.yaml.org/</i>)</p>
<p>analizo metrics is part of the analizo suite.</p> <h2>OPTIONS</h2>
<dl> 
<dt>&lt;input&gt;</dt> 
<dd>Tells analizo which source code directory you want to parse.</dd> 
<dt>--extractor &lt;extractor&gt;</dt> 
<dd>Define which extractor method use to parse the source code. Default is Doxyparse. <p>When using the Doxyparse extractor (default), all files matching the languages supported by doxyparse are processed, unless <i>--language</i> is used.</p> </dd> 
<dt>--list, -l</dt> 
<dd>Displays metric list.</dd> 
<dt>--output &lt;file&gt;, -o &lt;file&gt;</dt> 
<dd>Writes the output to &lt;file&gt; instead of standard output.</dd> 
<dt>--globalonly, --global-only, -g</dt> 
<dd>Don't output the details about modules: only output global (project-wide) metrics.</dd> 
<dt>--language &lt;lang&gt;</dt> 
<dd>Process only filenames matching known extensions for the &lt;<i>lang</i>&gt; programming language. To see which languages are supported, pass <b>--language list</b>.</dd> 
<dt>--exclude &lt;dirs&gt;, -x &lt;dirs&gt;</dt> 
<dd>Exclude &lt;<i>dirs</i>&gt; (a colon-separated list of directories) from the analysis. This is useful, for example, when you want to focus on production code and exclude test code from the analysis. You could do that by passing something like pass <b>--exclude test</b>.</dd>
</dl> <h2>OUTPUT FORMAT</h2>
<p>The output is a stream of YAML documents. The first one presents metrics for the project as a whole. The subsequent ones present per-module metrics, and thus there will be as many of them as there are modules in your project.</p> <h2>COPYRIGHT AND AUTHORS</h2>
<p>See <b>analizo(1)</b>.</p>
