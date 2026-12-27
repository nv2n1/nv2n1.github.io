---
title: "Module::CoreList(3)"
name: "module-corelist"
section: "3"
letter: "m"
url: "/docs/linux/man/3-module-corelist/"
description: "Module::CoreList – what modules shipped with versions of perl"
---

<p>Module::CoreList – what modules shipped with versions of perl</p> <h2>SYNOPSIS</h2>
<pre><code> use Module::CoreList;
 print $Module::CoreList::version{5.00503}{CPAN}; # prints 1.48
 print Module::CoreList-&gt;first_release('File::Spec');
 # prints 5.00405
 print Module::CoreList-&gt;first_release_by_date('File::Spec');
 # prints 5.005
 print Module::CoreList-&gt;first_release('File::Spec', 0.82);
 # prints 5.006001
 if (Module::CoreList::is_core('File::Spec')) {
   print "File::Spec is a core module\n";
 }
 print join ', ', Module::CoreList-&gt;find_modules(qr/Data/);
    # prints 'Data::Dumper'
 print join ', ',
          Module::CoreList-&gt;find_modules(qr/test::h.*::.*s/i, 5.008008);
    # prints 'Test::Harness::Assert, Test::Harness::Straps'
 print join ", ", @{ $Module::CoreList::families{5.005} };
    # prints "5.005, 5.00503, 5.00504"</code></pre><h2>DESCRIPTION</h2>
<p>Module::CoreList provides information on which core and dual-life modules shipped with each version of perl.</p>
<p>It provides a number of mechanisms for querying this information.</p>
<p>There is a utility called corelist provided with this module which is a convenient way of querying from the command-line.</p>
<p>There is a functional programming API available for programmers to query information.</p>
<p>Programmers may also query the contained hash structures to find relevant information.</p> <h2>FUNCTIONS API</h2>
<p>These are the functions that are available, they may either be called as functions or class methods:</p>

<pre>  Module::CoreList::first_release('File::Spec'); # as a function
  Module::CoreList-&gt;first_release('File::Spec'); # class method
</pre>
<dl> 
<dt>first_release( MODULE )</dt> 
<dd>Behaviour since version 2.11 <p>Requires a MODULE name as an argument, returns the perl version when that module first appeared in core as ordered by perl version number or undef ( in scalar context ) or an empty list ( in list context ) if that module is not in core.</p> </dd> 
<dt>first_release_by_date( MODULE )</dt> 
<dd>Requires a MODULE name as an argument, returns the perl version when that module first appeared in core as ordered by release date or undef ( in scalar context ) or an empty list ( in list context ) if that module is not in core.</dd> 
<dt>&quot;find_modules( REGEX, [ LIST OF PERLS ] )&quot;</dt> 
<dd>Takes a regex as an argument, returns a list of modules that match the regex given. If only a regex is provided applies to all modules in all perl versions. Optionally you may provide a list of perl versions to limit the regex search.</dd> 
<dt>find_version( PERL_VERSION )</dt> 
<dd>Takes a perl version as an argument. Upon successful completion, returns a reference to a hash. Each element of that hash has a key which is the name of a module (<i>e.g.,</i> 'File::Path') shipped with that version of perl and a value which is the version number (<i>e.g.,</i> '2.09') of that module which shipped with that version of perl . Returns &quot;undef&quot; otherwise.</dd> 
<dt>&quot;is_core( MODULE, [ MODULE_VERSION, [ PERL_VERSION ] ] )&quot;</dt> 
<dd>Available in version 2.99 and above. <p>Returns true if MODULE was bundled with the specified version of Perl. You can optionally specify a minimum version of the module, and can also specify a version of Perl. If a version of Perl isn't specified, is_core() will use the numeric version of Perl that is running (ie $]).</p> <p>If you want to specify the version of Perl, but don't care about the version of the module, pass &quot;undef&quot; for the module version:</p> </dd> 
<dt>&quot;is_deprecated( MODULE, PERL_VERSION )&quot;</dt> 
<dd>Available in version 2.22 and above. <p>Returns true if MODULE is marked as deprecated in PERL_VERSION. If PERL_VERSION is omitted, it defaults to the current version of Perl.</p> </dd> 
<dt>deprecated_in( MODULE )</dt> 
<dd>Available in version 2.77 and above. <p>Returns the first perl version where the MODULE was marked as deprecated. Returns &quot;undef&quot; if the MODULE has not been marked as deprecated.</p> </dd> 
<dt>removed_from( MODULE )</dt> 
<dd>Available in version 2.32 and above <p>Takes a module name as an argument, returns the first perl version where that module was removed from core. Returns undef if the given module was never in core or remains in core.</p> </dd> 
<dt>removed_from_by_date( MODULE )</dt> 
<dd>Available in version 2.32 and above <p>Takes a module name as an argument, returns the first perl version by release date where that module was removed from core. Returns undef if the given module was never in core or remains in core.</p> </dd> 
<dt>&quot;changes_between( PERL_VERSION, PERL_VERSION )&quot;</dt> 
<dd>Available in version 2.66 and above. <p>Given two perl versions, this returns a list of pairs describing the changes in core module content between them. The list is suitable for storing in a hash. The keys are library names and the values are hashrefs. Each hashref has an entry for one or both of &quot;left&quot; and &quot;right&quot;, giving the versions of the library in each of the left and right perl distributions.</p> <p>For example, it might return these data (among others) for the difference between 5.008000 and 5.008001:</p>  <pre>  'Pod::ParseLink'  =&gt; { left =&gt; '1.05', right =&gt; '1.06' },
  'Pod::ParseUtils' =&gt; { left =&gt; '0.22', right =&gt; '0.3'  },
  'Pod::Perldoc'    =&gt; {                 right =&gt; '3.10' },
  'Pod::Perldoc::BaseTo' =&gt; {            right =&gt; undef  },
    </pre> <p>This shows us two libraries being updated and two being added, one of which has an undefined version in the right-hand side version.</p> </dd>
</dl> <h2>DATA STRUCTURES</h2>
<p>These are the hash data structures that are available:</p>
<dl> 
<dt>%Module::CoreList::version</dt> 
<dd>A hash of hashes that is keyed on perl version as indicated in $]. The second level hash is module =&gt; version pairs. <p>Note, it is possible for the version of a module to be unspecified, whereby the value is &quot;undef&quot;, so use &quot;exists $version{$foo}{$bar}&quot; if that's what you're testing for.</p> <p>Starting with 2.10, the special module name &quot;Unicode&quot; refers to the version of the Unicode Character Database bundled with Perl.</p> </dd> 
<dt>%Module::CoreList::delta</dt> 
<dd>Available in version 3.00 and above. <p>It is a hash of hashes that is keyed on perl version. Each keyed hash will have the following keys:</p>  <pre>  delta_from - a previous perl version that the changes are based on
  changed    - a hash of module/versions that have changed
  removed    - a hash of modules that have been removed
    </pre> </dd> 
<dt>%Module::CoreList::released</dt> 
<dd>Keyed on perl version this contains ISO formatted versions of the release dates, as gleaned from perlhist.</dd> 
<dt>%Module::CoreList::families</dt> 
<dd>New, in 1.96, a hash that clusters known perl releases by their major versions.</dd> 
<dt>%Module::CoreList::deprecated</dt> 
<dd>A hash of hashes keyed on perl version and on module name. If a module is defined it indicates that that module is deprecated in that perl version and is scheduled for removal from core at some future point.</dd> 
<dt>%Module::CoreList::upstream</dt> 
<dd>A hash that contains information on where patches should be directed for each core module. <p>UPSTREAM indicates where patches should go. &quot;undef&quot; implies that this hasn't been discussed for the module at hand. &quot;blead&quot; indicates that the copy of the module in the blead sources is to be considered canonical, &quot;cpan&quot; means that the module on CPAN is to be patched first. &quot;first-come&quot; means that blead can be patched freely if it is in sync with the latest release on CPAN.</p> </dd> 
<dt>%Module::CoreList::bug_tracker</dt> 
<dd>A hash that contains information on the appropriate bug tracker for each core module. <p>BUGS is an email or url to post bug reports. For modules with UPSTREAM =&gt; 'blead', use &lt;mailto:perl5-porters@perl.org&gt;. rt.cpan.org appears to automatically provide a URL for CPAN modules; any value given here overrides the default: &lt;http://rt.cpan.org/Public/Dist/Display.html?Name=$ModuleName&gt;</p> </dd>
</dl> <h2>CAVEATS</h2>
<p>Module::CoreList currently covers the 5.000, 5.001, 5.002, 5.003_07, 5.004, 5.004_05, 5.005, 5.005_03, 5.005_04 and 5.7.3 releases of perl.</p>
<p>All stable releases of perl since 5.6.0 are covered.</p>
<p>All development releases of perl since 5.9.0 are covered.</p> <h2>HISTORY</h2>
<p>Moved to Changes file.</p> <h2>AUTHOR</h2>
<p>Richard Clamp &lt;richardc@unixbeard.net&gt;</p>
<p>Currently maintained by the perl 5 porters &lt;perl5-porters@perl.org&gt;.</p> <h2>LICENSE</h2>
<p>Copyright (C) 2002-2009 Richard Clamp. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>corelist, Module::Info, perl, &lt;http://perlpunks.de/corelist&gt;</p>
