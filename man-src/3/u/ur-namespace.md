---
title: "UR::Namespace(3)"
name: "ur-namespace"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ur-namespace/"
description: "UR::Namespace – Manage collections of packages and classes"
---

<p>UR::Namespace – Manage collections of packages and classes</p> <h2>SYNOPSIS</h2>
<p>In a file called MyApp.pm:</p><pre><code>  use UR;
  UR::Object::Type-&gt;define(
      class_name =&gt; 'MyApp',
      is =&gt; 'UR::Namespace',
  );</code></pre><p>Other programs, as well as modules in the MyApp subdirectory can now put</p><pre><code>  use MyApp;</code></pre><p>in their code, and they will have access to all the classes and data under the MyApp tree.</p><h2>DESCRIPTION</h2>
<p>A UR namespace is the top-level object that represents your data's class structure in the most general way. After use-ing a namespace module, the program gets access to the module autoloader, which will automatically use modules on your behalf if you attempt to interact with their packages in a UR-y way, such as calling <b>get()</b>.</p>
<p>Most programs will not interact with the Namespace, except to &quot;use&quot; its package.</p> <h2>Methods</h2>
<dl> 
<dt>get_material_classes</dt> 
<dd> <pre>  my @class_metas = $namespace-&gt;get_material_classes();
    </pre> <p>Return a list of UR::Object::Type class metadata object that exist in the given Namespace. Note that this uses File::Find to find &quot;*.pm&quot; files under the Namespace directory and calls &quot;UR::Object::Type-&gt;get($name)&quot; for each package name to get the autoloader to use the package. It's likely to be pretty slow.</p> </dd> 
<dt>get_material_class_names</dt> 
<dd> <pre>  my @class_names = $namespace-&gt;get_material_class_names()
    </pre> <p>Return just the names of the classes produced by &quot;get_material_classes&quot;.</p> </dd> 
<dt>get_data_sources</dt> 
<dd> <pre>  my @data_sources = $namespace-&gt;get_data_sources()
    </pre> <p>Return the data source objects it finds defined under the DataSource subdirectory of the namespace.</p> </dd> 
<dt>get_base_directory_name</dt> 
<dd> <pre>  my $path = $namespace-&gt;get_base_directory_name()
    </pre> <p>Returns the directory path where the Namespace module was loaded from.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>UR::Object::Type, UR::DataSource, UR::Context</p>
