---
title: "Lintian::Reporting::ResourceManager(3)"
name: "lintian-reporting-resourcemanager"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lintian-reporting-resourcemanager/"
description: "Lintian::Reporting::ResourceManager – A simple resource manager for html_reports"
---

<p>Lintian::Reporting::ResourceManager -- A simple resource manager for html_reports</p> <h2>SYNOPSIS</h2>
<pre><code> use Lintian::Reporting::ResourceManager;
 
 my $resMan = Lintian::Reporting::ResourceManager-&gt;new(
    'html_dir' =&gt; 'path/to/HTML-root',
 );
 # Copy the resource
 $resMan-&gt;install_resource('path/to/my-image.png', { install_method =&gt; 'copy'} );
 # Move the resource
 $resMan-&gt;install_resource('path/to/generated-styles.css');
 print encode_utf8('Image: ' . $resMan-&gt;resource_url('my-image.png'), "\n");
 print encode_utf8('CSS: ' . $resMan-&gt;resource_url('generated-styles.css'), "\n");</code></pre><h2>DESCRIPTION</h2>
<p>A simple resource manager for Lintian's reporting tool, <b>html_reports</b>.</p> <h2>CLASS METHODS</h2>
<dl> 
<dt>new(TYPE, OPTS)</dt> 
<dd>Instantiates a new resource manager. <p>OPTS is a key-value list, which must contain the key &quot;html_dir&quot; set to the root of the HTML path. It is beneath this path that all resources will be installed</p> </dd>
</dl> <h2>INSTANCE METHODS</h2>
<dl> 
<dt>install_resource(RESOURCE[, OPT])</dt> 
<dd>Installs RESOURCE into the html root. The resource may be renamed (based on content etc.). <p>Note that the basename of RESOURCE must be unique between all resources installed. See &quot;resource_url(RESOURCE_NAME)&quot;.</p> <p>If OPT is given, it must be a hashref with 0 or more of the following keys (and values).</p> </dd>
</dl> <dl> 
<dt>install_method</dt> 
<dd>Can be &quot;copy&quot; or &quot;move&quot; (default). If set to &quot;move&quot;, the original file will be renamed into its new location. Otherwise, a copy is done and the original file is left in place.</dd> 
<dt>source_file</dt> 
<dd>By default, the path denoted by RESOURCE is both the resource name and the source file. This option can be used to install a given file as RESOURCE regardless of the basename of the source file. <p>If this is passed, RESOURCE must be a basename (i.e. without any slashes).</p> </dd>
</dl> 
<dl> 
<dt>resource_url(RESOURCE_NAME)</dt> 
<dd>Returns the path (relative to the HTML root) to a resource installed via &quot;install_resource(RESOURCE)&quot;, where RESOURCE_NAME is the basename of the path given to install_resource.</dd> 
<dt>resource_integrity_value(RESOURCE_NAME)</dt> 
<dd>Return a string that is valid in the &quot;integrity&quot; field of a &quot;&lt;link&gt;&quot; HTML tag. (See https://www.w3.org/TR/SRI/)</dd>
</dl> <h2>AUTHOR</h2>
<p>Originally written by Niels Thykier &lt;niels@thykier.net&gt; for Lintian.</p>
