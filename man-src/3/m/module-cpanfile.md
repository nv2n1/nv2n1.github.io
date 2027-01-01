---
title: "Module::CPANfile(3)"
name: "module-cpanfile"
section: "3"
letter: "m"
url: "/docs/linux/man/3-module-cpanfile/"
description: "Module::CPANfile – Parse cpanfile"
---

<p>Module::CPANfile – Parse cpanfile</p> <h2>SYNOPSIS</h2>
<pre><code>  use Module::CPANfile;
  my $file = Module::CPANfile-&gt;load("cpanfile");
  my $prereqs = $file-&gt;prereqs; # CPAN::Meta::Prereqs object
  my @features = $file-&gt;features; # CPAN::Meta::Feature objects
  my $merged_prereqs = $file-&gt;prereqs_with(@identifiers); # CPAN::Meta::Prereqs
  $file-&gt;merge_meta('MYMETA.json');</code></pre><h2>DESCRIPTION</h2>
<p>Module::CPANfile is a tool to handle cpanfile format to load application specific dependencies, not just for CPAN distributions.</p> <h2>METHODS</h2>
<dl> 
<dt>load</dt> 
<dd> <pre>  $file = Module::CPANfile-&gt;load;
  $file = Module::CPANfile-&gt;load('cpanfile');
    </pre> <p>Load and parse a cpanfile. By default it tries to load &quot;cpanfile&quot; in the current directory, unless you pass the path to its argument.</p> </dd> 
<dt>from_prereqs</dt> 
<dd> <pre>  $file = Module::CPANfile-&gt;from_prereqs({
    runtime =&gt; { requires =&gt; { DBI =&gt; '1.000' } },
  });
    </pre> <p>Creates a new Module::CPANfile object from prereqs hash you can get via CPAN::Meta's &quot;prereqs&quot;, or CPAN::Meta::Prereqs' &quot;as_string_hash&quot;.</p>  <pre>  # read MYMETA, then feed the prereqs to create Module::CPANfile
  my $meta = CPAN::Meta-&gt;load_file('MYMETA.json');
  my $file = Module::CPANfile-&gt;from_prereqs($meta-&gt;prereqs);
  # load cpanfile, then recreate it with round-trip
  my $file = Module::CPANfile-&gt;load('cpanfile');
  $file = Module::CPANfile-&gt;from_prereqs($file-&gt;prereq_specs);
                                    # or $file-&gt;prereqs-&gt;as_string_hash
    </pre> </dd> 
<dt>prereqs</dt> 
<dd>Returns CPAN::Meta::Prereqs object out of the parsed cpanfile.</dd> 
<dt>prereq_specs</dt> 
<dd>Returns a hash reference that should be passed to &quot;CPAN::Meta::Prereqs-&gt;new&quot;.</dd> 
<dt>features</dt> 
<dd>Returns a list of features available in the cpanfile as CPAN::Meta::Feature.</dd> 
<dt>prereqs_with(@identifiers), effective_prereqs(\@identifiers)</dt> 
<dd>Returns CPAN::Meta::Prereqs object, with merged prereqs for features identified with the @identifiers.</dd> 
<dt>to_string($include_empty)</dt> 
<dd> <pre>  $file-&gt;to_string;
  $file-&gt;to_string(1);
    </pre> <p>Returns a canonical string (code) representation for cpanfile. Useful if you want to convert CPAN::Meta::Prereqs to a new cpanfile.</p>  <pre>  # read MYMETA's prereqs and print cpanfile representation of it
  my $meta = CPAN::Meta-&gt;load_file('MYMETA.json');
  my $file = Module::CPANfile-&gt;from_prereqs($meta-&gt;prereqs);
  print $file-&gt;to_string;
    </pre> <p>By default, it omits the phase where there're no modules registered. If you pass the argument of a true value, it will print them as well.</p> </dd> 
<dt>save</dt> 
<dd> <pre>  $file-&gt;save('cpanfile');
    </pre> <p>Saves the currently loaded prereqs as a new &quot;cpanfile&quot; by calling &quot;to_string&quot;. Beware <b>this method will overwrite the existing</b> <b>cpanfile without any warning or backup</b>. Taking a backup or giving warnings to users is a caller's responsibility.</p>  <pre>  # Read MYMETA.json and creates a new cpanfile
  my $meta = CPAN::Meta-&gt;load_file('MYMETA.json');
  my $file = Module::CPANfile-&gt;from_prereqs($meta-&gt;prereqs);
  $file-&gt;save('cpanfile');
    </pre> </dd> 
<dt>merge_meta</dt> 
<dd> <pre>  $file-&gt;merge_meta('META.yml');
  $file-&gt;merge_meta('MYMETA.json', '2.0');
    </pre> <p>Merge the effective prereqs with Meta specification loaded from the given META file, using CPAN::Meta. You can specify the META spec version in the second argument, which defaults to 1.4 in case the given file is YAML, and 2 if it is JSON.</p> </dd> 
<dt>options_for_module</dt> 
<dd> <pre>  my $options = $file-&gt;options_for_module($module);
    </pre> <p>Returns the extra options specified for a given module as a hash reference. Returns &quot;undef&quot; when the given module is not specified in the &quot;cpanfile&quot;.</p> <p>For example,</p>  <pre>  # cpanfile
  requires 'Plack', '1.000',
    dist =&gt; &quot;MIYAGAWA/Plack-1.000.tar.gz&quot;;
  # ...
  my $file = Module::CPANfile-&gt;load;
  my $options = $file-&gt;options_for_module('Plack');
  # =&gt; { dist =&gt; &quot;MIYAGAWA/Plack-1.000.tar.gz&quot; }
    </pre> </dd>
</dl> <h2>AUTHOR</h2>
<p>Tatsuhiko Miyagawa</p> <h2>SEE ALSO</h2>
<p>cpanfile, CPAN::Meta, CPAN::Meta::Spec</p>
