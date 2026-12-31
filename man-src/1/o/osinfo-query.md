---

title: "osinfo-query(1)"
name: "osinfo-query"
section: "1"
letter: "o"
url: "/docs/linux/man/1-osinfo-query/"
description: "osinfo-query – Query information in the database"
---

<p>osinfo-query – Query information in the database</p> <h2>SYNOPSIS</h2>
<pre><code>osinfo-query [OPTIONS...] TYPE [CONDITION-1 [CONDITION-2 ...]]</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;osinfo-query&quot; command allows extraction of information from the database. <b>TYPE</b> can be one of &quot;os&quot;, &quot;platform&quot;, &quot;device&quot;, or &quot;deployment&quot;. With no conditions specified, all entities of the given type will be listed.</p>

<pre>  # List all operating systems
  $ osinfo-query os
   Short ID             | Name       ...
  ----------------------+-----------
   centos-6.0           | CentOS 6.0 ...
   centos-6.1           | CentOS 6.1 ...
   ...
</pre>
<p>Conditions allow filtering based on specific properties of an entity. For example, to filter only distros from the Fedora Project, use</p>

<pre>  # List all operating systems
  $ osinfo-query os vendor=&quot;Fedora Project&quot;
   Short ID             | Name          ...
  ----------------------+--------------
   fedora1              | Fedora Core 1 ...
   fedora2              | Fedora Core 2 ...
   ...
</pre>
<p>The set of fields which are printed can be controlled using the <b>--fields</b> command line argument:</p>

<pre>  # List all operating systems
  $ osinfo-query --fields=short-id,version os vendor=&quot;Fedora Project&quot;
   Short ID             | Version
  ----------------------+----------
   fedora1              | 1
   fedora2              | 2
   ...
</pre> <h2>OPTIONS</h2>
<dl> 
<dt><b>-s PROPERTY</b>, <b>--sort-key PROPERTY</b></dt> 
<dd>Set the data sorting key. Defaults sorting the first column</dd> 
<dt><b>-f PROPERTY1,PROPERTY2,...</b>, <b>--fields PROPERTY1,PROPERTY2,...</b></dt> 
<dd>Set the visibility of properties in output</dd>
</dl> <h2>PROPERTY NAMES</h2> <h3>OS</h3>
<p>Valid property names for the &quot;os&quot; type are:</p>
<dl> 
<dt><b>short-id</b></dt> 
<dd>The short OS identifier</dd> 
<dt><b>name</b></dt> 
<dd>The long OS name</dd> 
<dt><b>version</b></dt> 
<dd>The OS version string</dd> 
<dt><b>family</b></dt> 
<dd>The OS kernel family</dd> 
<dt><b>vendor</b></dt> 
<dd>The OS vendor</dd> 
<dt><b>release-date</b></dt> 
<dd>The OS release date</dd> 
<dt><b>eol-date</b></dt> 
<dd>The OS end-of-life date</dd> 
<dt><b>codename</b></dt> 
<dd>The OS code name</dd> 
<dt><b>id</b></dt> 
<dd>The OS identifier</dd>
</dl> <h3>PLATFORM</h3>
<p>Valid property names for the &quot;platform&quot; type are:</p>
<dl> 
<dt><b>short-id</b></dt> 
<dd>The short platform identifier</dd> 
<dt><b>name</b></dt> 
<dd>The long platform name</dd> 
<dt><b>version</b></dt> 
<dd>The platform version string</dd> 
<dt><b>vendor</b></dt> 
<dd>The platform vendor</dd> 
<dt><b>release-date</b></dt> 
<dd>The platform release date</dd> 
<dt><b>eol-date</b></dt> 
<dd>The platform end-of-life date</dd> 
<dt><b>codename</b></dt> 
<dd>The platform code name</dd> 
<dt><b>id</b></dt> 
<dd>The platform identifier</dd>
</dl> <h3>DEVICE</h3>
<p>Valid property names for the &quot;device&quot; type are:</p>
<dl> 
<dt><b>name</b></dt> 
<dd>The device name</dd> 
<dt><b>product</b></dt> 
<dd>The device product name</dd> 
<dt><b>product-id</b></dt> 
<dd>The device product ID string</dd> 
<dt><b>vendor</b></dt> 
<dd>The device vendor name</dd> 
<dt><b>vendor-id</b></dt> 
<dd>The device vendor ID string</dd> 
<dt><b>class</b></dt> 
<dd>The device type class</dd> 
<dt><b>bus</b></dt> 
<dd>The device bus type</dd> 
<dt><b>id</b></dt> 
<dd>The device identifier</dd>
</dl> <h3>DEPLOYMENT</h3>
<p>Valid property names for the &quot;deployment&quot; type are:</p>
<dl> 
<dt><b>id</b></dt> 
<dd>The deployment identifier</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The exit status will be 0 if matching entries were found, or 1 if not matches were found</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-osinfo-db-validate/">osinfo-db-validate</a></b>(1), <b><a href="/docs/linux/man/1-osinfo-detect/">osinfo-detect</a></b>(1)</p> <h2>AUTHORS</h2>
<p>Daniel P. Berrange &lt;berrange@redhat.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2012, 2014 Red Hat, Inc.</p> <h2>LICENSE</h2>
<p>&quot;osinfo-query&quot; is distributed under the termsof the GNU LGPL v2+ license. This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE</p>
