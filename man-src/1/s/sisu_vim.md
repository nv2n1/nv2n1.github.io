---
title: "sisu_vim(1)"
name: "sisu_vim"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sisu_vim/"
description: "sisu_vim – vim syntax and folds file for sisu: markup, structuring, publishing in multiple standard formats, and search"
---

<p> sisu_vim – vim syntax and folds file for sisu: markup, structuring, publishing in multiple standard formats, and search</p> <h2>SISU - VIM,</h2>
<p>RALPH AMISSAH</p>
 
 <h2>1. SISU VIM</h2>
<p><b>Synopsis</b></p>
<p><b>SiSU</b> has syntax highlighting for a number of editors including vim which are documented under:</p>
<p> <br/> /usr/share/doc/sisu/markup-samples/sisu_manual/sisu_syntax_highlighting.sst</p>
<p> <br/> &lt;http://www.sisudoc.org/sisu/sisu_manual/sisu_syntax_highlighting/index.html&gt;</p>
<p><b>SiSU</b> also provides an ftplugin to provide vim folds for <b>SiSU</b> markup, and to set some defaults for <b>SiSU</b> markup in installed by sisu.</p>
<p>Vim 7 includes sisu markup syntax highlighting.</p>
<p>Vim related files are included in: /usr/share/sisu/conf/editor-syntax-etc/vim (including the syntax highlighter, together with an ftplugin which may be sourced if so desired from your vimrc).</p>
<p>sisu-vim actions are activated on files with the suffix .sst .ssm .ssi <br/> .-sst ._sst (and the same with a further .meta extension)</p>

<pre>  &lt;ctrl&gt;F activate folds on headings matched in a document
  (also provides folds when sourced on a ruby program file),
  also :F
  &lt;ctrl&gt;S search and replace down
  &lt;ctrl&gt;G search and replace globally within file
  &lt;ctrl&gt;X ruby regex global search and replace within file
  &lt;ctrl&gt;C set color scheme to slate which is provided</pre>
<p>FURTHER INFORMATION</p>
<p>For more information <b>SiSU</b> see:</p>
<p>&lt;http://sisudoc.org/&gt;</p>
<p>&lt;http://www.jus.uio.no/sisu&gt;</p>
<p>or man sisu</p>
