---
title: "pyside6-lupdate(1)"
name: "pyside6-lupdate"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pyside6-lupdate/"
description: "pyside6-lupdate – lupdate"
---

<p>pyside6-lupdate – lupdate</p> <h2>DESCRIPTION</h2> <h3>Usage:</h3>
<dl> 
 
<dd>lupdate [options] [project-file]... lupdate [options] [source-file|path|@lst-file]... <b>-ts</b> ts-files|@lst-file</dd>
</dl>
<p>lupdate is part of Qt's Linguist tool chain. It extracts translatable messages from Qt UI files, C++, Java and JavaScript/QtScript source code. Extracted messages are stored in textual translation source files (typically Qt TS XML). New and modified messages can be merged into existing TS files.</p>
<p>Passing .pro files to lupdate is deprecated. Please use the lupdate-pro tool instead.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-help</b></dt> 
<dd>Display this information and exit.</dd>
</dl>
<p><b>-no-obsolete</b></p>
<dl> 
 
<dd>Drop all obsolete and vanished strings.</dd>
</dl>
<p><b>-extensions</b> &lt;ext&gt;[,&lt;ext&gt;]...</p>
<dl> 
 
<dd>Process files with the given extensions only. The extension list must be separated with commas, not with whitespace. Default: 'java,jui,ui,c,c++,cc,cpp,cxx,ch,h,h++,hh,hpp,hxx,js,mjs,qs,qml,qrc'.</dd>
</dl>
<p><b>-pluralonly</b></p>
<dl> 
 
<dd>Only include plural form messages.</dd>
</dl>
<p><b>-silent</b></p>
<dl> 
 
<dd>Do not explain what is being done.</dd>
</dl>
<p><b>-no-sort</b></p>
<dl> 
 
<dd>Do not sort contexts in TS files.</dd>
</dl>
<p><b>-sort-messages</b></p>
<dl> 
 
<dd>Sort messages in a context alphabetically in TS files.</dd>
</dl>
<p><b>-no-recursive</b></p>
<dl> 
 
<dd>Do not recursively scan directories.</dd>
</dl>
<p><b>-recursive</b></p>
<dl> 
 
<dd>Recursively scan directories (default).</dd>
</dl>
<p><b>-warnings-are-errors</b></p>
<dl> 
 
<dd>Treat warnings as errors.</dd>
</dl>
<p><b>-I</b> &lt;includepath&gt; or <b>-I</b>&lt;includepath&gt;</p>
<dl> 
 
<dd>Additional location to look for include files. May be specified multiple times.</dd>
</dl>
<p><b>-locations</b> {absolute|relative|none}</p>
<dl> 
 
<dd>Specify/override how source code references are saved in TS files. absolute: Source file path is relative to target file. Absolute line</dd> 
 
<dd>number is stored.</dd>
</dl>
<dl> 
<dt>relative: Source file path is relative to target file. Line number is</dt> 
<dd>relative to other entries in the same source file.</dd>
<dd>none: no information about source location is stored. Guessed from existing TS files if not specified. Default is absolute for new files.</dd></dl>
<p><b>-no-ui-lines</b></p>
<dl> 
 
<dd>Do not record line numbers in references to UI files.</dd>
</dl>
<p><b>-disable-heuristic</b> {sametext|similartext}</p>
<dl> 
 
<dd>Disable the named merge heuristic. Can be specified multiple times.</dd>
</dl>
<p><b>-project</b> &lt;filename&gt;</p>
<dl> 
 
<dd>Name of a file containing the project's description in JSON format. Such a file may be generated from a .pro file using lupdate-pro <b>-dump-json</b>.</dd>
</dl>
<p><b>-pro</b> &lt;filename&gt;</p>
<dl> 
 
<dd>Name of a .pro file. Useful for files with .pro file syntax but different file suffix. Projects are recursed into and merged. This option is deprecated. Use the lupdate-pro tool instead.</dd>
</dl>
<p><b>-pro-out</b> &lt;directory&gt;</p>
<dl> 
 
<dd>Virtual output directory for processing subsequent .pro files.</dd>
</dl>
<p><b>-pro-debug</b></p>
<dl> 
 
<dd>Trace processing .pro files. Specify twice for more verbosity.</dd>
</dl>
<p><b>-source-language</b> &lt;language&gt;[_&lt;region&gt;]</p>
<dl> 
 
<dd>Specify the language of the source strings for new files. Defaults to POSIX if not specified.</dd>
</dl>
<p><b>-target-language</b> &lt;language&gt;[_&lt;region&gt;]</p>
<dl> 
 
<dd>Specify the language of the translations for new files. Guessed from the file name if not specified.</dd>
</dl>
<p><b>-tr-function-alias</b> &lt;function&gt;{+=,=}&lt;alias&gt;[,&lt;function&gt;{+=,=}&lt;alias&gt;]...</p>
<dl> 
 
<dd>With +=, recognize &lt;alias&gt; as an alternative spelling of &lt;function&gt;. With =, recognize &lt;alias&gt; as the only spelling of &lt;function&gt;. Available &lt;function&gt;s (with their currently defined aliases) are:</dd> 
 
<dd>Q_DECLARE_TR_FUNCTIONS (=Q_DECLARE_TR_FUNCTIONS) QT_TR_N_NOOP (=QT_TR_N_NOOP) QT_TRID_N_NOOP (=QT_TRID_N_NOOP) QT_TRANSLATE_N_NOOP (=QT_TRANSLATE_N_NOOP) QT_TRANSLATE_N_NOOP3 (=QT_TRANSLATE_N_NOOP3) QT_TR_NOOP (=QT_TR_NOOP) QT_TRID_NOOP (=QT_TRID_NOOP) QT_TRANSLATE_NOOP (=QT_TRANSLATE_NOOP) QT_TRANSLATE_NOOP3 (=QT_TRANSLATE_NOOP3) QT_TR_NOOP_UTF8 (=QT_TR_NOOP_UTF8) QT_TRANSLATE_NOOP_UTF8 (=QT_TRANSLATE_NOOP_UTF8) QT_TRANSLATE_NOOP3_UTF8 (=QT_TRANSLATE_NOOP3_UTF8) findMessage (=findMessage) qtTrId (=qtTrId) tr (=tr) trUtf8 (=trUtf8) translate (=translate) qsTr (=qsTr) qsTrId (=qsTrId) qsTranslate (=qsTranslate)</dd>
</dl>
<p><b>-ts</b> &lt;ts-file&gt;...</p>
<dl> 
 
<dd>Specify the output file(s). This will override the TRANSLATIONS.</dd>
</dl>
<p><b>-version</b></p>
<dl> 
 
<dd>Display the version of lupdate and exit.</dd> 
 
<dd>@lst-file</dd> 
 
<dd>Read additional file names (one per line) or includepaths (one per line, and prefixed with <b>-I</b>) from lst-file.</dd>
</dl>
