---
title: "pyside6-qmltyperegistrar(1)"
name: "pyside6-qmltyperegistrar"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pyside6-qmltyperegistrar/"
description: "pyside6-qmltyperegistrar – qmltyperegistrar"
---

<p>pyside6-qmltyperegistrar – qmltyperegistrar</p> <h2>SYNOPSIS</h2>
<pre><code>qmltyperegistrar [options] [MOC generated json file]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Displays help on commandline options.</dd> 
<dt><b>--help-all</b></dt> 
<dd>Displays help, including generic Qt options.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Displays version information.</dd> 
<dt><b>-o</b> &lt;file&gt;</dt> 
<dd>Write output to specified file.</dd> 
<dt><b>--private-includes</b></dt> 
<dd>Include headers ending in &quot;_p.h&quot; using &quot;#include &lt;private/foo_p.h&gt;&quot;rather than &quot;#include &lt;foo_p.h&gt;&quot;.</dd> 
<dt><b>--import-name</b> &lt;module name&gt;</dt> 
<dd>Name of the module to use for type and module registrations.</dd> 
<dt><b>--past-major-version</b> &lt;past major version&gt;</dt> 
<dd>Past major version to use for type and module registrations.</dd> 
<dt><b>--major-version</b> &lt;major version&gt;</dt> 
<dd>Major version to use for type and module registrations.</dd> 
<dt><b>--minor-version</b> &lt;minor version&gt;</dt> 
<dd>Minor version to use for module registration.</dd> 
<dt><b>--namespace</b> &lt;namespace&gt;</dt> 
<dd>Generate type registration functions into a C++ namespace.</dd> 
<dt><b>--generate-qmltypes</b> &lt;qmltypes file&gt;</dt> 
<dd>Generate qmltypes into specified file.</dd> 
<dt><b>--foreign-types</b> &lt;foreign types&gt;</dt> 
<dd>Comma separated list of other modules' metatypes files to consult for foreign types when generating qmltypes file.</dd> 
<dt><b>--follow-foreign-versioning</b></dt> 
<dd>If this option is set the versioning scheme of foreign base classes will be respected instead of ignored. Mostly useful for modules who want to follow Qt's versioning scheme.</dd> 
<dt><b>--jsroot</b></dt> 
<dd>Use the JavaScript root object's meta types as sole input and do not generate any C++ output. Only useful in combination with <b>--generate-qmltypes</b></dd> 
<dt><b>--extract</b></dt> 
<dd>Extract QML types from a module and use QML_FOREIGN to register them</dd>
</dl> <h3>Arguments:</h3>
<dl> 
<dt>[MOC generated json file]</dt> 
<dd>MOC generated json output.</dd>
</dl>
