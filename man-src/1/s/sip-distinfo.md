---
title: "sip-distinfo(1)"
name: "sip-distinfo"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sip-distinfo/"
description: "sip-distinfo – create and populate a .dist-info directory"
---

<p>sip-distinfo – create and populate a <b>.dist-info</b> directory</p> <h2>SYNOPSIS</h2>
<pre><code>sip-distinfo [options] directory</code></pre><p>directory is the full path name of the directory to create.</p><h2>DESCRIPTION</h2>
<p><b>sip-distinfo</b> creates and populates a <b>.dist-info</b> directory of an installation or a wheel. It is provided for build systems that extend the SIP build system and need to create the <b>.dist-info</b> directory from an external tool such as <b>make</b>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Display a help message.</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Display the SIP version number.</dd> 
<dt><b>--console-script ENTRY-POINT</b></dt> 
<dd>The console entry point <b>ENTRY-POINT</b> is added to the wheel. It is ignored if the <i>--wheel-tag</i> option is not specified. This option may be specified multiple times.</dd> 
<dt><b>--generator NAME</b></dt> 
<dd>If the <i>--wheel-tag</i> option is specified then <b>NAME</b> is written as part of the <b>Generator</b> in the <b>WHEEL</b> file in the <b>.dist-info</b> directory. Otherwise <b>NAME</b> is written to the <b>INSTALLER</b> file. By default <b>sipbuild</b> is written.</dd> 
<dt><b>--generator-version VERSION</b></dt> 
<dd><b>VERSION</b> is written as part of the <b>Generator</b> in the <b>WHEEL</b> file in the <b>.dist-info</b> directory. By default the SIP version number is written.</dd> 
<dt><b>--gui-script ENTRY-POINT</b></dt> 
<dd>The GUI entry point <b>ENTRY-POINT</b> is added to the wheel. It is ignored if the <i>--wheel-tag</i> option is not specified. This option may be specified multiple times.</dd> 
<dt><b>--inventory FILE</b></dt> 
<dd><b>FILE</b> contains a list of the relative names of the files, one per line, that comprise the installation or wheel contents. This option must be specified.</dd> 
<dt><b>--metadata NAME[=VALUE]</b></dt> 
<dd><b>VALUE</b> is used instead of any value specified for <b>NAME</b> in the <b>[tool.sip.metadata]</b> section of the <b>pyproject.toml</b> file.</dd> 
<dt><b>--prefix DIR</b></dt> 
<dd>This option is provided as an aid to Linux package builders. <b>DIR</b> is used to pass the commonly used values of <b>DESTDIR</b> or <b>INSTALL_ROOT</b>. If specified it should have a trailing native path separator.</dd> 
<dt><b>--project-root DIR</b></dt> 
<dd>The name of the directory containing the project's <b>pyproject.toml</b> file is <b>DIR</b>. This option must be specified.</dd> 
<dt><b>--requires-dist EXPR</b></dt> 
<dd><b>EXPR</b> is added to the list of prerequisites written to the <b>METADATA</b> file in the <b>.dist-info</b> directory. It is normally used to specify a particular version of a package project's <b>sip</b> module. This option may be specified multiple times.</dd> 
<dt><b>--sbom FILE</b></dt> 
<dd>Added in version 6.13.  <p><b>FILE</b> is copied to the <b>sboms</b> subdirectory of the <b>.dist-info</b> directory as defined in PEP 770. <b>FILE</b> may be a glob-style pattern. This option may be specified multiple times.</p> </dd> 
<dt><b>--wheel-tag TAG</b></dt> 
<dd><b>TAG</b> is written as the <b>Tag</b> in the <b>WHEEL</b> file in the <b>.dist-info</b> directory.</dd>
</dl>
