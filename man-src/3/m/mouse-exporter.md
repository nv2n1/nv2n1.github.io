---
title: "Mouse::Exporter(3)"
name: "mouse-exporter"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mouse-exporter/"
description: "Mouse::Exporter – make an import() and unimport() just like Mouse.pm"
---

<p>Mouse::Exporter – make an import() and unimport() just like Mouse.pm</p> <h2>VERSION</h2>
<p>This document describes Mouse version v2.6.2</p> <h2>SYNOPSIS</h2>
<pre><code>    package MyApp::Mouse;
    use Mouse ();
    use Mouse::Exporter;
    Mouse::Exporter-&gt;setup_import_methods(
      as_is =&gt; [ 'has_rw', 'other_sugar', \&amp;Some::Random::thing ],
      also  =&gt; 'Mouse',
    );
    sub has_rw {
        my $meta = caller-&gt;meta;
        my ( $name, %options ) = @_;
        $meta-&gt;add_attribute(
          $name,
          is =&gt; 'rw',
          %options,
        );
    }
    # then later ...
    package MyApp::User;
    use MyApp::Mouse;
    has 'name';
    has_rw 'size';
    thing;
    no MyApp::Mouse;</code></pre><h2>DESCRIPTION</h2>
<p>This module encapsulates the exporting of sugar functions in a &quot;Mouse.pm&quot;-like manner. It does this by building custom &quot;import&quot;, &quot;unimport&quot; methods for your module, based on a spec you provide.</p>
<p>Note that &quot;Mouse::Exporter&quot; does not provide the &quot;with_meta&quot; option, but you can easily get the metaclass by &quot;caller-&gt;meta&quot; as &quot;SYNOPSIS&quot; shows.</p> <h2>METHODS</h2> <h3>setup_import_methods( ARGS )</h3> <h3>&quot;build_import_methods( ARGS ) -&gt; (\&amp;import, \&amp;unimport)&quot;</h3> <h2>SEE ALSO</h2>
<p>Moose::Exporter</p>
