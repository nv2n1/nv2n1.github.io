---
title: "Debbugs::SOAP(3)"
name: "debbugs-soap"
section: "3"
letter: "d"
url: "/docs/linux/man/3-debbugs-soap/"
description: "Debbugs::SOAP –"
---

<p>Debbugs::SOAP --</p>   <h2>BUGS</h2>
<p>None known.</p> <h3>get_usertag</h3>
<pre>     my %ut = get_usertag('don@donarmstrong.com','this-bug-sucks','eat-this-bug');
     my %ut = get_usertag('don@donarmstrong.com');
</pre>
<p>Returns a hashref of bugs which have the specified usertags for the user set.</p>
<p>In the second case, returns all of the usertags for the user passed.</p> <h3>get_status</h3>
<pre>     my @statuses = get_status(@bugs);
     my @statuses = get_status([bug =&gt; 304234,
                                dist =&gt; 'unstable',
                               ],
                               [bug =&gt; 304233,
                                dist =&gt; 'unstable',
                               ],
                              )
</pre>
<p>Returns an arrayref of hashrefs which output the status for specific sets of bugs.</p>
<p>In the first case, no options are passed to Debbugs::Status::get_bug_status besides the bug number; in the second the bug, dist, arch, bugusertags, sourceversions, and version parameters are passed if they are present.</p>
<p>As a special case for suboptimal SOAP implementations, if only one argument is passed to get_status and it is an arrayref which either is empty, has a number as the first element, or contains an arrayref as the first element, the outer arrayref is dereferenced, and processed as in the examples above.</p>
<p>See Debbugs::Status::get_bug_status for details.</p> <h3>get_bugs</h3>
<pre>     my @bugs = get_bugs(...);
     my @bugs = get_bugs([...]);
</pre>
<p>Returns a list of bugs. In the second case, allows the variable parameters to be specified as an array reference in case your favorite language's SOAP implementation is craptacular.</p>
<p>See Debbugs::Bugs::get_bugs for details on what &quot;...&quot; actually means.</p> <h3>newest_bugs</h3>
<pre>     my @bugs = newest_bugs(5);
</pre>
<p>Returns a list of the newest bugs. [Note that all bugs are *not* guaranteed to exist, but they should in the most common cases.]</p> <h3>get_bug_log</h3>
<pre>     my $bug_log = get_bug_log($bug);
     my $bug_log = get_bug_log($bug,$msg_num);
</pre>
<p>Retuns a parsed set of the bug log; this is an array of hashes with the following</p>

<pre> [{html =&gt; '',
   header =&gt; '',
   body    =&gt; '',
   attachments =&gt; [],
   msg_num     =&gt; 5,
  },
  {html =&gt; '',
   header =&gt; '',
   body    =&gt; '',
   attachments =&gt; [],
  },
 ]
</pre>
<p>Currently $msg_num is completely ignored.</p> <h3>binary_to_source</h3>
<pre>     binary_to_source($binary_name,$binary_version,$binary_architecture)
</pre>
<p>Returns a reference to the source package name and version pair corresponding to a given binary package name, version, and architecture. If undef is passed as the architecture, returns a list of references to all possible pairs of source package names and versions for all architectures, with any duplicates removed.</p>
<p>As of comaptibility version 2, this has changed to use the more powerful binary_to_source routine, which allows returning source only, concatenated scalars, and other useful features.</p>
<p>See the documentation of Debbugs::Packages::binary_to_source for details.</p> <h3>source_to_binary</h3>
<pre>     source_to_binary($source_name,$source_version);
</pre>
<p>Returns a reference to an array of references to binary package name, version, and architecture corresponding to a given source package name and version. In the case that the given name and version cannot be found, the unversioned package to source map is consulted, and the architecture is not returned.</p>
<p>(This function corresponds to Debbugs::Packages::sourcetobinary)</p> <h3>get_versions</h3>
<pre>     get_version(package=&gt;'foopkg',
                 dist =&gt; 'unstable',
                 arch =&gt; 'i386',
                );
</pre>
<p>Returns a list of the versions of package in the distributions and architectures listed. This routine only returns unique values.</p>
<dl> 
<dt>package -- package to return list of versions</dt> 
 
<dt>dist -- distribution (unstable, stable, testing); can be an arrayref</dt> 
 
<dt>arch -- architecture (i386, source, ...); can be an arrayref</dt> 
 
<dt>time -- returns a version=&gt;time hash at which the newest package matching this version was uploaded</dt> 
 
<dt>source -- returns source/version instead of just versions</dt> 
 
<dt>no_source_arch -- discards the source architecture when arch is not passed. [Used for finding the versions of binary packages only.] Defaults to 0, which does not discard the source architecture. (This may change in the future, so if you care, please code accordingly.)</dt> 
 
<dt>return_archs -- returns a version=&gt;[archs] hash indicating which architectures are at which versions.</dt> 

</dl>
<p>This function corresponds to Debbugs::Packages::get_versions</p> <h2>VERSION COMPATIBILITY</h2>
<p>The functionality provided by the SOAP interface will change over time.</p>
<p>To the greatest extent possible, we will attempt to provide backwards compatibility with previous versions; however, in order to have backwards compatibility, you need to specify the version with which you are compatible.</p>
