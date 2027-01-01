---
title: "lrelease(1)"
name: "lrelease"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lrelease/"
description: "lrelease – generate Qt message files from Qt Linguist translation files"
---

<p>lrelease – generate Qt message files from Qt Linguist translation files</p> <h2>SYNOPSIS</h2>
<pre><code>lrelease [ options ] project-file
lrelease [ options ] ts-files [ -qm qm-file ]</code></pre><h2>DESCRIPTION</h2>
<p>This page documents the <b>Qt Linguist Release</b> tool for the Qt GUI toolkit. <b>Lrelease</b> reads a qmake/tmake project file (.pro file) and converts the translation files (TS files) specified in it into Qt message files (QM files) used by the application to translate.</p>
<p>The QM file format is a compact binary format that provides extremely fast lookups for translations and that is used by Qt.</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>-help</i></dt> 
<dd>Display the usage and exit.</dd> 
<dt><i>-compress</i></dt> 
<dd>Compress the QM files.</dd> 
<dt><i>-nounfinished</i></dt> 
<dd>Do not include unfinished translations.</dd> 
<dt><i>-removeidentical</i></dt> 
<dd>If the translated text is the same as the source text, do not include the message.</dd> 
<dt><i>-silent</i></dt> 
<dd>Do not explain what is being done.</dd> 
<dt><i>-version</i></dt> 
<dd>Display the version of <b>lrelease</b> and exit.</dd>
</dl> <h2>USAGE</h2>
<p>Here is an example .pro file that can be given to <b>lrelease:</b></p>

<pre>HEADERS         = funnydialog.h \
                  wackywidget.h
SOURCES         = funnydialog.cpp \
                  main.cpp \
                  wackywidget.cpp
FORMS           = fancybox.ui
TRANSLATIONS    = gnomovision_dk.ts \
                  gnomovision_fi.ts \
                  gnomovision_no.ts \
                  gnomovision_se.ts</pre><p>When running <b>lrelease</b> on this project file, the Qt message files gnomovision_dk.qm, gnomovision_fi.qm, gnomovision_no.qm and gnomovision_se.qm will be generated from gnomovision_dk.ts, gnomovision_fi.ts, gnomovision_no.ts and gnomovision_se.ts, respectively.</p>
<p><b>Lrelease</b> can also be invoked with a list of TS files to convert:</p>

<pre>lrelease gnomovision_*.ts</pre><h2>SEE ALSO</h2>
<p><b>lupdate</b>(1) and <b>http://doc.qt.io/qt-5/qtwidgets-tools-i18n-example.html</b></p>
