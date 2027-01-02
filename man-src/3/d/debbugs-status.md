---
title: "Debbugs::Status(3)"
name: "debbugs-status"
section: "3"
letter: "d"
url: "/docs/linux/man/3-debbugs-status/"
description: "Debbugs::Status – Routines for dealing with summary and status files"
---

<p>Debbugs::Status -- Routines for dealing with summary and status files</p> <h2>SYNOPSIS</h2>
<pre><code>use Debbugs::Status;</code></pre><h2>DESCRIPTION</h2>
<p>This module is a replacement for the parts of errorlib.pl which write and read status and summary files.</p>
<p>It also contains generic routines for returning information about the status of a particular bug</p> <h2>FUNCTIONS</h2> <h3>readbug</h3>
<pre>     readbug($bug_num,$location)
     readbug($bug_num)
</pre>
<p>Reads a summary file from the archive given a bug number and a bug location. Valid locations are those understood by &quot;getbugcomponent&quot;</p> <h3>read_bug</h3>
<pre>     read_bug(bug =&gt; $bug_num,
              location =&gt; 'archive',
             );
     read_bug(summary =&gt; 'path/to/bugnum.summary');
     read_bug($bug_num);
</pre>
<p>A more complete function than readbug; it enables you to pass a full path to the summary file instead of the bug number and/or location.</p>
<p><i>Options</i></p>
<dl> 
<dt>bug -- the bug number</dt> 
 
<dt>location -- optional location which is passed to getbugcomponent</dt> 
 
<dt>summary -- complete path to the .summary file which will be read</dt> 
 
<dt>lock -- whether to obtain a lock for the bug to prevent something modifying it while the bug has been read. You <b>must</b> call &quot;unfilelock();&quot; if something not undef is returned from read_bug.</dt> 
 
<dt>locks -- hashref of already obtained locks; incremented as new locks are needed, and decremented as locks are released on particular files.</dt> 

</dl>
<p>One of &quot;bug&quot; or &quot;summary&quot; must be passed. This function will return undef on failure, and will die if improper arguments are passed.</p> <h3>split_status_fields</h3>
<pre>     my @data = split_status_fields(@data);
</pre>
<p>Splits splittable status fields (like package, tags, blocks, blockedby, etc.) into arrayrefs (use make_list on these). Keeps the passed @data intact using dclone.</p>
<p>In scalar context, returns only the first element of @data.</p> <h3>join_status_fields</h3>
<pre>     my @data = join_status_fields(@data);
</pre>
<p>Handles joining the splitable status fields. (Basically, the inverse of split_status_fields.</p>
<p>Primarily called from makestatus, but may be useful for other functions after calling split_status_fields (or for legacy functions if we transition to split fields by default).</p> <h3>lockreadbug</h3>
<pre>     lockreadbug($bug_num,$location)
</pre>
<p>Performs a filelock, then reads the bug; the bug is unlocked if the return is undefined, otherwise, you need to call unfilelock or unlockwritebug.</p>
<p>See readbug above for information on what this returns</p> <h3>lockreadbugmerge</h3>
<pre>     my ($locks, $data) = lockreadbugmerge($bug_num,$location);
</pre>
<p>Performs a filelock, then reads the bug. If the bug is merged, locks the merge lock. Returns a list of the number of locks and the bug data.</p> <h3>lock_read_all_merged_bugs</h3>
<pre>     my ($locks,@bug_data) = lock_read_all_merged_bugs($bug_num,$location);
</pre>
<p>Performs a filelock, then reads the bug passed. If the bug is merged, locks the merge lock, then reads and locks all of the other merged bugs. Returns a list of the number of locks and the bug data for all of the merged bugs.</p>
<p>Will also return undef if any of the merged bugs failed to be read, even if all of the others were read properly.</p> <h3>new_bug</h3>
<pre>        my $new_bug_num = new_bug(copy =&gt; $data-&gt;{bug_num});
</pre>
<p>Creates a new bug and returns the new bug number upon success.</p>
<p>Dies upon failures.</p> <h3>makestatus</h3>
<pre>     my $content = makestatus($status,$version)
     my $content = makestatus($status);
</pre>
<p>Creates the content for a status file based on the $status hashref passed.</p>
<p>Really only useful for writebug</p>
<p>Currently defaults to version 2 (non-encoded rfc1522 names) but will eventually default to version 3. If you care, you should specify a version.</p> <h3>writebug</h3>
<pre>     writebug($bug_num,$status,$location,$minversion,$disablebughook)
</pre>
<p>Writes the bug status and summary files out.</p>
<p>Skips writing out a status file if minversion is 2</p>
<p>Does not call bughook if disablebughook is true.</p> <h3>unlockwritebug</h3>
<pre>     unlockwritebug($bug_num,$status,$location,$minversion,$disablebughook);
</pre>
<p>Writes a bug, then calls unfilelock; see writebug for what these options mean.</p> <h2>VERSIONS</h2>
<p>The following functions are exported with the :versions tag</p> <h3>addfoundversions</h3>
<pre>     addfoundversions($status,$package,$version,$isbinary);
</pre>
<p>All use of this should be phased out in favor of Debbugs::Control::fixed/found</p> <h3>removefoundversions</h3>
<pre>     removefoundversions($data,$package,$versiontoremove)
</pre>
<p>Removes found versions from $data</p>
<p>If a version is fully qualified (contains /) only versions matching exactly are removed. Otherwise, all versions matching the version number are removed.</p>
<p>Currently $package and $isbinary are entirely ignored, but accepted for backwards compatibility.</p> <h3>splitpackages</h3>
<pre>     splitpackages($pkgs)
</pre>
<p>Split a package string from the status file into a list of package names.</p> <h3>bug_archiveable</h3>
<pre>     bug_archiveable(bug =&gt; $bug_num);
</pre>
<p>Options</p>
<dl> 
<dt>bug -- bug number (required)</dt> 
 
<dt>status -- Status hashref returned by read_bug or get_bug_status (optional)</dt> 
 
<dt>version -- Debbugs::Version information (optional)</dt> 
 
<dt>days_until -- return days until the bug can be archived</dt> 

</dl>
<p>Returns 1 if the bug can be archived Returns 0 if the bug cannot be archived</p>
<p>If days_until is true, returns the number of days until the bug can be archived, -1 if it cannot be archived. 0 means that the bug can be archived the next time the archiver runs.</p>
<p>Returns undef on failure.</p> <h3>get_bug_status</h3>
<pre>     my $status = get_bug_status(bug =&gt; $nnn);
     my $status = get_bug_status($bug_num)
</pre>
<p><i>Options</i></p>
<dl> 
<dt>bug -- scalar bug number</dt> 
 
<dt>status -- optional hashref of bug status as returned by readbug (can be passed to avoid rereading the bug information)</dt> 
 
<dt>bug_index -- optional tied index of bug status infomration; currently not correctly implemented.</dt> 
 
<dt>version -- optional version(s) to check package status at</dt> 
 
<dt>dist -- optional distribution(s) to check package status at</dt> 
 
<dt>arch -- optional architecture(s) to check package status at</dt> 
 
<dt>bugusertags -- optional hashref of bugusertags</dt> 
 
<dt>sourceversion -- optional arrayref of source/version; overrides dist, arch, and version. [The entries in this array must be in the &quot;source/version&quot; format.] Eventually this can be used to for caching.</dt> 
 
<dt>indicatesource -- if true, indicate which source packages this bug could belong to (or does belong to in the case of bugs assigned to a source package). Defaults to true.</dt> 

</dl>
<p>Note: Currently the version information is cached; this needs to be changed before using this function in long lived programs.</p>
<p><i>Returns</i></p>
<p>Currently returns a hashref of status with the following keys.</p>
<dl> 
<dt>id -- bug number</dt> 
 
<dt>bug_num -- duplicate of id</dt> 
 
<dt>keywords -- tags set on the bug, including usertags if bugusertags passed.</dt> 
 
<dt>tags -- duplicate of keywords</dt> 
 
<dt>package -- name of package that the bug is assigned to</dt> 
 
<dt>severity -- severity of the bug</dt> 
 
<dt>pending -- pending state of the bug; one of following possible values; values listed later have precedence if multiple conditions are satisifed:</dt> 

</dl> <dl> 
<dt>pending -- default state</dt> 
 
<dt>forwarded -- bug has been forwarded</dt> 
 
<dt>pending-fixed -- bug is tagged pending</dt> 
 
<dt>fixed -- bug is tagged fixed</dt> 
 
<dt>absent -- bug does not apply to this distribution/architecture</dt> 
 
<dt>done -- bug is resolved in this distribution/architecture</dt> 

</dl> 
<dl> 
<dt>location -- db-h or archive; the location in the filesystem</dt> 
 
<dt>subject -- title of the bug</dt> 
 
<dt>last_modified -- epoch that the bug was last modified</dt> 
 
<dt>date -- epoch that the bug was filed</dt> 
 
<dt>originator -- bug reporter</dt> 
 
<dt>log_modified -- epoch that the log file was last modified</dt> 
 
<dt>msgid -- Message id of the original bug report</dt> 

</dl>
<p>Other key/value pairs are returned but are not currently documented here.</p> <h3>bug_presence</h3>
<pre>     my $precence = bug_presence(bug =&gt; nnn,
                                 ...
                                );
</pre>
<p>Returns 'found', 'absent', 'fixed' or undef based on whether the bug is found, absent, fixed, or no information is available in the distribution (dist) and/or architecture (arch) specified.</p>
<p><i>Options</i></p>
<dl> 
<dt>bug -- scalar bug number</dt> 
 
<dt>status -- optional hashref of bug status as returned by readbug (can be passed to avoid rereading the bug information)</dt> 
 
<dt>bug_index -- optional tied index of bug status infomration; currently not correctly implemented.</dt> 
 
<dt>version -- optional version to check package status at</dt> 
 
<dt>dist -- optional distribution to check package status at</dt> 
 
<dt>arch -- optional architecture to check package status at</dt> 
 
<dt>sourceversion -- optional arrayref of source/version; overrides dist, arch, and version. [The entries in this array must be in the &quot;source/version&quot; format.] Eventually this can be used to for caching.</dt> 

</dl> <h3>max_buggy</h3>
<pre>     max_buggy()
</pre>
<p><i>Options</i></p>
<dl> 
<dt>bug -- scalar bug number</dt> 
 
<dt>sourceversion -- optional arrayref of source/version; overrides dist, arch, and version. [The entries in this array must be in the &quot;source/version&quot; format.] Eventually this can be used to for caching.</dt> 

</dl>
<p>Note: Currently the version information is cached; this needs to be changed before using this function in long lived programs.</p> <h3>buggy</h3>
<pre>     buggy(bug =&gt; nnn,
           found =&gt; \@found,
           fixed =&gt; \@fixed,
           package =&gt; 'foo',
           version =&gt; '1.0',
          );
</pre>
<p>Returns the output of Debbugs::Versions::buggy for a particular package, version and found/fixed set. Automatically turns found, fixed and version into source/version strings.</p>
<p>Caching can be had by using the version_cache, but no attempt to check to see if the on disk information is more recent than the cache is made. [This will need to be fixed for long-lived processes.]</p> <h2>indexdb</h2> <h3>generate_index_db_line</h3>
<pre>        my $data = read_bug(bug =&gt; $bug,
                            location =&gt; $initialdir);
        # generate_index_db_line hasn't been written yet at all.
        my $line = generate_index_db_line($data);
</pre>
<p>Returns a line for a bug suitable to be written out to index.db.</p>
