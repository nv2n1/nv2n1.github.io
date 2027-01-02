---
title: "Debbugs::Common(3)"
name: "debbugs-common"
section: "3"
letter: "d"
url: "/docs/linux/man/3-debbugs-common/"
description: "Debbugs::Common – Common routines for all of Debbugs"
---

<p>Debbugs::Common -- Common routines for all of Debbugs</p> <h2>SYNOPSIS</h2>
<pre><code>use Debbugs::Common qw(:url :html);</code></pre><h2>DESCRIPTION</h2>
<p>This module is a replacement for the general parts of errorlib.pl. subroutines in errorlib.pl will be gradually phased out and replaced with equivalent (or better) functionality here.</p>  <h2>UTILITIES</h2>
<p>The following functions are exported by the &quot;:util&quot; tag</p> <h3>getbugcomponent</h3>
<pre>     my $file = getbugcomponent($bug_number,$extension,$location)
</pre>
<p>Returns the path to the bug file in location $location, bug number $bugnumber and extension $extension</p> <h3>getbuglocation</h3>
<pre>     getbuglocation($bug_number,$extension)
</pre>
<p>Returns the the location in which a particular bug exists; valid locations returned currently are archive, db-h, or db. If the bug does not exist, returns undef.</p> <h3>getlocationpath</h3>
<pre>     getlocationpath($location)
</pre>
<p>Returns the path to a specific location</p> <h3>get_hashname</h3>
<pre>     get_hashname
</pre>
<p>Returns the hash of the bug which is the location within the archive</p> <h3>buglog</h3>
<pre>     buglog($bugnum);
</pre>
<p>Returns the path to the logfile corresponding to the bug.</p>
<p>Returns undef if the bug does not exist.</p> <h3>bug_status</h3>
<pre>     bug_status($bugnum)
</pre>
<p>Returns the path to the summary file corresponding to the bug.</p>
<p>Returns undef if the bug does not exist.</p> <h3>appendfile</h3>
<pre>     appendfile($file,'data','to','append');
</pre>
<p>Opens a file for appending and writes data to it.</p> <h3>overwritefile</h3>
<pre>     ovewritefile($file,'data','to','append');
</pre>
<p>Opens file.new, writes data to it, then moves file.new to file.</p> <h3>open_compressed_file</h3>
<pre>     my $fh = open_compressed_file('foo.gz') or
          die &quot;Unable to open compressed file: $!&quot;;
</pre>
<p>Opens a file; if the file ends in .gz, .xz, or .bz2, the appropriate decompression program is forked and output from it is read.</p>
<p>This routine by default opens the file with UTF-8 encoding; if you want some other encoding, specify it with the second option.</p> <h3>getparsedaddrs</h3>
<pre>     my $address = getparsedaddrs($address);
     my @address = getparsedaddrs($address);
</pre>
<p>Returns the output from Mail::Address-&gt;parse, or the cached output if this address has been parsed before. In SCALAR context returns the first address parsed.</p> <h3>getmaintainers</h3>
<pre>     my $maintainer = getmaintainers()-&gt;{debbugs}
</pre>
<p>Returns a hashref of package =&gt; maintainer pairs.</p> <h3>getmaintainers_reverse</h3>
<pre>     my @packages = @{getmaintainers_reverse-&gt;{'don@debian.org'}||[]};
</pre>
<p>Returns a hashref of maintainer =&gt; [qw(list of packages)] pairs.</p> <h3>package_maintainer</h3>
<pre>     my @s = package_maintainer(source =&gt; [qw(foo bar baz)],
                                binary =&gt; [qw(bleh blah)],
                               );
</pre>
<dl> 
<dt>source -- scalar or arrayref of source package names to return maintainers for, defaults to the empty arrayref.</dt> 
 
<dt>binary -- scalar or arrayref of binary package names to return maintainers for; automatically returns source package maintainer if the package name starts with 'src:', defaults to the empty arrayref.</dt> 
 
<dt>reverse -- whether to return the source/binary packages a maintainer maintains instead</dt> 
 
<dt>rehash -- whether to reread the maintainer and source maintainer files; defaults to 0</dt> 

</dl> <h3>getpseudodesc</h3>
<pre>     my $pseudopkgdesc = getpseudodesc(...);
</pre>
<p>Returns the entry for a pseudo package from the $config{pseudo_desc_file}. In cases where pseudo_desc_file is not defined, returns an empty arrayref.</p>
<p>This function can be used to see if a particular package is a pseudopackage or not.</p> <h3>sort_versions</h3>
<pre>     sort_versions('1.0-2','1.1-2');
</pre>
<p>Sorts versions using AptPkg::Versions::compare if it is available, or Debbugs::Versions::Dpkg::vercmp if it isn't.</p> <h2>DATE</h2>
<pre>    my $english = secs_to_english($seconds);
    my ($days,$english) = secs_to_english($seconds);
</pre>
<p>XXX This should probably be changed to use Date::Calc</p> <h2>LOCK</h2>
<p>These functions are exported with the :lock tag</p> <h3>filelock</h3>
<pre>     filelock($lockfile);
     filelock($lockfile,$locks);
</pre>
<p>FLOCKs the passed file. Use unfilelock to unlock it.</p>
<p>Can be passed an optional $locks hashref, which is used to track which files are locked (and how many times they have been locked) to allow for cooperative locking.</p> <h3>simple_filelock</h3>
<pre>    my ($fh,$t_lockfile,$errors) =
        simple_filelock($lockfile,$count,$wait);
</pre>
<p>Does a flock of lockfile. If $count is zero, does a blocking lock. Otherwise, does a non-blocking lock $count times, waiting $wait seconds in between.</p>
<p>In list context, returns the lockfile filehandle, lockfile name, and any errors which occured.</p>
<p>When the lockfile filehandle is undef, locking failed.</p>
<p>These lockfiles must be unlocked manually at process end.</p> <h3>simple_unlockfile</h3>
<pre>     simple_unlockfile($fh,$lockfile);
</pre> <h3>unfilelock</h3>
<pre>     unfilelock()
     unfilelock($locks);
</pre>
<p>Unlocks the file most recently locked.</p>
<p>Note that it is not currently possible to unlock a specific file locked with filelock.</p> <h3>lockpid</h3>
<pre>      lockpid('/path/to/pidfile');
</pre>
<p>Creates a pidfile '/path/to/pidfile' if one doesn't exist or if the pid in the file does not respond to kill 0.</p>
<p>Returns 1 on success, false on failure; dies on unusual errors.</p> <h3>checkpid</h3>
<pre>     checkpid('/path/to/pidfile');
</pre>
<p>Checks a pid file and determines if the process listed in the pidfile is still running. Returns the pid if it is, 0 if it isn't running, and undef if the pidfile doesn't exist or cannot be read.</p> <h2>QUIT</h2>
<p>These functions are exported with the :quit tag.</p> <h3>quit</h3>
<pre>     quit()
</pre>
<p>Exits the program by calling die.</p>
<p>Usage of quit is deprecated; just call die instead.</p> <h2>MISC</h2>
<p>These functions are exported with the :misc tag</p> <h3>make_list</h3>
<pre>     LIST = make_list(@_);
</pre>
<p>Turns a scalar or an arrayref into a list; expands a list of arrayrefs into a list.</p>
<p>That is, make_list([qw(a b c)]); returns qw(a b c); make_list([qw(a b)],[qw(c d)] returns qw(a b c d);</p> <h3>english_join</h3>
<pre>     print english_join(list =&gt; \@list);
     print english_join(\@list);
</pre>
<p>Joins list properly to make an english phrase.</p>
<dl> 
<dt>normal -- how to separate most values; defaults to ', '</dt> 
 
<dt>last -- how to separate the last two values; defaults to ', and '</dt> 
 
<dt>only_two -- how to separate only two values; defaults to ' and '</dt> 
 
<dt>list -- ARRAYREF values to join; if the first argument is an ARRAYREF, it's assumed to be the list of values to join</dt> 

</dl>
<p>In cases where &quot;list&quot; is empty, returns ''; when there is only one element, returns that element.</p> <h3>globify_scalar</h3>
<pre>     my $handle = globify_scalar(\$foo);
</pre>
<p>if $foo isn't already a glob or a globref, turn it into one using IO::Scalar. Gives a new handle to /dev/null if $foo isn't defined.</p>
<p>Will carp if given a scalar which isn't a scalarref or a glob (or globref), and return /dev/null. May return undef if IO::Scalar or IO::File fails. (Check $!)</p>
<p>The scalar will fill with octets, not perl's internal encoding, so you must use <b>decode_utf8()</b> after on the scalar, and <b>encode_utf8()</b> on it before. This appears to be a bug in the underlying modules.</p> <h3><b>cleanup_eval_fail()</b></h3>
<pre>     print &quot;Something failed with: &quot;.cleanup_eval_fail($@);
</pre>
<p>Does various bits of cleanup on the failure message from an eval (or any other die message)</p>
<p>Takes at most two options; the first is the actual failure message (usually $@ and defaults to $@), the second is the debug level (defaults to $DEBUG).</p>
<p>If debug is non-zero, the code at which the failure occured is output.</p> <h3>hash_slice</h3>
<pre>     hash_slice(%hash,qw(key1 key2 key3))
</pre>
<p>For each key, returns matching values and keys of the hash if they exist</p>
