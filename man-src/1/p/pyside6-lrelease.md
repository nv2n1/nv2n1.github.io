---
title: "pyside6-lrelease(1)"
name: "pyside6-lrelease"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pyside6-lrelease/"
description: "pyside6-lrelease – lrelease"
---

<p>pyside6-lrelease – lrelease</p> <h2>DESCRIPTION</h2> <h3>Usage:</h3>
<dl> 
 
<dd>lrelease [options] <b>-project</b> project-file lrelease [options] ts-files [-qm qm-file]</dd>
</dl>
<p>lrelease is part of Qt's Linguist tool chain. It can be used as a stand-alone tool to convert XML-based translations files in the TS format into the 'compiled' QM format used by QTranslator objects.</p>
<p>Passing .pro files to lrelease is deprecated. Please use the lrelease-pro tool instead, or use qmake's lrelease.prf feature.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-help</b></dt> 
<dd>Display this information and exit</dd>
</dl>
<p><b>-idbased</b></p>
<dl> 
 
<dd>Deprecated. The flag is not required anymore and will be removed in a future version. It was used to enable ID based translation.</dd>
</dl>
<p><b>-compress</b></p>
<dl> 
 
<dd>Compress the QM files</dd>
</dl>
<p><b>-nounfinished</b></p>
<dl> 
 
<dd>Do not include unfinished translations</dd>
</dl>
<p><b>-fail-on-unfinished</b></p>
<dl> 
 
<dd>Generate an error if unfinished translations are found</dd>
</dl>
<p><b>-fail-on-invalid</b></p>
<dl> 
 
<dd>Fail if translations failing the following checks are found:</dd> 
 
<dd>validity check of accelerators validity check of surrounding whitespaces validity check of ending punctuation validity check of place markers</dd> 
 
<dd>To get more details refer to Qt Linguist help</dd>
</dl>
<p><b>-removeidentical</b></p>
<dl> 
 
<dd>If the translated text is the same as the source text, do not include the message</dd>
</dl>
<p><b>-markuntranslated</b> &lt;prefix&gt;</p>
<dl> 
 
<dd>If a message has no real translation, use the source text prefixed with the given string instead</dd>
</dl>
<p><b>-project</b> &lt;filename&gt;</p>
<dl> 
 
<dd>Name of a file containing the project's description in JSON format. Such a file may be generated from a .pro file using lupdate-pro <b>-dump-json</b>.</dd>
</dl>
<p><b>-silent</b></p>
<dl> 
 
<dd>Do not explain what is being done</dd>
</dl>
<p><b>-verbose</b></p>
<dl> 
 
<dd>Explain what is being done (default)</dd>
</dl>
<p><b>-version</b></p>
<dl> 
 
<dd>Display the version of lrelease and exit</dd>
</dl>
