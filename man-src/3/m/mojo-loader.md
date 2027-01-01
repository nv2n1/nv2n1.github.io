---
title: "Mojo::Loader(3)"
name: "mojo-loader"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojo-loader/"
description: "Mojo::Loader – Load all kinds of things"
---

<p>Mojo::Loader – Load all kinds of things</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mojo::Loader qw(data_section find_modules load_class);
  # Find modules in a namespace
  for my $module (find_modules 'Some::Namespace') {
    # Load them safely
    my $e = load_class $module;
    warn qq{Loading "$module" failed: $e} and next if ref $e;
    # And extract files from the DATA section
    say data_section($module, 'some_file.txt');
  }</code></pre><h2>DESCRIPTION</h2>
<p>Mojo::Loader is a class loader and plugin framework. Aside from finding modules and loading classes, it allows multiple files to be stored in the &quot;DATA&quot; section of a class, which can then be accessed individually.</p>

<pre>  package Foo;
  1;
  __DATA__
  @@ test.txt
  This is the first file.
  @@ test2.html (base64)
  VGhpcyBpcyB0aGUgc2Vjb25kIGZpbGUu
  @@ test
  This is the
  third file.
</pre>
<p>Each file has a header starting with &quot;@@&quot;, followed by the file name and optional instructions for decoding its content. Currently only the Base64 encoding is supported, which can be quite convenient for the storage of binary data.</p> <h2>FUNCTIONS</h2>
<p>Mojo::Loader implements the following functions, which can be imported individually.</p> <h3>data_section</h3>
<pre>  my $all   = data_section 'Foo::Bar';
  my $index = data_section 'Foo::Bar', 'index.html';
</pre>
<p>Extract embedded file from the &quot;DATA&quot; section of a class, all files will be cached once they have been accessed for the first time.</p>

<pre>  # List embedded files
  say for keys %{data_section 'Foo::Bar'};
</pre> <h3>file_is_binary</h3>
<pre>  my $bool = file_is_binary 'Foo::Bar', 'test.png';
</pre>
<p>Check if embedded file from the &quot;DATA&quot; section of a class was Base64 encoded.</p> <h3>find_packages</h3>
<pre>  my @pkgs = find_packages 'MyApp::Namespace';
</pre>
<p>Search for packages in a namespace non-recursively.</p> <h3>find_modules</h3>
<pre>  my @modules = find_modules 'MyApp::Namespace';
  my @modules = find_modules 'MyApp::Namespace', {recursive =&gt; 1};
</pre>
<p>Search for modules in a namespace.</p>
<p>These options are currently available:</p>
<dl> 
<dt>recursive</dt> 
<dd> <pre>  recursive =&gt; 1
    </pre> <p>Search namespace recursively.</p> </dd>
</dl> <h3>load_class</h3>
<pre>  my $e = load_class 'Foo::Bar';
</pre>
<p>Load a class and catch exceptions, returns a false value if loading was successful, a true value if the class was not found, or a Mojo::Exception object if loading failed. Note that classes are checked for a &quot;new&quot; method to see if they are already loaded, so trying to load the same class multiple times may yield different results.</p>

<pre>  # Handle exceptions
  if (my $e = load_class 'Foo::Bar') {
    die ref $e ? &quot;Exception: $e&quot; : 'Not found!';
  }
</pre> <h3>load_classes</h3>
<pre>  my @classes = load_classes 'Foo::Bar';
</pre>
<p>Load all classes in a namespace recursively.</p> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
