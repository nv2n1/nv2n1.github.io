---
title: "Publican::CreateBook(3)"
name: "publican-createbook"
section: "3"
letter: "p"
url: "/docs/linux/man/3-publican-createbook/"
description: "Publican::CreateBook – A module for generating documentation boilerplate"
---

<p>Publican::CreateBook – A module for generating documentation boilerplate</p> <h2>SYNOPSIS</h2>
<pre><code>    use Publican::CreateBook;
    my $creator = Publican::CreateBook-&gt;new({name =&gt; 'foo'});
    $creator-&gt;create();</code></pre><h2>DESCRIPTION</h2>
<pre>    Creates a new Book, Article or Set for use with the publican package
</pre> <h2>INTERFACE</h2> <h3>new</h3>
<p>Create a Publican object set.</p>
<p><i>Parameters:</i></p>

<pre>   docname           Book Name        (Required)
   version           Product Version  (default: 0.1)
   edition           Edition          (default: 0)
   product           Product Name     (default: Documentation)
   brand             Brand            (default: common)
   xml_lang          Source Language  (default: en-US)
   type              Book|Set|Article (default: Book)
</pre> <h3>create</h3>
<p>Try embedding templates in perl to avoid licensing rubbish</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>&quot;unknown args %s&quot;</dt> 
<dd>All subs with named parameters will return this error when unexpected named arguments are provided.</dd> 
<dt>&quot;%s is a required argument&quot;</dt> 
<dd>Any sub with a mandatory parameter will return this error if the parameter is undef.</dd> 
<dt>&quot;directory %s exists&quot;</dt> 
<dd>When creating a book a directory is created named publican-&lt;book_name&gt;. If a directory with that name is in the current directory the creation will fail.</dd>
</dl> <h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>Publican::CreateBook requires no configuration files or environment variables.</p> <h2>DEPENDENCIES</h2>
<p>Carp Config::Simple XML::TreeBuilder File::Path DateTime Term::ANSIColor Publican</p> <h2>INCOMPATIBILITIES</h2>
<p>None reported.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>No bugs have been reported.</p>
<p>Please report any bugs or feature requests to &quot;publican-list@redhat.com&quot;, or through the web interface at &lt;https://bugzilla.redhat.com/bugzilla/enter_bug.cgi?product=Publican&amp;component=publican&gt;.</p> <h2>AUTHOR</h2>
<p>Jeff Fearn &quot;&lt;jfearn@redhat.com&gt;&quot;</p>
