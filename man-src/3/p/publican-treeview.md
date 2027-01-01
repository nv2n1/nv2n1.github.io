---
title: "Publican::TreeView(3)"
name: "publican-treeview"
section: "3"
letter: "p"
url: "/docs/linux/man/3-publican-treeview/"
description: "Publican::TreeView – Dumper for XInclude project structure."
---

<p>Publican::TreeView – Dumper for XInclude project structure.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Publican;
    use Publican::TreeView...</code></pre><h2>DESCRIPTION</h2>
<p>Publican::TreeView displays the xi:include structure of the entire project.</p> <h2>INTERFACE</h2> <h3>new</h3>
<p>Create a new Publican::TreeView object.</p> <h3>print_tree</h3>
<p>Print out a tree view of xi:includes</p> <h3>print_unused</h3>
<p>Print out a list of XML files that are not xi:included</p> <h3>print_unused_images</h3>
<p>Print out a list of image files that are not used.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>&quot;unknown args %s&quot;</dt> 
<dd>All subs with named parameters will return this error when unexpected named arguments are provided.</dd> 
<dt>&quot;%s is a required argument&quot;</dt> 
<dd>Any sub with a mandatory parameter will return this error if the parameter is undef.</dd> 
<dt>&quot;Can't open file %s&quot;</dt> 

</dl> <h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>Publican requires no configuration files or environment variables.</p> <h2>DEPENDENCIES</h2>
<p>Carp XML::TreeBuilder Publican File::pushd Term::ANSIColor</p> <h2>INCOMPATIBILITIES</h2>
<p>None reported.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>No bugs have been reported.</p>
<p>Please report any bugs or feature requests to &quot;publican-list@redhat.com&quot;, or through the web interface at &lt;https://bugzilla.redhat.com/bugzilla/enter_bug.cgi?product=Publican&amp;amp;component=publican&gt;.</p> <h2>AUTHOR</h2>
<p>Ryan Lerch &quot;&lt;rlerch@redhat.com&gt;&quot;</p>
