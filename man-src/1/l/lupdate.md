---
title: "lupdate(1)"
name: "lupdate"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lupdate/"
description: "lupdate – update Qt Linguist translation files"
---

<p>lupdate – update Qt Linguist translation files</p> <h2>SYNOPSIS</h2>
<pre><code>lupdate [ options ] project-file
lupdate [ options ] source-files -ts ts-files</code></pre><h2>DESCRIPTION</h2>
<p>This page documents the <b>Qt Linguist Update</b> tool for the Qt GUI toolkit. <b>Lupdate</b> reads a qmake/tmake project file (.pro file), finds the translatable strings in the specified source, header and interface files, and updates the translation files (TS files) specified in it. The translation files are given to the translator who uses <b>Qt Linguist</b> to read the files and insert the translations.</p>
<p>The TS file format is a simple human-readable XML format that can be used with version control systems if required.</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>-disable-heuristic {sametext|similartext|number}</i></dt> 
<dd>Disable the named merge heuristic. Can be specified multiple times.</dd> 
<dt><i>-extensions &lt;ext&gt;[,&lt;ext&gt;...]</i></dt> 
<dd>Process files with the given extensions only. The extension list must be separated with commas, not with whitespace. Default: 'ui,c,c++,cc,cpp,cxx,ch,h,h++,hh,hpp,hxx'.</dd> 
<dt><i>-help</i></dt> 
<dd>Display the usage and exit.</dd> 
<dt><i>-locations {absolute|relative|none}</i></dt> 
<dd>Specify/override how source code references are saved in TS files. Default is absolute.</dd> 
<dt><i>-no-obsolete</i></dt> 
<dd>Drop all obsolete strings.</dd> 
<dt><i>-no-recursive</i></dt> 
<dd>Do not recursively scan the following directories.</dd> 
<dt><i>-no-sort</i></dt> 
<dd>Do not sort contexts in TS files.</dd> 
<dt><i>-pluralonly</i></dt> 
<dd>Only include plural form messages.</dd> 
<dt><i>-pro &lt;filename&gt;</i></dt> 
<dd>Name of a .pro file. Useful for files with .pro file syntax but different file suffix</dd> 
<dt><i>-recursive</i></dt> 
<dd>Recursively scan the following directories.</dd> 
<dt><i>-silent</i></dt> 
<dd>Do not explain what is being done.</dd> 
<dt><i>-source-language &lt;language&gt;[_&lt;region&gt;]</i></dt> 
<dd>Specify/override the language of the source strings. Defaults to POSIX if not specified and the file does not name it yet.</dd> 
<dt><i>-target-language &lt;language&gt;[_&lt;region&gt;]</i></dt> 
<dd>Specify/override the language of the translation. The target language is guessed from the file name if this option is not specified and the file contents name no language yet.</dd> 
<dt><i>-tr-function-alias &lt;function&gt;{+=,=}&lt;alias&gt;[,&lt;function&gt;{+=,=}&lt;alias&gt;]...</i></dt> 
<dd>With +=, recognize &lt;alias&gt; as an alternative spelling of &lt;function&gt;. With =, recognize &lt;alias&gt;&gt; as the only spelling of &lt;function&gt;. See lupdate -h for a list of available function names.</dd> 
<dt><i>-version</i></dt> 
<dd>Display the version of <b>lupdate</b> and exit.</dd>
</dl> <h2>USAGE</h2>
<p>Here is an example .pro file that can be given to <b>lupdate:</b></p>

<pre>HEADERS         = funnydialog.h \
                  wackywidget.h
SOURCES         = funnydialog.cpp \
                  main.cpp \
                  wackywidget.cpp
FORMS           = fancybox.ui
TRANSLATIONS    = gnomovision_dk.ts \
                  gnomovision_fi.ts \
                  gnomovision_no.ts \
                  gnomovision_se.ts</pre><p>When running <b>lupdate</b> on this project file, the translatable strings in all the files listed in the HEADERS, SOURCES and FORMS entries will be put in the translation files listed in the TRANSLATIONS entry. Previous translations will be reused as far as possible, and translated strings that have vanished from the source files are marked obsolete.</p>
<p><b>lupdate</b> can also be invoked with a list of C++ source files, UI files and TS files:</p>

<pre>lupdate *.cpp *.h *.ui -ts gnomovision_dk.ts</pre><h2>SEE ALSO</h2>
<p><b>lrelease</b>(1) and <b>http://doc.qt.io/qt-5/qtwidgets-tools-i18n-example.html</b></p>
