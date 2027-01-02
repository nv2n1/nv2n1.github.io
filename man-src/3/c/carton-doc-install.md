---
title: "Carton::Doc::Install(3)"
name: "carton-doc-install"
section: "3"
letter: "c"
url: "/docs/linux/man/3-carton-doc-install/"
description: "Carton::Doc::Install – Install the dependencies"
---

<p>Carton::Doc::Install – Install the dependencies</p> <h2>SYNOPSIS</h2>
<pre><code>  carton install [--deployment] [--cached] [--path=PATH] [--without develop]</code></pre><h2>DESCRIPTION</h2>
<p>Install the dependencies for your application. This command has two modes and the behavior is slightly different.</p> <h3>DEVELOPMENT MODE</h3>
<dl> 
<dt>carton install</dt> 
<dd>If you run &quot;carton install&quot; without any arguments and if <i>cpanfile</i> exists, carton will scan dependencies from <i>cpanfile</i> and install the modules.</dd>
</dl>
<p>If you run &quot;carton install&quot; for the first time (i.e. <i>cpanfile.snapshot</i> does not exist), carton will fetch all the modules specified, resolve dependencies and install all required modules from CPAN.</p>
<p>If <i>cpanfile.snapshot</i> file does exist, carton will still try to install modules specified or updated in <i>cpanfile</i>, but uses <i>cpanfile.snapshot</i> for the dependency resolution, and then cascades to CPAN.</p>
<p>carton will analyze all the dependencies and their version information, and it is saved into <i>cpanfile.snapshot</i> file. It is important to add <i>cpanfile.snapshot</i> file into a version controlled repository and commit the changes as you update your dependencies.</p> <h3>DEPLOYMENT MODE</h3>
<p>If you specify the &quot;--deployment&quot; command line option or the <i>cpanfile.snapshot</i> exists, carton will only use the dependencies specified in the <i>cpanfile.snapshot</i> instead of resolving dependencies.</p> <h2>OPTIONS</h2>
<dl> 
<dt>--deployment</dt> 
<dd>Force the deployment mode. See &quot;DEPLOYMENT MODE&quot; above.</dd> 
<dt>--cached</dt> 
<dd>Locate distribution tarballs in &quot;vendor/cache&quot; rather than fetching them from CPAN mirrors. This requires you to run &quot;carton bundle&quot; prior to the deployment and commit or sync the content of &quot;vendor&quot; directory to the other host you run &quot;carton install&quot; on.</dd> 
<dt>--cpanfile</dt> 
<dd>Specify the alternate path for cpanfile. By default, &quot;carton install&quot; will look for the file &quot;cpanfile&quot; in the current directory, then upwards till the root directory, in case the command runs from a sub directory. <p>Carton assumes the directory where your cpanfile (or altenate path) exists as a project root directory, and will look for the snapshot file as well as install directory (&quot;local&quot;) and &quot;vendor/cache&quot; relative to it.</p> </dd> 
<dt>--path</dt> 
<dd>Specify the path to install modules to. Defaults to <i>local</i> in the directory relative to where &quot;cpanfile&quot; is. <p><b>NOTE</b>: this option, as of version 1.0, is not preserved across multiple runs of &quot;carton install&quot; or other commands such as &quot;carton list&quot; or &quot;carton exec&quot;. You can choose to set the path in &quot;PERL_CARTON_PATH&quot; environment variable to persist it across commands.</p> </dd> 
<dt>--without</dt> 
<dd>By default, &quot;carton install&quot; will install all the phases for dependencies, including &quot;develop&quot;. You can specify phases or features to exclude, in the comma separated list.  <pre>  carton install --deployment --without develop
    </pre> <p><b>NOTE</b>: &quot;--without&quot; for the initial installation (without cpanfile.snapshot) is not supported at this moment.</p> </dd>
</dl>
