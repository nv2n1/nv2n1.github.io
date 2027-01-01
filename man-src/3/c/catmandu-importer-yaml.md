---
title: "Catmandu::Importer::YAML(3)"
name: "catmandu-importer-yaml"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-importer-yaml/"
description: "Catmandu::Importer::YAML – Package that imports YAML data"
---

<p>Catmandu::Importer::YAML – Package that imports YAML data</p> <h2>SYNOPSIS</h2>
<pre><code>    # From the command line
    $ catmandu convert YAML to JSON &lt; data.yaml
    # In a Perl script
    use Catmandu;
    my $importer = Catmandu-&gt;importer('YAML',file =&gt; "/foo/bar.yaml");
    my $n = $importer-&gt;each(sub {
        my $hashref = $_[0];
        # ...
    });
    The YAML input file needs to be separated into records:
    ---
    - recordno: 1
    - name: Alpha
    ---
    - recordno: 2
    - name: Beta
    ...
    where '---' is the record separator and '...' the EOF indicator.</code></pre><h2>CONFIGURATION</h2>
<dl> 
<dt>file</dt> 
<dd>Read input from a local file given by its path. Alternatively a scalar reference can be passed to read from a string.</dd> 
<dt>fh</dt> 
<dd>Read input from an IO::Handle. If not specified, Catmandu::Util::io is used to create the input stream from the &quot;file&quot; argument or by using STDIN.</dd> 
<dt>encoding</dt> 
<dd>Binmode of the input stream &quot;fh&quot;. Set to &quot;:utf8&quot; by default.</dd> 
<dt>fix</dt> 
<dd>An ARRAY of one or more fixes or file scripts to be applied to imported items.</dd>
</dl> <h2>METHODS</h2>
<p>Every Catmandu::Importer is a Catmandu::Iterable all its methods are inherited. The Catmandu::Importer::YAML methods are not idempotent: YAML feeds can only be read once.</p> <h2>SEE ALSO</h2>
<p>Catmandu::Exporter::YAML</p>
