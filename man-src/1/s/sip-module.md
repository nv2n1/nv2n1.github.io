---
title: "sip-module(1)"
name: "sip-module"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sip-module/"
description: "sip-module – generate a sip extension module"
---

<p>sip-module – generate a sip extension module</p> <h2>SYNOPSIS</h2>
<pre><code>sip-module [options] name</code></pre><p>name is the fully qualified name of the sip module (i.e. including the package name).</p><h2>DESCRIPTION</h2>
<p><b>sip-module</b> builds one of more of the elements of the <b>sip</b> module for a set of package projects.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Display a help message.</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Display the SIP version number.</dd> 
<dt><b>--abi-version MAJOR[.MINOR]</b></dt> 
<dd>The major version number of the ABI implemented by the <b>sip</b> module is <b>MAJOR</b>. If a minor version number is also specified it is interpreted as a minimum minor version rather than the exact minor version to be used. By default the very latest version is used.</dd> 
<dt><b>--option NAME</b></dt> 
<dd>The <b>sip</b> module will be built using the <b>NAME</b> configuration option. See the <b>%SipModuleConfiguration</b> directive for a list of possible options and their meanings. This option may be specified multiple times.</dd> 
<dt><b>--project NAME</b></dt> 
<dd>The name of the project as it would appear on PyPI is <b>NAME</b>. By default the name is derived from the fully qualified name of the <b>sip</b> module.</dd> 
<dt><b>--sdist</b></dt> 
<dd>Create an sdist which can then be installed by <b>pip</b> or uploaded to PyPI. <p><b>pip</b> can also be used to create a wheel from the sdist. However, for Linux wheels, <b>auditwheel</b> must be run for the wheel before it can be uploaded to PyPI.</p> </dd> 
<dt><b>--setup-cfg FILE</b></dt> 
<dd><b>FILE</b> is copied to the sdist as <b>setup.cfg</b> instead of the default version. This allows the sdist to be customised. A number of macros may be specified in the <b>setup.cfg</b> file: <b>@SIP_MODULE_FQ_NAME@</b> is replaced by the fully qualified name of the <b>sip</b> module. <p><b>@SIP_MODULE_PACKAGE_NAME@</b> is replaced by the module's project top-level package name.</p> <p><b>@SIP_MODULE_PROJECT_NAME@</b> is replaced by the module's project name as it would appear on PyPI.</p> <p><b>@SIP_MODULE_VERSION@</b> is replaced by the version number of the module.</p> </dd> 
<dt><b>--sip-h</b></dt> 
<dd>Create a <b>sip.h</b> header file that defines the C ABI implemented by the <b>sip</b> module.</dd> 
<dt><b>--sip-rst</b></dt> 
<dd>Create a <b>sip.rst</b> file that documents the Python API implemented by the <b>sip</b> module.</dd> 
<dt><b>--target-dir DIR</b></dt> 
<dd>Each of the module's elements will be created in <b>DIR</b>.</dd>
</dl>
