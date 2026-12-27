---
title: "TAP::Parser::Source(3)"
name: "tap-parser-source"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tap-parser-source/"
description: "TAP::Parser::Source – a TAP source & meta data about it"
---

<p>TAP::Parser::Source – a TAP source &amp; meta data about it</p> <h2>VERSION</h2>
<p>Version 3.50</p> <h2>SYNOPSIS</h2>
<pre><code>  use TAP::Parser::Source;
  my $source = TAP::Parser::Source-&gt;new;
  $source-&gt;raw( \'reference to raw TAP source' )
         -&gt;config( \%config )
         -&gt;merge( $boolean )
         -&gt;switches( \@switches )
         -&gt;test_args( \@args )
         -&gt;assemble_meta;
  do { ... } if $source-&gt;meta-&gt;{is_file};
  # see assemble_meta for a full list of data available</code></pre><h2>DESCRIPTION</h2>
<p>A TAP <i>source</i> is something that produces a stream of TAP for the parser to consume, such as an executable file, a text file, an archive, an IO handle, a database, etc. &quot;TAP::Parser::Source&quot;s encapsulate these <i>raw</i> sources, and provide some useful meta data about them. They are used by TAP::Parser::SourceHandlers, which do whatever is required to produce &amp; capture a stream of TAP from the <i>raw</i> source, and package it up in a TAP::Parser::Iterator for the parser to consume.</p>
<p>Unless you're writing a new TAP::Parser::SourceHandler, a plugin or subclassing TAP::Parser, you probably won't need to use this module directly.</p> <h2>METHODS</h2> <h3>Class Methods</h3>
<p><i>&quot;new&quot;</i><i></i></p>

<pre> my $source = TAP::Parser::Source-&gt;new;
</pre>
<p>Returns a new &quot;TAP::Parser::Source&quot; object.</p> <h3>Instance Methods</h3>
<p><i>&quot;raw&quot;</i><i></i></p>

<pre>  my $raw = $source-&gt;raw;
  $source-&gt;raw( $some_value );
</pre>
<p>Chaining getter/setter for the raw TAP source. This is a reference, as it may contain large amounts of data (eg: raw TAP).</p>
<p><i>&quot;meta&quot;</i><i></i></p>

<pre>  my $meta = $source-&gt;meta;
  $source-&gt;meta({ %some_value });
</pre>
<p>Chaining getter/setter for meta data about the source. This defaults to an empty hashref. See &quot;assemble_meta&quot; for more info.</p>
<p><i>&quot;has_meta&quot;</i><i></i></p>
<p>True if the source has meta data.</p>
<p><i>&quot;config&quot;</i><i></i></p>

<pre>  my $config = $source-&gt;config;
  $source-&gt;config({ %some_value });
</pre>
<p>Chaining getter/setter for the source's configuration, if any has been provided by the user. How it's used is up to you. This defaults to an empty hashref. See &quot;config_for&quot; for more info.</p>
<p><i>&quot;merge&quot;</i><i></i></p>

<pre>  my $merge = $source-&gt;merge;
  $source-&gt;config( $bool );
</pre>
<p>Chaining getter/setter for the flag that dictates whether STDOUT and STDERR should be merged (where appropriate). Defaults to undef.</p>
<p><i>&quot;switches&quot;</i><i></i></p>

<pre>  my $switches = $source-&gt;switches;
  $source-&gt;config([ @switches ]);
</pre>
<p>Chaining getter/setter for the list of command-line switches that should be passed to the source (where appropriate). Defaults to undef.</p>
<p><i>&quot;test_args&quot;</i><i></i></p>

<pre>  my $test_args = $source-&gt;test_args;
  $source-&gt;config([ @test_args ]);
</pre>
<p>Chaining getter/setter for the list of command-line arguments that should be passed to the source (where appropriate). Defaults to undef.</p>
<p><i>&quot;assemble_meta&quot;</i><i></i></p>

<pre>  my $meta = $source-&gt;assemble_meta;
</pre>
<p>Gathers meta data about the &quot;raw&quot; source, stashes it in &quot;meta&quot; and returns it as a hashref. This is done so that the TAP::Parser::SourceHandlers don't have to repeat common checks. Currently this includes:</p>

<pre>    is_scalar =&gt; $bool,
    is_hash   =&gt; $bool,
    is_array  =&gt; $bool,
    # for scalars:
    length =&gt; $n
    has_newlines =&gt; $bool
    # only done if the scalar looks like a filename
    is_file =&gt; $bool,
    is_dir  =&gt; $bool,
    is_symlink =&gt; $bool,
    file =&gt; {
        # only done if the scalar looks like a filename
        basename =&gt; $string, # including ext
        dir      =&gt; $string,
        ext      =&gt; $string,
        lc_ext   =&gt; $string,
        # system checks
        exists  =&gt; $bool,
        stat    =&gt; [ ... ], # perldoc -f stat
        empty   =&gt; $bool,
        size    =&gt; $n,
        text    =&gt; $bool,
        binary  =&gt; $bool,
        read    =&gt; $bool,
        write   =&gt; $bool,
        execute =&gt; $bool,
        setuid  =&gt; $bool,
        setgid  =&gt; $bool,
        sticky  =&gt; $bool,
        is_file =&gt; $bool,
        is_dir  =&gt; $bool,
        is_symlink =&gt; $bool,
        # only done if the file's a symlink
        lstat      =&gt; [ ... ], # perldoc -f lstat
        # only done if the file's a readable text file
        shebang =&gt; $first_line,
    }
  # for arrays:
  size =&gt; $n,
</pre>
<p><i>&quot;shebang&quot;</i><i></i></p>
<p>Get the shebang line for a script file.</p>

<pre>  my $shebang = TAP::Parser::Source-&gt;shebang( $some_script );
</pre>
<p>May be called as a class method</p>
<p><i>&quot;config_for&quot;</i><i></i></p>

<pre>  my $config = $source-&gt;config_for( $class );
</pre>
<p>Returns &quot;config&quot; for the $class given. Class names may be fully qualified or abbreviated, eg:</p>

<pre>  # these are equivalent
  $source-&gt;config_for( 'Perl' );
  $source-&gt;config_for( 'TAP::Parser::SourceHandler::Perl' );
</pre>
<p>If a fully qualified $class is given, its abbreviated version is checked first.</p> <h2>AUTHORS</h2>
<p>Steve Purkis.</p> <h2>SEE ALSO</h2>
<p>TAP::Object, TAP::Parser, TAP::Parser::IteratorFactory, TAP::Parser::SourceHandler</p>
