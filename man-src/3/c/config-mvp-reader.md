---
title: "Config::MVP::Reader(3)"
name: "config-mvp-reader"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-mvp-reader/"
description: "Config::MVP::Reader – object to read config from storage into an assembler"
---

<p>Config::MVP::Reader – object to read config from storage into an assembler</p> <h2>VERSION</h2>
<p>version 2.200013</p> <h2>SYNOPSIS</h2>
<pre><code>  use Config::MVP::Reader::YAML; # this doesn't really exist
  my $reader   = Config::MVP::Reader::YAML-&gt;new;
  my $sequence = $reader-&gt;read_config('/etc/foobar.yml');</code></pre><h2>DESCRIPTION</h2>
<p>A Config::MVP::Reader exists to read configuration data from storage (like a file) and convert that data into instructions to a Config::MVP::Assembler, which will in turn convert them into a Config::MVP::Sequence, the final product.</p> <h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>ATTRIBUTES</h2> <h3>add_cwd_to_lib</h3>
<p>If true (which it is by default) then the current working directly will be locally added to @INC during config loading. This helps deal with changes made in Perl v5.26.1.</p> <h2>METHODS</h2> <h3>read_config</h3>
<pre>  my $sequence = $reader-&gt;read_config($location, \%arg);
</pre>
<p>This method is passed a location, which has no set meaning, but should be the mechanism by which the Reader is told how to locate configuration. It might be a file name, a hashref of parameters, a DBH, or anything else, depending on the needs of the specific Reader subclass.</p>
<p>It is also passed a hashref of arguments, of which there is only one valid argument:</p>

<pre> assembler - the Assembler object into which to read the config
</pre>
<p>If no assembler argument is passed, one will be constructed by calling the Reader's &quot;build_assembler&quot; method.</p>
<p>Subclasses should generally not override &quot;read_config&quot;, but should instead implement a &quot;read_into_assembler&quot; method, described below. If a subclass <i>does</i> override &quot;read_config&quot; it should take care to respect the &quot;add_cwd_to_lib&quot; attribute, above.</p> <h3>read_into_assembler</h3>
<p>This method should not be called directly. It is called by &quot;read_config&quot; with the following parameters:</p>

<pre>  my $sequence = $reader-&gt;read_into_assembler( $location, $assembler );
</pre>
<p>The method should read the configuration found at $location and use it to instruct the $assembler (a Config::MVP::Assembler) what configuration to perform.</p>
<p>The default implementation of this method will throw an exception complaining that it should have been implemented by a subclass.</p> <h3>build_assembler</h3>
<p>If no Assembler is provided to &quot;read_config&quot;'s &quot;assembler&quot; parameter, this method will be called on the Reader to construct one.</p>
<p>It must return a Config::MVP::Assembler object, and by default will return an entirely generic one.</p> <h2>AUTHOR</h2>
<p>Ricardo Signes &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by Ricardo Signes.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
