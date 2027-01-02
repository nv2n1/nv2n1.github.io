---
title: "Config::Auto(3)"
name: "config-auto"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-auto/"
description: "Config::Auto – Magical config file parser"
---

<p>Config::Auto – Magical config file parser</p> <h2>SYNOPSIS</h2>
<pre><code>    use Config::Auto;
    ### Not very magical at all.
    $config = Config::Auto::parse("myprogram.conf", format =&gt; "colon");
    ### Considerably more magical.
    $config = Config::Auto::parse("myprogram.conf");
    ### Highly magical.
    $config = Config::Auto::parse();
    ### Using the OO interface
    $ca     = Config::Auto-&gt;new( source =&gt; $text );
    $ca     = Config::Auto-&gt;new( source =&gt; $fh );
    $ca     = Config::Auto-&gt;new( source =&gt; $filename );
    $href   = $ca-&gt;score;           # compute the score for various formats
    $config = $ca-&gt;parse;           # parse the config
    $format = $ca-&gt;format;          # detected (or provided) config format
    $str    = $ca-&gt;as_string;       # config file stringified
    $fh     = $ca-&gt;fh;              # config file handle
    $file   = $ca-&gt;file;            # config filename
    $aref   = $ca-&gt;data;            # data from your config, split by newlines</code></pre><h2>DESCRIPTION</h2>
<p>This module was written after having to write Yet Another Config File Parser for some variety of colon-separated config. I decided &quot;never again&quot;.</p>
<p>Config::Auto aims to be the most &quot;DWIM&quot; config parser available, by detecting configuration styles, include paths and even config filenames automagically.</p>
<p>See the &quot;HOW IT WORKS&quot; section below on implementation details.</p> <h2>ACCESSORS</h2> <h3>@formats = Config::Auto-&gt;formats</h3>
<p>Returns a list of supported formats for your config files. These formats are also the keys as used by the &quot;score()&quot; method.</p>
<p>&quot;Config::Auto&quot; recognizes the following formats:</p>
<ul> <li>perl =&gt; perl code</li> <li>colon =&gt; colon separated (e.g., key:value)</li> <li>space =&gt; space separated (e.g., key value)</li> <li>equal =&gt; equal separated (e.g., key=value)</li> <li>bind =&gt; bind style (not available)</li> <li>irssi =&gt; irssi style (not available)</li> <li>xml =&gt; xml (via XML::Simple)</li> <li>ini =&gt; .ini format (via Config::IniFiles)</li> <li>list =&gt; list (e.g., foo bar baz)</li> <li>yaml =&gt; yaml (via YAML.pm)</li>
</ul> <h2>METHODS</h2> <h3>$obj = Config::Auto-&gt;new( [source =&gt; $text|$fh|$filename, path =&gt; \@paths, format =&gt; FORMAT_NAME] );</h3>
<p>Returns a &quot;Config::Auto&quot; object based on your configs source. This can either be:</p>
<dl> 
<dt>a filehandle</dt> 
<dd>Any opened filehandle, or &quot;IO::Handle&quot;/&quot;IO::String&quot; object.</dd> 
<dt>a plain text string</dt> 
<dd>Any plain string containing one or more newlines.</dd> 
<dt>a filename</dt> 
<dd>Any plain string pointing to a file on disk</dd> 
<dt>nothing</dt> 
<dd>A heuristic will be applied to find your config file, based on the name of your script; $0.</dd>
</dl>
<p>Although &quot;Config::Auto&quot; is at its most magical when called with no parameters, its behavior can be controlled explicitly by using one or two arguments.</p>
<p>If a filename is passed as the &quot;source&quot; argument, the same paths are checked, but &quot;Config::Auto&quot; will look for a file with the passed name instead of the $0-based names.</p>
<p>Supplying the &quot;path&quot; parameter will add additional directories to the search paths. The current directory is searched first, then the paths specified with the path parameter. &quot;path&quot; can either be a scalar or a reference to an array of paths to check.</p>
<p>The &quot;format&quot; parameters forces &quot;Config::Auto&quot; to interpret the contents of the configuration file in the given format without trying to guess.</p> <h3>$rv = $obj-&gt;parse | Config::Auto::parse( [$text|$fh|$filename, path =&gt; \@paths, format =&gt; FORMAT_NAME] );</h3>
<p>Parses the source you provided in the &quot;new()&quot; call and returns a data structure representing your configuration file.</p>
<p>You can also call it in a procedural context (&quot;Config::Auto::parse()&quot;), where the first argument is the source, and the following arguments are named. This function is provided for backwards compatiblity with releases prior to 0.29.</p> <h3>$href = $obj-&gt;score;</h3>
<p>Takes a look at the contents of your configuration data and produces a 'score' determining which format it most likely contains.</p>
<p>They keys are equal to formats as returned by the &quot;Config::Auto-&gt;formats&quot; and their values are a score between 1 and 100. The format with the highest score will be used to parse your configuration data, unless you provided the &quot;format&quot; option explicitly to the &quot;new()&quot; method.</p> <h3>$aref = $obj-&gt;data;</h3>
<p>Returns an array ref of your configuration data, split by newlines.</p> <h3>$fh = $obj-&gt;fh;</h3>
<p>Returns a filehandle, opened for reading, containing your configuration data. This works even if you provided a plain text string or filename to parse.</p> <h3>$filename = $obj-&gt;file;</h3>
<p>Returns a filename containing your configuration data. This works even if you provided a plaintext string or filehandle to parse. In that case, a temporary file will be written holding your configuration data.</p> <h3>$str = $obj-&gt;as_string;</h3>
<p>Returns a string representation of your configuration data.</p> <h2>GLOBAL VARIABLES</h2>
<p><i></i><i>$DisablePerl</i><i></i></p>
<p>Set this variable to true if you do not wish to &quot;eval&quot; perl style configuration files.</p>
<p>Default is &quot;false&quot;</p>
<p><i></i><i>$Untaint</i><i></i></p>
<p>Set this variable to true if you automatically want to untaint values obtained from a perl style configuration. See &quot;perldoc perlsec&quot; for details on tainting.</p>
<p>Default is &quot;false&quot;</p>
<p><i></i><i>$Debug</i><i></i></p>
<p>Set this variable to true to get extra debug information from &quot;Config::Auto&quot; when finding and/or parsing config files fails.</p>
<p>Default is &quot;false&quot;</p> <h2>HOW IT WORKS</h2>
<p>When you call &quot;Config::Auto-&gt;new&quot; or &quot;Config::Auto::parse&quot; with no arguments, we first look at $0 to determine the program's name. Let's assume that's &quot;snerk&quot;. We look for the following files:</p>

<pre>    snerkconfig
    ~/snerkconfig
    /etc/snerkconfig
    /usr/local/etc/snerkconfig
    snerk.config
    ~/snerk.config
    /etc/snerk.config
    /usr/local/etc/snerk.config
    snerkrc
    ~/snerkrc
    /etc/snerkrc
    /usr/local/etc/snerkrc
    .snerkrc
    ~/.snerkrc
    /etc/.snerkrc
    /usr/local/etc/.snerkrc
</pre>
<p>Additional search paths can be specified with the &quot;path&quot; option.</p>
<p>We take the first one we find, and examine it to determine what format it's in. The algorithm used is a heuristic &quot;which is a fancy way of saying that it doesn't work.&quot; (Mark Dominus.) We know about colon separated, space separated, equals separated, XML, Perl code, Windows INI, BIND9 and irssi style config files. If it chooses the wrong one, you can force it with the &quot;format&quot; option.</p>
<p>If you don't want it ever to detect and execute config files which are made up of Perl code, set &quot;$Config::Auto::DisablePerl = 1&quot;.</p>
<p>When using the perl format, your configuration file will be eval'd. This will cause taint errors. To avoid these warnings, set &quot;$Config::Auto::Untaint = 1&quot;. This setting will not untaint the data in your configuration file and should only be used if you trust the source of the filename.</p>
<p>Then the file is parsed and a data structure is returned. Since we're working magic, we have to do the best we can under the circumstances - &quot;You rush a miracle man, you get rotten miracles.&quot; (Miracle Max) So there are no guarantees about the structure that's returned. If you have a fairly regular config file format, you'll get a regular data structure back. If your config file is confusing, so will the return structure be. Isn't life tragic?</p> <h2>EXAMPLES</h2>
<p>Here's what we make of some common Unix config files:</p>
<p><i>/etc/resolv.conf</i>:</p>

<pre>    $VAR1 = {
        'nameserver' =&gt; [ '163.1.2.1', '129.67.1.1', '129.67.1.180' ],
        'search' =&gt; [ 'oucs.ox.ac.uk', 'ox.ac.uk' ]
    };
</pre>
<p><i>/etc/passwd</i>:</p>

<pre>    $VAR1 = {
        'root' =&gt; [ 'x', '0', '0', 'root', '/root', '/bin/bash' ],
        ...
    };
</pre>
<p><i>/etc/gpm.conf</i>:</p>

<pre>    $VAR1 = {
        'append' =&gt; '&quot;&quot;',
        'responsiveness' =&gt; '',
        'device' =&gt; '/dev/psaux',
        'type' =&gt; 'ps2',
        'repeat_type' =&gt; 'ms3'
    };
</pre>
<p><i>/etc/nsswitch.conf</i>:</p>

<pre>    $VAR1 = {
        'netgroup' =&gt; 'nis',
        'passwd' =&gt; 'compat',
        'hosts' =&gt; [ 'files', 'dns' ],
        ...
    };
</pre> <h2>MEMORY USAGE</h2>
<p>This module is as light as possible on memory, only using modules when they are absolutely needed for configuration file parsing.</p> <h2>TROUBLESHOOTING</h2>
<dl> 
<dt>When using a Perl config file, the configuration is borked</dt> 
<dd>Give &quot;Config::Auto&quot; more hints (e.g., add #!/usr/bin/perl to beginning of file) or indicate the format in the &quot;new&quot;/&quot;parse()&quot; command.</dd>
</dl> <h2>TODO</h2>
<p>BIND9 and irssi file format parsers currently don't exist. It would be good to add support for &quot;mutt&quot; and &quot;vim&quot; style &quot;set&quot;-based RCs.</p> <h2>BUG REPORTS</h2>
<p>Please report bugs or other issues to &lt;bug-config-auto@rt.cpan.org&gt;.</p> <h2>AUTHOR</h2>
<p>Versions 0.04 and higher of this module by Jos Boumans &lt;kane@cpan.org&gt;.</p>
<p>This module originally by Simon Cozens.</p> <h2>COPYRIGHT</h2>
<p>This library is free software; you may redistribute and/or modify it under the same terms as Perl itself.</p>
