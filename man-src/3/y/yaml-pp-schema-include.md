---
title: "YAML::PP::Schema::Include(3)"
name: "yaml-pp-schema-include"
section: "3"
letter: "y"
url: "/docs/linux/man/3-yaml-pp-schema-include/"
description: "YAML::PP::Schema::Include – Include YAML files"
---

<p>YAML::PP::Schema::Include – Include YAML files</p> <h2>SYNOPSIS</h2>
<pre><code>    # /path/to/file.yaml
    # ---
    # included: !include include/file2.yaml
    # /path/to/include/file2.yaml
    # ---
    # a: b
    my $include = YAML::PP::Schema::Include-&gt;new;
    my $yp = YAML::PP-&gt;new( schema =&gt; ['+', $include] );
    # we need the original YAML::PP object for getting the current filename
    # and for loading another file
    $include-&gt;yp($yp);
    my ($data) = $yp-&gt;load_file("/path/to/file.yaml");
    # The result will be:
    $data = {
        included =&gt; { a =&gt; 'b' }
    };</code></pre><p>Allow absolute filenames and upwards '..':</p><pre><code>    my $include = YAML::PP::Schema::Include-&gt;new(
        allow_absolute =&gt; 1, # default: 0
    );</code></pre><p>Specify paths to search for includes:</p><pre><code>    my @include_paths = ("/path/to/include/yaml/1", "/path/to/include/yaml/2");
    my $include = YAML::PP::Schema::Include-&gt;new(
        paths =&gt; \@include_paths,
    );
    my $yp = YAML::PP-&gt;new( schema =&gt; ['+', $include] );
    $include-&gt;yp($yp);
    # /path/to/include/yaml/1/file1.yaml
    # ---
    # a: b
    my $yaml = &lt;&lt;'EOM';
    - included: !include file1.yaml
    EOM
    my ($data) = $yp-&gt;load_string($yaml);</code></pre><h2>DESCRIPTION</h2>
<p>This plugin allows you to split a large YAML file into smaller ones. You can then include these files with the &quot;!include&quot; tag.</p>
<p>It will search for the specified filename relative to the currently processed filename.</p>
<p>You can also specify the paths where to search for files to include. It iterates through the paths and returns the first filename that exists.</p>
<p>By default, only relative paths are allowed. Any &quot;../&quot; in the path will be removed. You can change that behaviour by setting the option &quot;allow_absolute&quot; to true.</p>
<p>If the included file contains more than one document, only the first one will be included.</p>
<p>I will probably add a possibility to return all documents as an arrayref.</p>
<p>The included YAML file will be loaded by creating a new YAML::PP object with the schema from the existing object. This way you can recursively include files.</p>
<p>You can even reuse the same include via an alias:</p>

<pre>    ---
    invoice:
        shipping address: &amp;address !include address.yaml
        billing address: *address
</pre>
<p>Circular includes will be detected, and will be fatal.</p>
<p>It's possible to specify what to do with the included file:</p>

<pre>    my $include = YAML::PP::Schema::Include-&gt;new(
        loader =&gt; sub {
            my ($yp, $filename);
            if ($filename =~ m/\.txt$/) {
                # open file and just return text
            }
            else {
                # default behaviour
                return $yp-&gt;load_file($filename);
            }
        },
    );
</pre>
<p>For example, RAML defines an &quot;!include&quot; tag which depends on the file content. If it contains a special RAML directive, it will be loaded as YAML, otherwise the content of the file will be included as a string.</p>
<p>So with this plugin you are able to read RAML specifications.</p>
