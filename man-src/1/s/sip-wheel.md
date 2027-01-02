---
title: "sip-wheel(1)"
name: "sip-wheel"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sip-wheel/"
description: "sip-wheel – build a wheel for the sip project"
---

<p>sip-wheel – build a wheel for the sip project</p> <h2>SYNOPSIS</h2>
<pre><code>sip-wheel [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>sip-wheel</b> creates a wheel (a binary distribution) than be uploaded to PyPI.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Display a help message.</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Display the SIP version number.</dd> 
<dt><b>--deprecations-are-errors</b></dt> 
<dd>The use of any deprecated feature is handled as an error rather than a warning.</dd> 
<dt><b>--quiet</b></dt> 
<dd>All progress messages are disabled.</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose progress messages are enabled.</dd> 
<dt><b>--abi-version M[.N]</b></dt> 
<dd>The version number of the ABI of the <b>sip</b> module to target is <b>M.N</b>. By default the latest major version is used. If the minor version is not specified then the latest minor version of the major version is used.</dd> 
<dt><b>--api-dir DIR</b></dt> 
<dd>A QScintilla <b>.api</b> file is created in <b>DIR</b>. This must be a name relative to the directory where the wheel will be installed.</dd> 
<dt><b>--build-dir DIR</b></dt> 
<dd><b>DIR</b> is created as a build directory in which all generated files will be created. This build directory is not removed after the build has been completed. By default a temporary build directory is created which is removed after the build has been completed.</dd> 
<dt><b>--build-tag TAG</b></dt> 
<dd><b>TAG</b> is the build tag to be used in the name of the wheel. By default the name of the wheel does not include a build tag.</dd> 
<dt><b>--concatenate N</b></dt> 
<dd>The generated code is split into <b>N</b> files. By default one file is generated for each C structure or C++ class. Specifying a low value of <b>N</b> can significantly speed up the build of large projects.</dd> 
<dt><b>--disable NAME</b></dt> 
<dd>The <b>NAME</b> bindings are disabled and will not be built. This option may be specified multiple times. It is only available if the project contains multiple sets of bindings.</dd> 
<dt><b>--disabled-feature TAG</b></dt> 
<dd>The <b>TAG</b> feature tag is disabled. This option may be specified multiple times.</dd> 
<dt><b>--enable NAME</b></dt> 
<dd>The <b>NAME</b> bindings are enabled and will be built. Any associated configuration tests that would normally be run to determine if the bindings should be built are suppressed. This option may be specified multiple times. It is only available if the project contains multiple sets of bindings.</dd> 
<dt><b>--no-manylinux</b></dt> 
<dd>Support for <b>manylinux</b> in the platform tag of a name of a wheel is disabled. It should only be used if support for older versions of <b>pip</b> is required.</dd> 
<dt><b>--minimum-glibc-version M.N</b></dt> 
<dd><b>M.N</b> is the minimum GLIBC version required by the project specified as the major and minor version numbers. This is used to determine the correct platform tag to use for Linux wheels. The default version of GLIBC is v2.5 which corresponds to <b>manylinux1</b>. It is ignored if the <b>--no-manylinux</b> option is specified.</dd> 
<dt><b>--name NAME</b></dt> 
<dd><b>NAME</b> is used instead of the PyPI project name in the <b>pyproject.toml</b> file in the name of the wheel file.</dd> 
<dt><b>--debug</b></dt> 
<dd>A build with debugging symbols is performed.</dd> 
<dt><b>--no-docstrings</b></dt> 
<dd>The generation of docstrings that describe the signature of all functions, methods and constructors is disabled.</dd> 
<dt><b>--pep484-pyi</b></dt> 
<dd>The generation of Python type hints stub files is enabled. These files contain a description of a module's API that is compliant with <i>PEP 484</i>.</dd> 
<dt><b>--protected-is-public</b></dt> 
<dd>SIP can generate code to provide access to protected C++ functions from Python. On non-Windows platforms this code can be avoided if the <b>protected</b> keyword is redefined as <b>public</b> during compilation. This can result in a significant reduction in the size of a generated Python module. This option enables the redefinition of <b>protected</b> and is the default on all platforms except Windows.</dd> 
<dt><b>--no-protected-is-public</b></dt> 
<dd>This option disables the redefinition of <b>protected</b> to access protected C++ functions from Python and is the default on Windows.</dd> 
<dt><b>--tracing</b></dt> 
<dd>Debugging statements that trace the execution of the bindings are automatically generated. By default the statements are not generated.</dd>
</dl>
