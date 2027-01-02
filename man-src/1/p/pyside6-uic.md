---
title: "pyside6-uic(1)"
name: "pyside6-uic"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pyside6-uic/"
description: "pyside6-uic – uic"
---

<p>pyside6-uic – uic</p> <h2>SYNOPSIS</h2>
<pre><code>uic [options] [uifile]</code></pre><h2>DESCRIPTION</h2>
<p>Qt User Interface Compiler version 6.11.2</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Displays help on commandline options.</dd> 
<dt><b>--help-all</b></dt> 
<dd>Displays help, including generic Qt options.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Displays version information.</dd> 
<dt><b>-d</b>, <b>--dependencies</b></dt> 
<dd>Display the dependencies.</dd> 
<dt><b>-o</b>, <b>--output</b> &lt;file&gt;</dt> 
<dd>Place the output into &lt;file&gt;</dd> 
<dt><b>-a</b>, <b>--no-autoconnection</b></dt> 
<dd>Do not generate a call to QObject::connectSlotsByName().</dd> 
<dt><b>-p</b>, <b>--no-protection</b></dt> 
<dd>Disable header protection.</dd> 
<dt><b>-n</b>, <b>--no-implicit-includes</b></dt> 
<dd>Disable generation of custom widget #include-directives.</dd> 
<dt><b>--postfix</b> &lt;postfix&gt;</dt> 
<dd>Postfix to add to all generated classnames.</dd> 
<dt><b>--no-qt-namespace</b></dt> 
<dd>Disable wrapping the definition of the generated class in QT_{BEGIN,END}_NAMESPACE.</dd> 
<dt><b>--tr</b>, <b>--translate</b> &lt;function&gt;</dt> 
<dd>Use &lt;function&gt; for i18n.</dd> 
<dt><b>--include</b> &lt;include-file&gt;</dt> 
<dd>Add #include &lt;include-file&gt; to &lt;file&gt;.</dd> 
<dt><b>-g</b>, <b>--generator</b> &lt;python|cpp&gt;</dt> 
<dd>Select generator.</dd> 
<dt><b>-c</b>, <b>--connections</b> &lt;pmf|string&gt;</dt> 
<dd>Connection syntax.</dd> 
<dt><b>--idbased</b></dt> 
<dd>Use id based function for i18n</dd> 
<dt><b>--from-imports</b></dt> 
<dd>Python: generate imports relative to '.'</dd> 
<dt><b>--absolute-imports</b></dt> 
<dd>Python: generate absolute imports</dd> 
<dt><b>--rc-prefix</b></dt> 
<dd>Python: Generate &quot;rc_file&quot; instead of &quot;file_rc&quot; import</dd> 
<dt><b>--star-imports</b></dt> 
<dd>Python: Use * imports</dd> 
<dt><b>--python-paths</b> &lt;pathlist&gt;</dt> 
<dd>Python paths for <b>--absolute-imports</b>.</dd>
</dl> <h3>Arguments:</h3>
<dl> 
<dt>[uifile]</dt> 
<dd>Input file (*.ui), otherwise stdin.</dd>
</dl>
