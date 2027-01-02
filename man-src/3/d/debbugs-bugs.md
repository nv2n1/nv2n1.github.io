---
title: "Debbugs::Bugs(3)"
name: "debbugs-bugs"
section: "3"
letter: "d"
url: "/docs/linux/man/3-debbugs-bugs/"
description: "Debbugs::Bugs – Bug selection routines for debbugs"
---

<p>Debbugs::Bugs -- Bug selection routines for debbugs</p> <h2>SYNOPSIS</h2>
<pre><code>use Debbugs::Bugs qw(get_bugs);</code></pre><h2>DESCRIPTION</h2>
<p>This module is a replacement for all of the various methods of selecting different types of bugs.</p>
<p>It implements a single function, get_bugs, which defines the master interface for selecting bugs.</p>
<p>It attempts to use subsidiary functions to actually do the selection, in the order specified in the configuration files. [Unless you're insane, they should be in order from fastest (and often most incomplete) to slowest (and most complete).]</p>  <h2>FUNCTIONS</h2> <h3>get_bugs</h3>
<pre>     get_bugs()
</pre>
<p><i>Parameters</i></p>
<p>The following parameters can either be a single scalar or a reference to an array. The parameters are ANDed together, and the elements of arrayrefs are a parameter are ORed. Future versions of this may allow for limited regular expressions, and/or more complex expressions.</p>
<dl> 
<dt>package -- name of the binary package</dt> 
 
<dt>src -- name of the source package</dt> 
 
<dt>maint -- address of the maintainer</dt> 
 
<dt>submitter -- address of the submitter</dt> 
 
<dt>severity -- severity of the bug</dt> 
 
<dt>status -- status of the bug</dt> 
 
<dt>tag -- bug tags</dt> 
 
<dt>owner -- owner of the bug</dt> 
 
<dt>correspondent -- address of someone who sent mail to the log</dt> 
 
<dt>affects -- bugs which affect this package</dt> 
 
<dt>dist -- distribution (I don't know about this one yet)</dt> 
 
<dt>bugs -- list of bugs to search within</dt> 
 
<dt>function -- see description below</dt> 

</dl>
<p><i>Special options</i></p>
<p>The following options are special options used to modulate how the searches are performed.</p>
<dl> 
<dt>archive -- whether to search archived bugs or normal bugs; defaults to false. As a special case, if archive is 'both', but archived and unarchived bugs are returned.</dt> 
 
<dt>usertags -- set of usertags and the bugs they are applied to</dt> 

</dl>
<p><i>Subsidiary routines</i></p>
<p>All subsidiary routines get passed exactly the same set of options as get_bugs. If for some reason they are unable to handle the options passed (for example, they don't have the right type of index for the type of selection) they should die as early as possible. [Using Params::Validate and/or die when files don't exist makes this fairly trivial.]</p>
<p>This function will then immediately move on to the next subroutine, giving it the same arguments.</p>
<p><i>function</i></p>
<p>This option allows you to provide an arbitrary function which will be given the information in the index.db file. This will be super, super slow, so only do this if there's no other way to write the search.</p>
<p>You'll be given a list (which you can turn into a hash) like the following:</p>

<pre> (pkg =&gt; ['a','b'], # may be a scalar (most common)
  bug =&gt; 1234,
  status =&gt; 'pending',
  submitter =&gt; 'boo@baz.com',
  severity =&gt; 'serious',
  tags =&gt; ['a','b','c'], # may be an empty arrayref
 )
</pre>
<p>The function should return 1 if the bug should be included; 0 if the bug should not.</p> <h3>count_bugs</h3>
<pre>     count_bugs(function =&gt; sub {...})
</pre>
<p>Uses a subroutine to classify bugs into categories and return the number of bugs which fall into those categories</p> <h3>newest_bug</h3>
<pre>     my $bug = newest_bug();
</pre>
<p>Returns the bug number of the newest bug, which is nextnumber-1.</p> <h3>bug_filter</h3>
<pre>     bug_filter
</pre>
<p>Allows filtering bugs on commonly used criteria</p> <h3>get_bugs_by_idx</h3>
<p>This routine uses the by-$index.idx indicies to try to speed up searches.</p> <h3>get_bugs_flatfile</h3>
<p>This is the fallback search routine. It should be able to complete all searches. [Or at least, that's the idea.]</p> <h2>PRIVATE FUNCTIONS</h2> <h3>__handle_pkg_src_and_maint</h3>
<pre>     my @packages = __handle_pkg_src_and_maint(map {exists $param{$_}?($_,$param{$_}):()}
                                               qw(package src maint)
                                              );
</pre>
<p>Turn package/src/maint into a list of packages</p>
