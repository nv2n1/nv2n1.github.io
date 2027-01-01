---
title: "Publican::CreateBrand(3)"
name: "publican-createbrand"
section: "3"
letter: "p"
url: "/docs/linux/man/3-publican-createbrand/"
description: "Publican::CreateBrand – A module for generating new brand boilerplate."
---

<p>Publican::CreateBrand – A module for generating new brand boilerplate.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Publican::CreateBrand;
    my $creator = Publican::CreateBrand-&gt;new({name =&gt; 'foo'});
    $creator-&gt;create();</code></pre><h2>DESCRIPTION</h2>
<pre>    Creates a new Brand for use with the publican package
</pre> <h2>INTERFACE</h2> <h3>new</h3>
<p>Create a Publican object set.</p>
<p><i>Parameters:</i></p>

<pre>   name              Brand Name        (Required)
</pre> <h3>create</h3>
<p>Create all the required files.</p> <h3>xml_files</h3>
<p>Create XML files.</p> <h3>conf_files</h3>
<p>Create configuration files.</p> <h3>images</h3>
<p>Create images dir and all the default images in svg and png format.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>&quot;unknown args %s&quot;</dt> 
<dd>All subs with named parameters will return this error when unexpected named arguments are provided.</dd> 
<dt>&quot;%s is a required parameter&quot;</dt> 
<dd>Any sub with a mandatory parameter will return this error if the parameter is undef.</dd> 
<dt>&quot;&quot;Can't create brand, directory %s exists!&quot;</dt> 
<dd>When creating a Brand a directory is created with the same name as the brand. If a directory with that name is in the current directory the creation will fail.</dd> 
<dt>&quot;Invalid language supplied: %s&quot;</dt> 
<dd>The language supplied is not a valid language.</dd> 
<dt>&quot;Can't create directory: %s&quot;</dt> 
 
<dt>&quot;Could not open %s for output!&quot;</dt> 
 
<dt>&quot;Can't write file&quot;</dt> 
 
<dt>&quot;Can't open SVG file %s&quot;</dt> 

</dl> <h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>Publican::CreateBrand requires no configuration files or environment variables.</p> <h2>DEPENDENCIES</h2>
<p>Carp version Config::Simple File::Path File::pushd DateTime Publican Term::ANSIColor</p> <h2>INCOMPATIBILITIES</h2>
<p>None reported.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>None reported.</p>
<p>Please report any bugs or feature requests to &quot;publican-list@redhat.com&quot;, or through the web interface at &lt;https://bugzilla.redhat.com/bugzilla/enter_bug.cgi?product=Publican&amp;amp;component=publican&gt;.</p> <h2>AUTHOR</h2>
<p>Jeff Fearn &quot;&lt;jfearn@redhat.com&gt;&quot;</p>
