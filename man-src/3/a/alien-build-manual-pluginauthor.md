---
title: "Alien::Build::Manual::PluginAuthor(3)"
name: "alien-build-manual-pluginauthor"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alien-build-manual-pluginauthor/"
description: "Alien::Build::Manual::PluginAuthor – Alien::Build plugin author documentation"
---

<p>Alien::Build::Manual::PluginAuthor – Alien::Build plugin author documentation</p> <h2>VERSION</h2>
<p>version 2.84</p> <h2>SYNOPSIS</h2>
<p>your plugin:</p><pre><code> package Alien::Build::Plugin::Build::MyPlugin;
 
 use strict;
 use warnings;
 use Alien::Build::Plugin;
 
 has arg1 =&gt; 'default_for arg1';
 has arg2 =&gt; sub { [ 'default', 'for', 'arg2' ] };
 
 sub init
 {
   my($self, $meta) = @_;
   ...
 }
 
 1;</code></pre><p>and then from alienfile:</p><pre><code> use alienfile;
 plugin 'Build::MyPlugin' =&gt; (
   arg1 =&gt; 'override for arg1',
   arg2 =&gt; [ 'something', 'else' ],
 );</code></pre><p>Perlish pseudo code for how plugins are called:</p><pre><code> my $probe;
 my $override = override();
 
 if($override eq 'system') {
 
   $probe = probe();
 
   if($probe ne 'system') {
     die 'system tool or library not found';
   }
 
 }
 
 elsif($override eq 'default') {
   $probe = probe();
 
 } else { # $override eq 'share'
   # note that in this instance the
   # probe hook is never called
   $probe = 'share';
 }
 
 if($probe eq 'system') {
   gather_system();
 
 } else { # $probe eq 'share'
 
   download();
   extract();
   patch();
   build();
   gather_share();
 
   # Check to see if there isa build_ffi hook
   if(defined &amp;build_ffi) {
     patch_ffi();
     build_ffi();
     gather_ffi();
   }
 }
 
 # By default this just returns the value of $ENV{ALIEN_INSTALL_TYPE}
 sub override {
   return $ENV{ALIEN_INSTALL_TYPE};
 }
 
 # Default download implementation; can be
 # replaced by specifying a different download
 # hook.  See Alien::Build::Plugin::Core::Download
 # for detailed implementation.
 sub download {
 
   my $response = fetch();
 
   if($response-&gt;{type} eq 'html' || $response-&gt;{type} eq 'dir_listing') {
     # decode will transform an HTML listing (html) or a FTP directory
     # listing (dir_listing) into a regular list
     $response = decode($response);
   }
 
   if($response-&gt;{type} eq 'list') {
 
     # prefer will filter bad entries in the list
     # and sort them so that the first one is
     # the one that we want
     $response = prefer($response);
 
     my $first_preferred = $res-&gt;{list}-&gt;[0];
 
     # prefer can sometimes infer the version from the
     # filename.
     if(defined $first_preferred-&gt;{version}) {
       # not a hook
       runtime_prop-&gt;{version} = $first_preferred-&gt;{version};
     }
 
     $response = fetch($first_preferred);
 
   }
 
   if($response-&gt;{type} eq 'file') {
     # not a hook
     write_file_to_disk $response;
   }
 
 }</code></pre><h2>DESCRIPTION</h2>
<p>This document explains how to write Alien::Build plugins using the Alien::Build::Plugin base class.</p> <h3>Writing plugins</h3>
<p>Plugins use Alien::Build::Plugin, which sets the appropriate base class, and provides you with the &quot;has&quot; property builder. &quot;has&quot; takes two arguments, the name of the property and the default value. (As with Moose and Moo, you should use a code reference to specify default values for non-string defaults). No <b>not</b> set this as your plugin's base class directly:</p>

<pre> use parent qw( Alien::Build::Plugin );  # wrong
 use Alien::Build::Plugin;               # right
</pre>
<p>The only method that you need to implement is &quot;init&quot;. From this method you can add hooks to change the behavior of the alienfile recipe. This is a very simple example of a probe hook, with the actual probe logic removed:</p>

<pre> sub init
 {
   my($self, $meta) = @_;
   $meta-&gt;register_hook(
     probe =&gt; sub {
       my($build) = @_;
       if( ... )
       {
         return 'system';
       }
       else
       {
         return 'share';
       }
     },
   );
 }
</pre>
<p>Hooks get the Alien::Build instance as their first argument, and depending on the hook may get additional arguments.</p> <h3>Modifying hooks</h3>
<p>You can also modify hooks using &quot;before_hook&quot;, &quot;around_hook&quot; and &quot;after_hook&quot;, similar to Moose modifiers:</p>

<pre> sub init
 {
   my($self, $meta) = @_;
 
   $meta-&gt;before_hook(
     build =&gt; sub {
       my($build) = @_;
       $build-&gt;log('this runs before the build');
     },
   );
 
   $meta-&gt;after_hook(
     build =&gt; sub {
       my($build) = @_;
       $build-&gt;log('this runs after the build');
     },
   );
 
   $meta-&gt;around_hook(
     build =&gt; sub {
       my $orig = shift;
 
       # around hooks are useful for setting environment variables
       local $ENV{CPPFLAGS} = '-I/foo/include';
 
       $orig-&gt;(@_);
     },
   );
 }
</pre> <h3>Testing plugins</h3>
<p>You can and should write tests for your plugin. The best way to do this is using Test::Alien::Build, which allows you to write an inline alienfile in your test. Here is an example:</p>

<pre> use Test::V0;
 use Test::Alien::Build;
 
 my $build = alienfile_ok q{
   use alienfile;
   plugin 'Build::MyPlugin' =&gt; (
     arg1 =&gt; 'override for arg1',
     arg2 =&gt; [ 'something', 'else' ],
   );
   ...
 };
 
 # you can interrogate $build, it is an instance of L&lt;Alien::Build&gt;.
 
 my $alien = alien_build_ok;
 
 # you can interrogate $alien, it is an instance of L&lt;Alien::Base&gt;.
</pre> <h3>Negotiator plugins</h3>
<p>A Negotiator plugin doesn't itself typically implement anything on its own, but picks the best plugin to achieve a particular goal.</p>
<p>The &quot;best&quot; plugin can in some cases vary depending on the platform or tools that are available. For example The download negotiator might choose to use the fetch plugin that relies on the command line &quot;curl&quot;, or it might choose the fetch plugin that relies on the Perl module HTTP::Tiny depending on the platform and what is already installed. (For either to be useful they have to support SSL).</p>
<p>The Negotiator plugin is by convention named something like &quot;Alien::Build::Plugin::*::Negotiate&quot;, but is typically invoked without the &quot;::Negotiate&quot; suffix. For example:</p>

<pre> plugin 'Download'; # is short for Alien::Build::Plugin::Download::Negotiator
</pre>
<p>Here is a simple example of a negotiator which picks &quot;curl&quot; if already installed and HTTP::Tiny otherwise. (The actual download plugin is a lot smarter and complicated than this, but this is a good simplified example).</p>

<pre> package Alien::Build::Plugin::Download::Negotiate;
 
 use strict;
 use warnings;
 use Alien::Build::Plugin;
 use File::Which qw( which );
 
 sub init
 {
   my($self, $meta) = @_;
 
   if(which('curl')) {
     $meta-&gt;apply_plugin('Fetch::Curl');
   } else {
     $meta-&gt;apply_plugin('Fetch::HTTPTiny');
   }
 }
</pre> <h3>Hooks</h3>
<p>The remainder of this document is a reference for the hooks that you can register. Generally speaking you can register any hook that you like, but some care must be taken as some hooks have default behavior that will be overridden when you register a hook. The hooks are presented in alphabetical order. The execution order is shown in the flowchart above (if you are browsing the HTML version of this document), or the Perlish pseudo code in the synopsis section.</p> <h2>HOOKS</h2> <h3>build hook</h3>
<pre> $meta-&gt;register_hook( build =&gt; sub {
   my($build) = @_;
   ...
 });
</pre>
<p>This does the main build of the alienized project and installs it into the staging area. The current directory is the build root. You need to run whatever tools are necessary for the project, and install them into &quot;$build-&quot;install_prop-&gt;{prefix}&gt; (&quot;%{.install.prefix}&quot;).</p> <h3>build_ffi hook</h3>
<pre> $meta-&gt;register_hook( build_ffi =&gt; sub {
   my($build) = @_;
   ...
 });
</pre>
<p>This is the same as build, except it fires only on a FFI build.</p> <h3>decode hook</h3>
<pre> $meta-&gt;register_hook( decode =&gt; sub {
   my($build, $res) = @_;
   ...
 }
</pre>
<p>This hook takes a response hash reference from the &quot;fetch&quot; hook above with a type of &quot;html&quot; or &quot;dir_listing&quot; and converts it into a response hash reference of type &quot;list&quot;. In short it takes an HTML or FTP file listing response from a fetch hook and converts it into a list of filenames and links that can be used by the prefer hook to choose the correct file to download. See the fetch hook for the specification of the input and response hash references.</p> <h3>check_digest hook</h3>
<pre> # implement the well known FOO-92 digest
 $meta-&gt;register_hook( check_digest =&gt; sub {
   my($build, $file, $algorithm, $digest) = @_;
   if($algorithm ne 'FOO92') {
     return 0;
   }
   my $actual = foo92_hex_digest($file);
   if($actual eq $digest) {
     return 1;
   } else {
     die &quot;Digest FOO92 does not match: got $actual, expected $digest&quot;;
   }
 });
</pre>
<p>This hook should check the given $file (the format is the same as used by the fetch hook) matches the given $digest using the given $algorithm. If the plugin does not support the given algorithm, then it should return a false value. If the digest does not match, it should throw an exception. If the digest matches, it should return a true value.</p> <h3>clean_install</h3>
<pre> $meta-&gt;register_hook( clean_install =&gt; sub {
   my($build) = @_;
 });
</pre>
<p>This hook allows you to remove files from the final install location before the files are installed by the installer layer (examples: Alien::Build::MM, Alien::Build::MB or App::af). This hook is not called by default, and must be enabled via the interface to the installer layer (example: &quot;clean_install&quot; in Alien::Build::MM).</p>
<p>This hook SHOULD NOT remove the &quot;_alien&quot; directory or its content from the install location.</p>
<p>The default implementation removes all the files EXCEPT the &quot;_alien&quot; directory and its content.</p> <h3>download hook</h3>
<pre> $meta-&gt;register_hook( download =&gt; sub {
   my($build) = @_;
   ...
 });
</pre>
<p>This hook is used to download from the internet the source. Either as an archive (like tar, zip, etc), or as a directory of files (&quot;git clone&quot;, etc). When the hook is called, the current working directory will be a new empty directory, so you can save the download to the current directory. If you store a single file in the directory, Alien::Build will assume that it is an archive, which will be processed by the extract hook. If you store multiple files, Alien::Build will assume the current directory is the source root. If no files are stored at all, an exception with an appropriate diagnostic will be thrown.</p>
<p><b>Note</b>: If you register this hook, then the fetch, decode and prefer hooks will NOT be called, unless you call them yourself from this hook.</p> <h3>extract hook</h3>
<pre> $meta-&gt;register_hook( extract =&gt; sub {
   my($build, $archive) = @_;
   ...
 });
</pre>
<p>This hook is used to extract an archive that has already been downloaded. Alien::Build already has plugins for the most common archive formats, so you will likely only need this to add support for new or novel archive formats. When this hook is called, the current working directory will be a new empty directory, so you can save the content of the archive to the current directory. If a single directory is written to the current directory, Alien::Build will assume that is the root directory of the package. If multiple files and/or directories are present, that will indicate that the current working directory is the root of the package. The logic typically handles correctly the default behavior for tar (where packages are typically extracted to a subdirectory) and for zip (where packages are typically extracted to the current directory).</p> <h3>fetch hook</h3>
<pre> package Alien::Build::Plugin::MyPlugin;
 
 use strict;
 use warnings;
 use Alien::Build::Plugin;
 use Carp ();
 
 has '+url' =&gt; sub { Carp::croak &quot;url is required property&quot; };
 
 sub init
 {
   my($self, $meta) = @_;
 
   $meta-&gt;register_hook( fetch =&gt; sub {
     my($build, $url, %options) = @_;
     ...
   }
 }
 
 1;
</pre>
<p>Used to fetch a resource. The first time it will be called without an argument (or with $url set to &quot;undef&quot;, so the configuration used to find the resource should be specified by the plugin's properties. On subsequent calls the first argument will be a URL.</p>
<p>The %options hash may contain these options:</p>
<dl> 
<dt>http_headers</dt> 
<dd>HTTP request headers, if an appropriate protocol is being used. The headers are provided as an array reference of key/value pairs, which allows for duplicate header keys with multiple values. <p>If a non-HTTP protocol is used, or if the plugin cannot otherwise send HTTP request headers, the plugin SHOULD issue a warning using the &quot;$build-&gt;log&quot; method, but because this option wasn't part of the original spec, the plugin MAY no issue that warning while ignoring it.</p> </dd>
</dl>
<p>Note that versions of Alien::Build prior to 2.39 did not pass the options hash into the fetch plugin.</p>
<p>Normally the first fetch will be to either a file or a directory listing. If it is a file then the content should be returned as a hash reference with the following keys:</p>

<pre> # content of file stored in Perl
 return {
   type     =&gt; 'file',
   filename =&gt; $filename,
   content  =&gt; $content,
   version  =&gt; $version,  # optional, if known
   protocol =&gt; $protocol, # AB 2.60 optional, but recommended
 };
 
 # content of file stored in the filesystem
 return {
   type     =&gt; 'file',
   filename =&gt; $filename,
   path     =&gt; $path,     # full file system path to file
   version  =&gt; $version,  # optional, if known
   tmp      =&gt; $tmp,      # optional
   protocol =&gt; $protocol, # AB 2.60 optional, but recommended
 };
</pre>
<p>$tmp if set will indicate if the file is temporary or not, and can be used by Alien::Build to save a copy in some cases. The default is true, so Alien::Build assumes the file or directory is temporary if you don't tell it otherwise. Probably the most common situation when you would set &quot;tmp&quot; to false, is when the file is bundled inside the Alien distribution. See Alien::Build::Plugin::Fetch::Local for example.</p>
<p>If the URL points to a directory listing you should return it as either a hash reference containing a list of files:</p>

<pre> return {
   type =&gt; 'list',
   list =&gt; [
     # filename: each filename should be just the
     #   filename portion, no path or url.
     # url: each url should be the complete url
     #   needed to fetch the file.
     # version: OPTIONAL, may be provided by some fetch or prefer
     { filename =&gt; $filename1, url =&gt; $url1, version =&gt; $version1 },
     { filename =&gt; $filename2, url =&gt; $url2, version =&gt; $version2 },
   ],
   protocol =&gt; $protocol, # AB 2.60 optional, but recommended
 };
</pre>
<p>or if the listing is in HTML format as a hash reference containing the HTML information:</p>

<pre> return {
   type =&gt; 'html',
   charset  =&gt; $charset, # optional
   base     =&gt; $base,    # the base URL: used for computing relative URLs
   content  =&gt; $content, # the HTML content
   protocol =&gt; $protocol, # optional, but recommended
 };
</pre>
<p>or a directory listing (usually produced by an FTP servers) as a hash reference:</p>

<pre> return {
   type     =&gt; 'dir_listing',
   base     =&gt; $base,
   content  =&gt; $content,
   protocol =&gt; $protocol, # AB 2.60 optional, but recommended
 };
</pre>
<p>[version 2.60]</p>
<p>For all of these responses $protocol is optional, since it was not part of the original spec, however it is strongly recommended that you include this field, because future versions of Alien::Build will use this to determine if a file was downloaded securely (that is via a secure protocol such as SSL).</p>
<p>Some plugins (like decode plugins ) trans late a file hash from one type to another, they should maintain the $protocol from the old to the new representation of the file.</p> <h3>gather_ffi hook</h3>
<pre> $meta-&gt;register_hook( gather_ffi =&gt; sub {
   my($build) = @_;
   $build-&gt;runtime_prop-&gt;{cflags}  = ...;
   $build-&gt;runtime_prop-&gt;{libs}    = ...;
   $build-&gt;runtime_prop-&gt;{version} = ...;
 });
</pre>
<p>This hook is called for a FFI build to determine the properties necessary for using the library or tool. These properties should be stored in the runtime_prop hash as shown above. Typical properties that are needed for libraries are cflags and libs. If at all possible you should also try to determine the version of the library or tool.</p> <h3>gather_share hook</h3>
<pre> $meta-&gt;register_hook( gather_share =&gt; sub {
   my($build) = @_;
   $build-&gt;runtime_prop-&gt;{cflags}  = ...;
   $build-&gt;runtime_prop-&gt;{libs}    = ...;
   $build-&gt;runtime_prop-&gt;{version} = ...;
 });
</pre>
<p>This hook is called for a share install to determine the properties necessary for using the library or tool. These properties should be stored in the runtime_prop hash as shown above. Typical properties that are needed for libraries are cflags and libs. If at all possible you should also try to determine the version of the library or tool.</p> <h3>gather_system hook</h3>
<pre> $meta-&gt;register_hook( gather_system =&gt; sub {
   my($build) = @_;
   $build-&gt;runtime_prop-&gt;{cflags}  = ...;
   $build-&gt;runtime_prop-&gt;{libs}    = ...;
   $build-&gt;runtime_prop-&gt;{version} = ...;
 });
</pre>
<p>This hook is called for a system install to determine the properties necessary for using the library or tool. These properties should be stored in the runtime_prop hash as shown above. Typical properties that are needed for libraries are cflags and libs. If at all possible you should also try to determine the version of the library or tool.</p> <h3>override hook</h3>
<pre> $meta-&gt;register_hook( override =&gt; sub {
   my($build) = @_;
   return $ENV{ALIEN_INSTALL_TYPE} || '';
 });
</pre>
<p>This allows you to alter the override logic. It should return one of &quot;share&quot;, &quot;system&quot;, &quot;default&quot; or ''. The default implementation is shown above. Alien::Build::Plugin::Probe::Override and Alien::Build::Plugin::Probe::OverrideCI are examples of how you can use this hook.</p> <h3>patch hook</h3>
<pre> $meta-&gt;register_hook( patch =&gt; sub {
   my($build) = @_;
   ...
 });
</pre>
<p>This hook is completely optional. If registered, it will be triggered after extraction and before build. It allows you to apply any patches or make any modifications to the source if they are necessary.</p> <h3>patch_ffi hook</h3>
<pre> $meta-&gt;register_hook( patch_ffi =&gt; sub {
   my($build) = @_;
   ...
 });
</pre>
<p>This hook is exactly like the patch hook, except it fires only on an FFI build.</p> <h3>prefer hook</h3>
<pre> $meta-&gt;register_hook( prefer =&gt; sub {
   my($build, $res) = @_;
   return {
     type =&gt; 'list',
     list =&gt; [sort @{ $res-&gt;{list} }],
   };
 }
</pre>
<p>This hook sorts candidates from a listing generated from either the &quot;fetch&quot; or &quot;decode&quot; hooks. It should return a new list hash reference with the candidates sorted from best to worst. It may also remove candidates that are totally unacceptable.</p> <h3>probe hook</h3>
<pre> $meta-&gt;register_hook( probe =&gt; sub {
   my($build) = @_;
   return 'system' if ...; # system install
   return 'share';         # otherwise
 });
 
 $meta-&gt;register_hook( probe =&gt; [ $command ] );
</pre>
<p>This hook should return the string &quot;system&quot; if the operating system provides the library or tool. It should return &quot;share&quot; otherwise.</p>
<p>You can also use a command that returns true when the tool or library is available. For example for use with &quot;pkg-config&quot;:</p>

<pre> $meta-&gt;register_hook( probe =&gt;
   [ '%{pkgconf} --exists libfoo' ] );
</pre>
<p>Or if you needed a minimum version:</p>

<pre> $meta-&gt;register_hook( probe =&gt;
   [ '%{pkgconf} --atleast-version=1.00 libfoo' ] );
</pre>
<p>Note that this hook SHOULD NOT gather system properties, such as cflags, libs, versions, etc, because the probe hook will be skipped in the event the environment variable &quot;ALIEN_INSTALL_TYPE&quot; is set. The detection of these properties should instead be done by the gather_system hook.</p>
<p>Multiple probe hooks can be given. These will be used in sequence, stopping at the first that detects a system installation.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>Alien::Build::Manual</dt> 
<dd>Other Alien::Build manuals.</dd>
</dl> <h2>AUTHOR</h2>
<p>Author: Graham Ollis &lt;plicease@cpan.org&gt;</p>
<p>Contributors:</p>
<p>Diab Jerius (DJERIUS)</p>
<p>Roy Storey (KIWIROY)</p>
<p>Ilya Pavlov</p>
<p>David Mertens (run4flat)</p>
<p>Mark Nunberg (mordy, mnunberg)</p>
<p>Christian Walde (Mithaldu)</p>
<p>Brian Wightman (MidLifeXis)</p>
<p>Zaki Mughal (zmughal)</p>
<p>mohawk (mohawk2, ETJ)</p>
<p>Vikas N Kumar (vikasnkumar)</p>
<p>Flavio Poletti (polettix)</p>
<p>Salvador Fandiño (salva)</p>
<p>Gianni Ceccarelli (dakkar)</p>
<p>Pavel Shaydo (zwon, trinitum)</p>
<p>Kang-min Liu (劉康民, gugod)</p>
<p>Nicholas Shipp (nshp)</p>
<p>Juan Julián Merelo Guervós (JJ)</p>
<p>Joel Berger (JBERGER)</p>
<p>Petr Písař (ppisar)</p>
<p>Lance Wicks (LANCEW)</p>
<p>Ahmad Fatoum (a3f, ATHREEF)</p>
<p>José Joaquín Atria (JJATRIA)</p>
<p>Duke Leto (LETO)</p>
<p>Shoichi Kaji (SKAJI)</p>
<p>Shawn Laffan (SLAFFAN)</p>
<p>Paul Evans (leonerd, PEVANS)</p>
<p>Håkon Hægland (hakonhagland, HAKONH)</p>
<p>nick nauwelaerts (INPHOBIA)</p>
<p>Florian Weimer</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011-2022 by Graham Ollis.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
