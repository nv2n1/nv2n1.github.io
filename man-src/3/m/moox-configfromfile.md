---
title: "MooX::ConfigFromFile(3)"
name: "moox-configfromfile"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moox-configfromfile/"
description: "MooX::ConfigFromFile – Moo eXtension for initializing objects from config file"
---

<p>MooX::ConfigFromFile – Moo eXtension for initializing objects from config file</p> <h2>SYNOPSIS</h2>
<pre><code>   package Role::Action;
   use Moo::Role;
   has operator =&gt; ( is =&gt; "ro" );
   package Action;
   use Moo;
   use MooX::ConfigFromFile; # imports the MooX::ConfigFromFile::Role
   with "Role::Action";
   sub operate { return say shift-&gt;operator; }
   package OtherAction;
   use Moo;
   with "Role::Action", "MooX::ConfigFromFile::Role";
   sub operate { return warn shift-&gt;operator; }
   package QuiteOtherOne;
   use Moo;
   # consumes the MooX::ConfigFromFile::Role but load config only once
   use MooX::ConfigFromFile config_singleton =&gt; 1;
   with "Role::Action";
   sub _build_config_prefix { "die" }
   sub operate { return die shift-&gt;operator; }
   package main;
   my $action = Action-&gt;new(); # tries to find a config file in config_dirs and loads it
   my $other = OtherAction-&gt;new( config_prefix =&gt; "warn" ); # use another config file
   my $quite_o = QuiteOtherOne-&gt;new(); # quite another way to have an individual config file</code></pre><h2>DESCRIPTION</h2>
<p>This module is intended to easy load initialization values for attributes on object construction from an appropriate config file. The building is done in MooX::ConfigFromFile::Role - using MooX::ConfigFromFile ensures the role is applied.</p>
<p>For easier usage, with 0.004, several options can be passed via <i>use</i> resulting in default initializers for appropriate role attributes:</p>
<dl> 
<dt>&quot;config_prefix&quot;</dt> 
<dd>Default for &quot;config_prefix&quot; in MooX::ConfigFromFile::Role.</dd> 
<dt>&quot;config_prefixes&quot;</dt> 
<dd>Default for &quot;config_prefixes&quot; in MooX::ConfigFromFile::Role. Ensure when use this flag together with MooX::Cmd to load &quot;MooX::ConfigFromFile&quot; before &quot;MooX::Cmd&quot;.</dd> 
<dt>&quot;config_prefix_map_separator&quot;</dt> 
<dd>Default for &quot;config_prefix_map_separator&quot; in MooX::ConfigFromFile::Role.  <pre>  package Foo;
  # apply role MooX::ConfigFromFile::Role and override default for
  # attribute config_prefix_map_separator
  use MooX::ConfigFromFile config_prefix_map_separator =&gt; &quot;~&quot;;
  ...
    </pre> </dd> 
<dt>&quot;config_extensions&quot;</dt> 
<dd>Default for &quot;config_extensions&quot; in MooX::ConfigFromFile::Role.</dd> 
<dt>&quot;config_dirs&quot;</dt> 
<dd>Default for &quot;config_dirs&quot; in MooX::ConfigFromFile::Role. Same warning regarding modifying this attribute applies here: Possible, but use with caution!  <pre>  package Foo;
  use MooX::ConfigFromFile config_dirs =&gt; [qw(/opt/foo/etc /home/alfred/area/foo/etc)];
  ...
    </pre> </dd> 
<dt>&quot;config_files&quot;</dt> 
<dd>Default for &quot;config_files&quot; in MooX::ConfigFromFile::Role. <p>Reasonable when you want exactly one config file in development mode. For production code it is highly recommended to override the builder.</p> </dd> 
<dt>&quot;config_singleton&quot;</dt> 
<dd>Flag adding a wrapper around the <i>builder</i> of &quot;loaded_config&quot; in MooX::ConfigFromFile::Role to ensure a config is loaded only once per class. The <i>per class</i> restriction results from applicable modifiers per class (and singletons are per class).</dd> 
<dt>&quot;config_identifier&quot;</dt> 
<dd>Default for &quot;config_identifier&quot; in MooX::File::ConfigDir.  <pre>  package Foo;
  # apply role MooX::ConfigFromFile::Role and override default for
  # attribute config_identifier - means to look e.g. in /etc/foo/
  use MooX::ConfigFromFile config_identifier =&gt; &quot;foo&quot;;
  ...
    </pre> </dd> 
<dt>&quot;config_hashmergeloaded&quot;</dt> 
<dd>Consumes role MooX::ConfigFromFile::Role::HashMergeLoaded directly after MooX::ConfigFromFile::Role has been consumed.</dd>
</dl> <h2>AUTHOR</h2>
<p>Jens Rehsack, &quot;&lt;rehsack at cpan.org&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-moox-configfromfile at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=MooX-ConfigFromFile&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc MooX::ConfigFromFile
</pre>
<p>You can also look for information at:</p>
<ul> <li>RT: CPAN's request tracker (report bugs here) <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=MooX-ConfigFromFile&gt;</p> </li> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/MooX-ConfigFromFile&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/MooX-ConfigFromFile&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/MooX-ConfigFromFile/&gt;</p> </li>
</ul>  <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2013-2018 Jens Rehsack.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See &lt;http://dev.perl.org/licenses/&gt; for more information.</p>
