---
title: "Lintian::Group(3)"
name: "lintian-group"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lintian-group/"
description: "Lintian::Group – A group of objects that Lintian can process"
---

<p>Lintian::Group -- A group of objects that Lintian can process</p> <h2>SYNOPSIS</h2>
<pre><code> use Lintian::Group;
 my $group = Lintian::Group-&gt;new('lintian_2.5.0_i386.changes');</code></pre><h2>DESCRIPTION</h2>
<p>Instances of this perl class are sets of processables. It allows at most one source and one changes or buildinfo package per set, but multiple binary packages (provided that the binary is not already in the set).</p> <h2>METHODS</h2>
<dl> 
<dt>$group-&gt;pooldir</dt> 
<dd>Returns or sets the pool directory used by this group.</dd> 
<dt>$group-&gt;source_name</dt> 
 
<dt>$group-&gt;source_version</dt> 
 
<dt>$group-&gt;binary</dt> 
<dd>Returns a hash reference to the binary processables in this group.</dd> 
<dt>$group-&gt;buildinfo</dt> 
<dd>Returns the buildinfo processable in this group.</dd> 
<dt>$group-&gt;changes</dt> 
<dd>Returns the changes processable in this group.</dd> 
<dt>$group-&gt;source</dt> 
<dd>Returns the source processable in this group.</dd> 
<dt>$group-&gt;udeb</dt> 
<dd>Returns a hash reference to the udeb processables in this group.</dd> 
<dt>jobs</dt> 
<dd>Returns or sets the max number of jobs to be processed in parallel. <p>If the limit is 0, then there is no limit for the number of parallel jobs.</p> </dd> 
<dt>processing_start</dt> 
 
<dt>processing_end</dt> 
 
<dt>cache</dt> 
<dd>Cache for some items.</dd> 
<dt>profile</dt> 
<dd>Hash with active jobs.</dd> 
<dt>&quot;saved_direct_dependencies&quot;</dt> 
 
<dt>&quot;saved_direct_reliants&quot;</dt> 
 
<dt>$group-&gt;name</dt> 
<dd>Returns a unique identifier for the group based on source and version.</dd> 
<dt>process</dt> 
<dd>Process group.</dd> 
<dt>$group-&gt;add_processable($proc)</dt> 
<dd>Adds $proc to $group. At most one source and one changes $proc can be in a $group. There can be multiple binary $proc's, as long as they are all unique. Successive buildinfo $proc's are silently ignored. <p>This will error out if an additional source or changes $proc is added to the group. Otherwise it will return a truth value if $proc was added.</p> </dd> 
<dt>get_processables</dt> 
<dd>Returns an array of all processables in $group.</dd> 
<dt>get_installables</dt> 
<dd>Returns all binary (and udeb) processables in $group. <p>If $group does not have any binary processables then an empty list is returned.</p> </dd> 
<dt>direct_dependencies (PROC)</dt> 
<dd>If PROC is a part of the underlying processable group, this method returns a listref containing all the direct dependencies of PROC. If PROC is not a part of the group, this returns undef. <p>Note: Only strong dependencies (Pre-Depends and Depends) are considered.</p> <p>Note: Self-dependencies (if any) are <i>not</i> included in the result.</p> </dd> 
<dt>direct_reliants (PROC)</dt> 
<dd>If PROC is a part of the underlying processable group, this method returns a listref containing all the packages in the group that rely on PROC. If PROC is not a part of the group, this returns undef. <p>Note: Only strong dependencies (Pre-Depends and Depends) are considered.</p> <p>Note: Self-dependencies (if any) are <i>not</i> included in the result.</p> </dd> 
<dt>spelling_exceptions</dt> 
<dd>Returns a hashref of words, which the spell checker should ignore. These words are generally based on the package names in the group to avoid false-positive &quot;spelling error&quot; when packages have &quot;fun&quot; names. <p>Example: Package alot-doc (#687464)</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Originally written by Niels Thykier &lt;niels@thykier.net&gt; for Lintian.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-lintian/">lintian</a></b>(1)</p>
<p>Lintian::Processable</p>
