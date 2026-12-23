---
title: "ctags-universal-lang-rmarkdown(7)"
name: "ctags-universal-lang-rmarkdown"
section: "7"
letter: "c"
url: "/docs/linux/man/7-ctags-universal-lang-rmarkdown/"
description: "ctags-lang-rmarkdown – Random notes about tagging R Markdown source code with Universal Ctags"
---

<p>ctags-lang-rmarkdown - Random notes about tagging R Markdown source code with Universal Ctags</p> <h2>SYNOPSIS</h2>
<pre><code>ctags ...--extras=+{subparser}{guest} --languages=+RMarkdown ...
ctags ...--extras=+{subparser}{guest} --language-force=RMarkdown ...
ctags ...--extras=+{subparser}{guest} --map-RMarkdown=+.rmd ...</code></pre><h2>DESCRIPTION</h2>
<p>RMarkdown parser is an exclusive subparser stacked on top of the Markdown parser. It works when:</p> <ul> <li>the Markdown parser is enabled,</li> <li>the <b>subparser</b> extra is enabled, and</li> <li>the RMarkdown parser itself is enabled.</li>
</ul><p>The RMarkdown parser extends the way of detecting <b>codeblocks</b> from the Markdown parser. This extension is for running guest parsers on <b>code chunks</b>.</p>
<p>The Markdown parser expects the following syntax represents codeblocks:</p> 
<pre>```language-name
        ...
```
</pre>
<p>For an example</p> 
<pre>```r
        ...
```
</pre>
<p>The RMarkdown parser accepts the following syntax for code chunks:</p> 
<pre>```{language-name chunk-label, ...}
        ...
```
</pre>
<p>For an example</p> 
<pre>```{r precalc fig.height=4}
        ...
```
</pre>
<p>Give <i>--extras=+{guest}</i> for enabling <b>guest</b> to command line if you want to run proper parsers on lines inside code chunks.</p>
<p>The parser extracts chunk labels coming after <i>language-name</i> as <i>chunklabel</i> kind objects. In the example, the RMarkdown parser extracts <i>precalc</i> as a <i>chunklabel</i> kind object. The <i>chunklabel</i> kind is enabled by default.</p> <h2>EXAMPLES</h2>
<p>&quot;input.rmd&quot;</p> 
<pre># Section 1
```{r myblock}
        zero_fun &lt;- function () {
                return 0
        }
```
# Section 2
</pre>
<p>&quot;output.tags&quot; with &quot;--options=NONE --extras=+{guest} --fields=+KZln -o - input.rmd&quot;</p> 
<pre>Section 1       input.rmd       /^# Section 1$/;&quot;       chapter line:1  language:Markdown
Section 2       input.rmd       /^# Section 2$/;&quot;       chapter line:9  language:Markdown
myblock input.rmd       /^```{r myblock}$/;&quot;    chunklabel      line:3  language:RMarkdown
zero_fun        input.rmd       /^      zero_fun &lt;- function () {$/;&quot;   function        line:4  language:R
</pre>
<h2>SEE ALSO</h2>
<p>ctags(1), ctags-client-tools(7), ctags-lang-r(7), R Markdown: The Definitive Guide &lt;https://bookdown.org/yihui/rmarkdown/&gt;</p>
