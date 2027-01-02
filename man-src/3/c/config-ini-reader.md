---
title: "Config::INI::Reader(3)"
name: "config-ini-reader"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-ini-reader/"
description: "Config::INI::Reader – a subclassable .ini-file parser"
---

<p>Config::INI::Reader – a subclassable .ini-file parser</p> <h2>VERSION</h2>
<p>version 0.029</p> <h2>SYNOPSIS</h2>
<p>If family.ini contains:</p><pre><code>  admin = rjbs
  [rjbs]
  awesome = yes
  height = 5' 10"
  [mj]
  awesome = totally
  height = 23"</code></pre><p>Then when your program contains:</p><pre><code>  my $hash = Config::INI::Reader-&gt;read_file('family.ini');</code></pre><p>$hash will contain:</p><pre><code>  {
    '_'  =&gt; { admin =&gt; 'rjbs' },
    rjbs =&gt; {
      awesome =&gt; 'yes',
      height  =&gt; q{5' 10"},
    },
    mj   =&gt; {
      awesome =&gt; 'totally',
      height  =&gt; '23"',
    },
  }</code></pre><h2>DESCRIPTION</h2>
<p>Config::INI::Reader is <i>yet another</i> config module implementing <i>yet another</i> slightly different take on the undeniably easy to read &quot;.ini&quot; file format. Its default behavior is quite similar to that of Config::Tiny, on which it is based.</p>
<p>The chief difference is that Config::INI::Reader is designed to be subclassed to allow for side-effects and self-reconfiguration to occur during the course of reading its input.</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>METHODS FOR READING CONFIG</h2>
<p>These methods are all that most users will need: they read configuration from a source of input, then they return the data extracted from that input. There are three reader methods, &quot;read_string&quot;, &quot;read_file&quot;, and &quot;read_handle&quot;. The first two are implemented in terms of the third. It iterates over lines in a file, calling methods on the reader when events occur. Those events are detailed below in the &quot;METHODS FOR SUBCLASSING&quot; section.</p>
<p>All of the reader methods return an unblessed reference to a hash.</p>
<p>All throw an exception when they encounter an error.</p> <h3>read_file</h3>
<pre>  my $hash_ref = Config::INI::Reader-&gt;read_file($filename);
</pre>
<p>Given a filename, this method returns a hashref of the contents of that file.</p> <h3>read_string</h3>
<pre>  my $hash_ref = Config::INI::Reader-&gt;read_string($string);
</pre>
<p>Given a string, this method returns a hashref of the contents of that string.</p> <h3>read_handle</h3>
<pre>  my $hash_ref = Config::INI::Reader-&gt;read_handle($io_handle);
</pre>
<p>Given an IO::Handle, this method returns a hashref of the contents of that handle.</p> <h2>METHODS FOR SUBCLASSING</h2>
<p>These are the methods you need to understand and possibly change when subclassing Config::INI::Reader to handle a different format of input.</p> <h3>current_section</h3>
<pre>  my $section_name = $reader-&gt;current_section;
</pre>
<p>This method returns the name of the current section. If no section has yet been set, it returns the result of calling the &quot;starting_section&quot; method.</p> <h3>parse_section_header</h3>
<pre>  my $name = $reader-&gt;parse_section_header($line, $handle);
</pre>
<p>Given a line of input, this method decides whether the line is a section-change declaration. If it is, it returns the name of the section to which to change. If the line is not a section-change, the method returns false.</p> <h3>change_section</h3>
<pre>  $reader-&gt;change_section($section_name);
</pre>
<p>This method is called whenever a section change occurs in the file.</p>
<p>The default implementation is to change the current section into which data is being read and to initialize that section to an empty hashref.</p> <h3>parse_value_assignment</h3>
<pre>  my ($name, $value) = $reader-&gt;parse_value_assignment($line, $handle);
</pre>
<p>Given a line of input, this method decides whether the line is a property value assignment. If it is, it returns the name of the property and the value being assigned to it. If the line is not a property assignment, the method returns false.</p> <h3>set_value</h3>
<pre>  $reader-&gt;set_value($name, $value);
</pre>
<p>This method is called whenever an assignment occurs in the file. The default behavior is to change the value of the named property to the given value.</p> <h3>starting_section</h3>
<pre>  my $section = Config::INI::Reader-&gt;starting_section;
</pre>
<p>This method returns the name of the starting section. The default is: &quot;_&quot;</p> <h3>can_ignore</h3>
<pre>  do_nothing if $reader-&gt;can_ignore($line, $handle)
</pre>
<p>This method returns true if the given line of input is safe to ignore. The default implementation ignores lines that contain only whitespace or comments.</p>
<p>This is run <i>after</i> preprocess_line.</p> <h3>preprocess_line</h3>
<pre>  $reader-&gt;preprocess_line(\$line);
</pre>
<p>This method is called to preprocess each line after it's read but before it's parsed. The default implementation just strips inline comments. Alterations to the line are made in place.</p> <h3>handle_unparsed_line</h3>
<pre>  $reader-&gt;handle_unparsed_line( $line, $handle );
</pre>
<p>This method is called when the reader encounters a line that doesn't look like anything it recognizes. By default, it throws an exception.</p> <h3>finalize</h3>
<pre>  $reader-&gt;finalize;
</pre>
<p>This method is called when the reader has finished reading in every line of the file.</p> <h3>new</h3>
<pre>  my $reader = Config::INI::Reader-&gt;new;
</pre>
<p>This method returns a new reader. This generally does not need to be called by anything but the various &quot;read_*&quot; methods, which create a reader object only ephemerally.</p> <h2>ORIGIN</h2>
<p>Originaly derived from Config::Tiny, by Adam Kennedy.</p> <h2>AUTHOR</h2>
<p>Ricardo Signes &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2007 by Ricardo Signes.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
