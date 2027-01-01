---
title: "CPANPLUS::Internals::Utils(3)"
name: "cpanplus-internals-utils"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpanplus-internals-utils/"
description: "CPANPLUS::Internals::Utils – convenience functions for CPANPLUS"
---

<p>CPANPLUS::Internals::Utils – convenience functions for CPANPLUS</p> <h2>SYNOPSIS</h2>
<pre><code>    my $bool = $cb-&gt;_mkdir( dir =&gt; 'blah' );
    my $bool = $cb-&gt;_chdir( dir =&gt; 'blah' );
    my $bool = $cb-&gt;_rmdir( dir =&gt; 'blah' );
    my $bool = $cb-&gt;_move( from =&gt; '/some/file', to =&gt; '/other/file' );
    my $bool = $cb-&gt;_move( from =&gt; '/some/dir',  to =&gt; '/other/dir' );
    my $cont = $cb-&gt;_get_file_contents( file =&gt; '/path/to/file' );
    my $version = $cb-&gt;_perl_version( perl =&gt; $^X );</code></pre><h2>DESCRIPTION</h2>
<p>&quot;CPANPLUS::Internals::Utils&quot; holds a few convenience functions for CPANPLUS libraries.</p> <h2>METHODS</h2> <h3>$cb-&gt;_mkdir( dir =&gt; '/some/dir' )</h3>
<p>&quot;_mkdir&quot; creates a full path to a directory.</p>
<p>Returns true on success, false on failure.</p> <h3>$cb-&gt;_chdir( dir =&gt; '/some/dir' )</h3>
<p>&quot;_chdir&quot; changes directory to a dir.</p>
<p>Returns true on success, false on failure.</p> <h3>$cb-&gt;_rmdir( dir =&gt; '/some/dir' );</h3>
<p>Removes a directory completely, even if it is non-empty.</p>
<p>Returns true on success, false on failure.</p> <h3>$cb-&gt;_perl_version ( perl =&gt; 'some/perl/binary' );</h3>
<p>&quot;_perl_version&quot; returns the version of a certain perl binary. It does this by actually running a command.</p>
<p>Returns the perl version on success and false on failure.</p> <h3>$cb-&gt;_version_to_number( version =&gt; $version );</h3>
<p>Returns a proper module version, or '0.0' if none was available.</p> <h3>$cb-&gt;_whoami</h3>
<p>Returns the name of the subroutine you're currently in.</p> <h3>_get_file_contents( file =&gt; $file );</h3>
<p>Returns the contents of a file</p> <h3>$cb-&gt;_move( from =&gt; $file|$dir, to =&gt; $target );</h3>
<p>Moves a file or directory to the target.</p>
<p>Returns true on success, false on failure.</p> <h3>$cb-&gt;_copy( from =&gt; $file|$dir, to =&gt; $target );</h3>
<p>Moves a file or directory to the target.</p>
<p>Returns true on success, false on failure.</p> <h3>$cb-&gt;_mode_plus_w( file =&gt; '/path/to/file' );</h3>
<p>Sets the +w bit for the file.</p>
<p>Returns true on success, false on failure.</p> <h3>$uri = $cb-&gt;_host_to_uri( scheme =&gt; SCHEME, host =&gt; HOST, path =&gt; PATH );</h3>
<p>Turns a CPANPLUS::Config style &quot;host&quot; entry into an URI string.</p>
<p>Returns the uri on success, and false on failure</p> <h3>$cb-&gt;_vcmp( VERSION, VERSION );</h3>
<p>Normalizes the versions passed and does a '&lt;=&gt;' on them, returning the result.</p> <h3>$cb-&gt;_home_dir</h3>
<p>Returns the user's homedir, or &quot;cwd&quot; if it could not be found</p> <h3>$path = $cb-&gt;_safe_path( path =&gt; $path );</h3>
<p>Returns a path that's safe to us on Win32 and VMS.</p>
<p>Only cleans up the path on Win32 if the path exists.</p>
<p>On VMS, it encodes dots to _ using &quot;VMS::Filespec::vmsify&quot;</p> <h3>($pkg, $version, $ext) = $cb-&gt;_split_package_string( package =&gt; PACKAGE_STRING );</h3>
<p>Splits the name of a CPAN package string up into its package, version and extension parts.</p>
<p>For example, &quot;Foo-Bar-1.2.tar.gz&quot; would return the following parts:</p>

<pre>    Package:    Foo-Bar
    Version:    1.2
    Extension:  tar.gz
</pre>
