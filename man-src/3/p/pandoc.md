---
title: "Pandoc(3)"
name: "pandoc"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pandoc/"
description: "Pandoc – wrapper for the mighty Pandoc document converter"
---

<p>Pandoc – wrapper for the mighty Pandoc document converter</p> <h2>SYNOPSIS</h2>
<pre><code>  use Pandoc;             # check at first use
  use Pandoc 1.12;        # check at compile time
  Pandoc-&gt;require(1.12);  # check at run time
  # execute pandoc
  pandoc 'input.md', -o =&gt; 'output.html';
  pandoc -f =&gt; 'html', -t =&gt; 'markdown', { in =&gt; \$html, out =&gt; \$md };
  # alternative syntaxes
  pandoc-&gt;run('input.md', -o =&gt; 'output.html');
  pandoc [ -f =&gt; 'html', -t =&gt; 'markdown' ], in =&gt; \$html, out =&gt; \$md;
  pandoc [ -f =&gt; 'html', -t =&gt; 'markdown' ], { in =&gt; \$html, out =&gt; \$md };
  # check executable
  pandoc or die "pandoc executable not found";
  # check minimum version
  pandoc-&gt;version &gt; 1.12 or die "pandoc &gt;= 1.12 required";
  # access properties
  say pandoc-&gt;bin." ".pandoc-&gt;version;
  say "Default user data directory: ".pandoc-&gt;data_dir;
  say "Compiled with: ".join(", ", keys %{ pandoc-&gt;libs });
  say pandoc-&gt;libs-&gt;{'highlighting-kate'};
  # create a new instance with default arguments
  my $md2latex = Pandoc-&gt;new(qw(-f markdown -t latex --number-sections));
  $md2latex-&gt;run({ in =&gt; \$markdown, out =&gt; \$latex });
  # create a new instance with selected executable
  my $pandoc = Pandoc-&gt;new('bin/pandoc');
  my $pandoc = Pandoc-&gt;new('2.1'); # use ~/.pandoc/bin/pandoc-2.1 if available
  # set default arguments on compile time
  use Pandoc qw(-t latex);
  use Pandoc qw(/usr/bin/pandoc --number-sections);
  use Pandoc qw(1.16 --number-sections);
  # utility method to convert from string
  $latex = pandoc-&gt;convert( 'markdown' =&gt; 'latex', '*hello*' );
  # utility methods to parse abstract syntax tree (requires Pandoc::Elements)
  $doc = pandoc-&gt;parse( markdown =&gt; '*hello* **world!**' );
  $doc = pandoc-&gt;file( 'example.md' );
  $doc = pandoc-&gt;file;  # read Markdown from STDIN</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a Perl wrapper for John MacFarlane's Pandoc &lt;http://pandoc.org&gt; document converter.</p> <h2>INSTALLATION</h2>
<p>This module requires the Perl programming language (&gt;= version 5.14) as included in most Unix operating systems by default. The recommended method to install Perl modules is &quot;cpanm&quot; (see its install instructions &lt;https://metacpan.org/pod/App::cpanminus#INSTALLATION&gt; if needed):</p>

<pre>  cpanm Pandoc
</pre>
<p>Installing instruction for Pandoc itself are given at Pandoc homepage &lt;http://pandoc.org/installing.html&gt;. On Debian-based systems this module and script pandoc-version can be used to install and update the pandoc executable with Pandoc::Release:</p>

<pre>  pandoc-version install
</pre>
<p>Then add &quot;~/.pandoc/bin&quot; to your &quot;PATH&quot; or copy &quot;~/.pandoc/bin/pandoc&quot; to a location where it can be executed.</p> <h2>USAGE</h2>
<p>The utility function pandoc is exported, unless the module is imported with an empty list (&quot;use Pandoc ();&quot;). Importing this module with a version number or a more complex version requirenment (e.g. &quot;use Pandoc 1.13;&quot; or &quot;use Pandoc '&gt;= 1.6, !=1.7&quot;) will check version number of pandoc executable instead of version number of this module (see $Pandoc::VERSION for the latter). Additional import arguments can be passed to set the executable location and default arguments of the global Pandoc instance used by function pandoc.</p> <h2>FUNCTIONS</h2> <h3>pandoc</h3>
<p>If called without parameters, this function returns a global instance of class Pandoc to execute methods, or &quot;undef&quot; if no pandoc executable was found. The location and/or name of pandoc executable can be set with environment variable &quot;PANDOC_PATH&quot; (set to the string &quot;pandoc&quot; by default).</p> <h3>pandoc( ... )</h3>
<p>If called with parameters, this functions runs the pandoc executable configured at the global instance of class Pandoc (&quot;pandoc-&gt;bin&quot;). Arguments (given as array or array reference) are passed as pandoc command line arguments. Additional options (given as hash or has reference) can control input, output, and error stream:</p>

<pre>  pandoc @arguments, \%options;     # ok
  pandoc \@arguments, %options;     # ok
  pandoc \@arguments, \%options;    # ok
  pandoc @arguments;                # ok, if first of @arguments starts with '-'
  pandoc %options;                  # ok, if %options is not empty
  pandoc @arguments, %options;      # not ok!
</pre>
<p>Returns 0 on success. On error returns the exit code of pandoc executable or -1 if execution failed. If option &quot;throw&quot; is set, a Pandoc::Error is thrown instead. The following options are recognized:</p>
<dl> 
<dt>in / out / err</dt> 
<dd>These options correspond to arguments $stdin, $stdout, and $stderr of IPC::Run3, see there for details.</dd> 
<dt>binmode_stdin / binmode_stdout / binmode_stderr</dt> 
<dd>These options correspond to the like-named options to IPC::Run3, see there for details.</dd> 
<dt>binmode</dt> 
<dd>If defined any binmode_stdin/binmode_stdout/binmode_stderr option which is undefined will be set to this value.</dd> 
<dt>throw</dt> 
<dd>Throw a Pandoc::Error instead returning the exit code on error. Disabled by default.</dd> 
<dt>return_if_system_error</dt> 
<dd>Set to negation of option &quot;throw&quot; by default.</dd>
</dl>
<p>For convenience the &quot;pandoc&quot; function (<i>after</i> checking the &quot;binmode&quot; option) checks the contents of any scalar references passed to the in/out/err options with <b>utf8::is_utf8()</b> and sets the binmode_stdin/binmode_stdout/binmode_stderr options to :encoding(UTF-8) if the corresponding scalar is marked as UTF-8 and the respective option is undefined. Since all pandoc executable input/output must be UTF-8 encoded this is convenient if you run with use utf8, as you then don't need to set the binmode options at all (encode nor decode) when passing input/output scalar references.</p> <h3>pandoc_data_dir( [ @subdirs ] [ $file ] )</h3>
<p>Returns the default pandoc data directory which is directory &quot;.pandoc&quot; in the home directory for Unix or &quot;pandoc&quot; directory in &quot;%APPDATA%&quot; for Windows. Optional arguments can be given to refer to a specific subdirectory or file.</p> <h2>METHODS</h2> <h3>new( [ $executable | $version ] [, @arguments ] )</h3>
<p>Create a new instance of class Pandoc or throw an exception if no pandoc executable was found. The first argument, if given and not starting with &quot;-&quot;, can be used to set the pandoc executable (&quot;pandoc&quot; by default). If a version is specified the executable is also searched in &quot;~/.pandoc/bin&quot;, e.g. &quot;~/.pandoc/bin/pandoc-2.0&quot; for version 2.0. Additional arguments are passed to the executable on each run.</p>
<p>Repeated use of this constructor with same arguments is not recommended because &quot;pandoc --version&quot; is called for every new instance.</p> <h3>run( ... )</h3>
<p>Execute the pandoc executable with default arguments and optional additional arguments and options. See function pandoc for usage.</p> <h3>convert( $from =&gt; $to, $input [, @arguments ] )</h3>
<p>Convert a string in format $from to format $to. Additional pandoc options such as &quot;-N&quot; and &quot;--standalone&quot; can be passed. The result is returned in same utf8 mode (&quot;utf8::is_unicode&quot;) as the input. To convert from file to string use method &quot;pandoc&quot;/&quot;run&quot; like this and set input/output format via standard pandoc arguments &quot;-f&quot; and &quot;-t&quot;:</p>

<pre>  pandoc-&gt;run( $filename, @arguments, { out =&gt; \$string } );
</pre> <h3>parse( $from =&gt; $input [, @arguments ] )</h3>
<p>Parse a string in format $from to a Pandoc::Document object. Additional pandoc options such as &quot;-N&quot; and &quot;--normalize&quot; can be passed. This method requires at least pandoc version 1.12.1 and the Perl module Pandoc::Elements.</p>
<p>The reverse action is possible with method &quot;to_pandoc&quot; of Pandoc::Document. Additional shortcut methods such as &quot;to_html&quot; are available:</p>

<pre>  $html = pandoc-&gt;parse( 'markdown' =&gt; '# A *section*' )-&gt;to_html;
</pre>
<p>Method &quot;convert&quot; should be preferred for simple conversions unless you want to modify or inspect the parsed document in between.</p> <h3>file( [ $filename [, @arguments ] ] )</h3>
<p>Parse from a file (or STDIN) to a Pandoc::Document object. Additional pandoc options can be passed, for instance use HTML input format (&quot;@arguments = qw(-f html)&quot;) instead of default markdown. This method requires at least pandoc version 1.12.1 and the Perl module Pandoc::Elements.</p> <h3>require( $version_requirement )</h3>
<p>Return the Pandoc instance if its version number fulfills a given version requirement. Throw an error otherwise. Can also be called as constructor: &quot;Pandoc-&gt;require(...)&quot; is equivalent to &quot;pandoc-&gt;require&quot; but throws a more meaningful error message if no pandoc executable was found.</p> <h3>version( [ $version_requirement ] )</h3>
<p>Return the pandoc version as Pandoc::Version object. If a version requirement is given, the method returns undef if the pandoc version does not fulfill this requirement. To check whether pandoc is available with a given minimal version use one of:</p>

<pre>  Pandoc-&gt;require( $minimum_version)                # true or die
  pandoc and pandoc-&gt;version( $minimum_version )    # true or false
</pre> <h3>bin( [ $executable ] )</h3>
<p>Return or set the pandoc executable. Setting an new executable also updates version and data_dir by calling &quot;pandoc --version&quot;.</p> <h3>symlink( [ $name ] [ verbose =&gt; 0|1 ] )</h3>
<p>Create a symlink with given name to the executable and change executable to the symlink location afterwards. An existing symlink is replaced. If $name is an existing directory, the symlink will be named &quot;pandoc&quot; in there. This makes most sense if the directory is listed in environment variable $PATH. If the name is omitted or an empty string, symlink is created in subdirectory &quot;bin&quot; of pandoc data directory.</p> <h3>arguments( [ @arguments | \@arguments )</h3>
<p>Return or set a list of default arguments.</p> <h3>data_dir( [ @subdirs ] [ $file ] )</h3>
<p>Return the stated default data directory, introduced with Pandoc 1.11. Use function &quot;pandoc_data_dir&quot; alternatively to get the expected directory without calling Pandoc executable.</p> <h3>input_formats</h3>
<p>Return a list of supported input formats.</p> <h3>output_formats</h3>
<p>Return a list of supported output formats.</p> <h3>highlight_languages</h3>
<p>Return a list of programming languages which syntax highlighting is supported for (via Haskell library highlighting-kate).</p> <h3>extensions( [ $format ] )</h3>
<p>Return a hash of extensions mapped to whether they are enabled by default. This method is only available since Pandoc 1.18 and the optional format argument since Pandoc 2.0.6.</p> <h3>libs</h3>
<p>Return a hash mapping the names of Haskell libraries compiled into the pandoc executable to Pandoc::Version objects.</p> <h2>SEE ALSO</h2>
<p>This package includes Pandoc::Version to compare Pandoc version numbers, Pandoc::Release to get Pandoc releases from GitHub, and App::Prove::Plugin::andoc to run tests with selected Pandoc executables.</p>
<p>See Pandoc::Elements for a Perl interface to the abstract syntax tree of Pandoc documents for more elaborate document processing.</p>
<p>See Pod::Pandoc to parse Plain Old Documentation format (perlpod) for processing with Pandoc.</p>
<p>See Pandoc wrappers and interfaces &lt;https://github.com/jgm/pandoc/wiki/Pandoc-wrappers-and-interfaces&gt; in the Pandoc GitHub Wiki for a list of wrappers in other programming languages.</p>
<p>Other Pandoc related but outdated modules at CPAN include Orze::Sources::Pandoc and App::PDoc.</p> <h2>AUTHOR</h2>
<p>Jakob Voß</p> <h2>CONTRIBUTORS</h2>
<p>Benct Philip Jonsson</p> <h2>LICENSE</h2>
<p>European Union Public Licence v. 1.2 (EUPL-1.2)</p>
