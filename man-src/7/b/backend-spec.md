---
title: "backend-spec(7)"
name: "backend-spec"
section: "7"
letter: "b"
url: "/docs/linux/man/7-backend-spec/"
description: "backend-spec – interface between jw and its backends"
---

<p>backend-spec – interface between jw and its backends</p> <h2>DESCRIPTION</h2>
<p><b><a href="/docs/linux/man/1-jw/">jw</a></b>(1) calls backends like <i>backends/html</i> to do the &quot;real&quot; conversion work. The backend gets all necessary data delivered via environment variables ready to use.</p>
<p>This documentation describes those environment variables.</p>
<p>The backend is run in the directory where the output files are to be created. It should return 0 if there weren't any problem, and return a positive value otherwise.</p> <h2>VARIABLES</h2>
<dl> 
<dt><b> SGML_FILE_NAME </b></dt> 
<dd>The bare name of the source file</dd> 
<dt><b> SGML_FILE </b></dt> 
<dd>The full name and path of the source file</dd> 
<dt><b> SGML_JADE </b></dt> 
<dd>The name of the parser (usually <b>Jade</b> or <b>OpenJade</b>)</dd> 
<dt><b> SGML_ARGUMENTS </b></dt> 
<dd>The full argument-string for <b>Jade</b> or <b>OpenJade</b></dd> 
<dt><b> SGML_CATALOG_FILES </b></dt> 
<dd>The list of catalog files needed by <b>Jade</b> or <b>OpenJade</b></dd> 
<dt><b> SGML_STYLESHEET </b></dt> 
<dd>The style sheet to use</dd> 
<dt><b> SGML_BASE_DIR </b></dt> 
<dd>The base directory of the SGML system (default is <i>/usr/share/sgml</i>)</dd>
</dl>  <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-frontend-spec/">frontend-spec</a></b>(7)</p> <h2>AUTHORS</h2>
<p>Jochem Huhmann &lt;joh@revier.com&gt;</p>
