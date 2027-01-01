---
title: "Config::Any(3)"
name: "config-any"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-any/"
description: "Config::Any – Load configuration from different file formats, transparently"
---

<p>Config::Any – Load configuration from different file formats, transparently</p> <h2>SYNOPSIS</h2>
<pre><code>    use Config::Any;
    my $cfg = Config::Any-&gt;load_stems({stems =&gt; \@filepath_stems, ... });
    # or
    my $cfg = Config::Any-&gt;load_files({files =&gt; \@filepaths, ... });
    for (@$cfg) {
        my ($filename, $config) = %$_;
        $class-&gt;config($config);
        warn "loaded config from file: $filename";
    }</code></pre><h2>DESCRIPTION</h2>
<p>Config::Any provides a facility for Perl applications and libraries to load configuration data from multiple different file formats. It supports XML, YAML, JSON, Apache-style configuration, Windows INI files, and even Perl code.</p>
<p>The rationale for this module is as follows: Perl programs are deployed on many different platforms and integrated with many different systems. Systems administrators and end users may prefer different configuration formats than the developers. The flexibility inherent in a multiple format configuration loader allows different users to make different choices, without generating extra work for the developers. As a developer you only need to learn a single interface to be able to use the power of different configuration formats.</p> <h2>INTERFACE</h2> <h3>load_files( \%args )</h3>
<pre>    Config::Any-&gt;load_files( { files =&gt; \@files } );
    Config::Any-&gt;load_files( { files =&gt; \@files, filter  =&gt; \&amp;filter } );
    Config::Any-&gt;load_files( { files =&gt; \@files, use_ext =&gt; 1 } );
    Config::Any-&gt;load_files( { files =&gt; \@files, flatten_to_hash =&gt; 1 } );
</pre>
<p>&quot;load_files()&quot; attempts to load configuration from the list of files passed in the &quot;files&quot; parameter, if the file exists.</p>
<p>If the &quot;filter&quot; parameter is set, it is used as a callback to modify the configuration data before it is returned. It will be passed a single hash-reference parameter which it should modify in-place.</p>
<p>If the &quot;use_ext&quot; parameter is defined, the loader will attempt to parse the file extension from each filename and will skip the file unless it matches a standard extension for the loading plugins. Only plugins whose standard extensions match the file extension will be used. For efficiency reasons, its use is encouraged, but be aware that you will lose flexibility -- for example, a file called &quot;myapp.cfg&quot; containing YAML data will not be offered to the YAML plugin, whereas &quot;myapp.yml&quot; or &quot;myapp.yaml&quot; would be.</p>
<p>When the &quot;flatten_to_hash&quot; parameter is defined, the loader will return a hash keyed on the file names, as opposed to the usual list of single-key hashes.</p>
<p>&quot;load_files()&quot; also supports a 'force_plugins' parameter, whose value should be an arrayref of plugin names like &quot;Config::Any::INI&quot;. Its intended use is to allow the use of a non-standard file extension while forcing it to be offered to a particular parser. It is not compatible with 'use_ext'.</p>
<p>You can supply a &quot;driver_args&quot; hashref to pass special options to a particular parser object. Example:</p>

<pre>    Config::Any-&gt;load_files( { files =&gt; \@files, driver_args =&gt; {
        General =&gt; { -LowerCaseNames =&gt; 1 }
    } )
</pre> <h3>load_stems( \%args )</h3>
<pre>    Config::Any-&gt;load_stems( { stems =&gt; \@stems } );
    Config::Any-&gt;load_stems( { stems =&gt; \@stems, filter  =&gt; \&amp;filter } );
    Config::Any-&gt;load_stems( { stems =&gt; \@stems, use_ext =&gt; 1 } );
    Config::Any-&gt;load_stems( { stems =&gt; \@stems, flatten_to_hash =&gt; 1 } );
</pre>
<p>&quot;load_stems()&quot; attempts to load configuration from a list of files which it generates by combining the filename stems list passed in the &quot;stems&quot; parameter with the potential filename extensions from each loader, which you can check with the &quot;extensions()&quot; classmethod described below. Once this list of possible filenames is built it is treated exactly as in &quot;load_files()&quot; above, as which it takes the same parameters. Please read the &quot;load_files()&quot; documentation before using this method.</p> <h3>finder( )</h3>
<p>The &quot;finder()&quot; classmethod returns the Module::Pluggable::Object object which is used to load the plugins. See the documentation for that module for more information.</p> <h3>plugins( )</h3>
<p>The &quot;plugins()&quot; classmethod returns the names of configuration loading plugins as found by Module::Pluggable::Object.</p> <h3>extensions( )</h3>
<p>The &quot;extensions()&quot; classmethod returns the possible file extensions which can be loaded by &quot;load_stems()&quot; and &quot;load_files()&quot;. This may be useful if you set the &quot;use_ext&quot; parameter to those methods.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>&quot;No files specified!&quot; or &quot;No stems specified!&quot;</dt> 
<dd>The &quot;load_files()&quot; and &quot;load_stems()&quot; methods will issue this warning if called with an empty list of files/stems to load.</dd> 
<dt>&quot;_load requires a arrayref of file paths&quot;</dt> 
<dd>This fatal error will be thrown by the internal &quot;_load&quot; method. It should not occur but is specified here for completeness. If your code dies with this error, please email a failing test case to the authors below.</dd>
</dl> <h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>Config::Any requires no configuration files or environment variables.</p> <h2>DEPENDENCIES</h2>
<p>Module::Pluggable::Object</p>
<p>And at least one of the following for each file type to be supported:</p>
<ul> <li>For &quot;.cnf&quot;, &quot;.conf&quot; files: Config::General</li> <li>For &quot;.ini&quot; files: Config::Tiny</li> <li>For &quot;.json&quot;, &quot;.jsn&quot; files: Cpanel::JSON::XS, JSON::MaybeXS, JSON::DWIW, JSON::XS, JSON::Syck, JSON::PP, JSON</li> <li>For &quot;.pl&quot;, &quot;.perl&quot; files: no additional requirements</li> <li>For &quot;.xml&quot; files: XML::Simple</li> <li>For &quot;.yml&quot;, &quot;.yaml&quot; files: YAML::XS, YAML::Syck, YAML</li>
</ul>
<p>Additionally, other file types are supported by third-party plugins in the &quot;Config::Any::&quot; namespace, installed separately.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>Please report any bugs or feature requests to &quot;bug-config-any@rt.cpan.org&quot;, or through the web interface at &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Config-Any&gt;.</p> <h2>AUTHOR</h2>
<p>Joel Bernstein &lt;rataxis@cpan.org&gt;</p> <h2>CONTRIBUTORS</h2>
<p>This module was based on the original Catalyst::Plugin::ConfigLoader module by Brian Cassidy &quot;&lt;bricas@cpan.org&gt;&quot;.</p>
<p>With ideas and support from Matt S Trout &quot;&lt;mst@shadowcatsystems.co.uk&gt;&quot;.</p>
<p>Further enhancements suggested by Evan Kaufman &quot;&lt;evank@cpan.org&gt;&quot;.</p> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright (c) 2006, Portugal Telecom &quot;http://www.sapo.pt/&quot;. All rights reserved. Portions copyright 2007, Joel Bernstein &quot;&lt;rataxis@cpan.org&gt;&quot;.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENCE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p> <h2>SEE ALSO</h2>
<p>Catalyst::Plugin::ConfigLoader -- now a wrapper around this module.</p>
