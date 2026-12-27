---
title: "Module::CoreList::Utils(3)"
name: "module-corelist-utils"
section: "3"
letter: "m"
url: "/docs/linux/man/3-module-corelist-utils/"
description: "Module::CoreList::Utils – what utilities shipped with versions of perl"
---

<p>Module::CoreList::Utils – what utilities shipped with versions of perl</p> <h2>SYNOPSIS</h2>
<pre><code> use Module::CoreList::Utils;
 print $Module::CoreList::Utils::utilities{5.009003}{ptar}; # prints 1
 print Module::CoreList::Utils-&gt;first_release('corelist');
 # prints 5.008009
 print Module::CoreList::Utils-&gt;first_release_by_date('corelist');
 # prints 5.009002</code></pre><h2>DESCRIPTION</h2>
<p>Module::CoreList::Utils provides information on which core and dual-life utilities shipped with each version of perl.</p>
<p>It provides a number of mechanisms for querying this information.</p>
<p>There is a functional programming API available for programmers to query information.</p>
<p>Programmers may also query the contained hash structure to find relevant information.</p> <h2>FUNCTIONS API</h2>
<p>These are the functions that are available, they may either be called as functions or class methods:</p>

<pre>  Module::CoreList::Utils::first_release('corelist'); # as a function
  Module::CoreList::Utils-&gt;first_release('corelist'); # class method
</pre>
<dl> 
<dt>&quot;utilities&quot;</dt> 
<dd>Requires a perl version as an argument, returns a list of utilities that shipped with that version of perl, or undef/empty list if that perl doesn't exist.</dd> 
<dt>first_release( UTILITY )</dt> 
<dd>Requires a UTILITY name as an argument, returns the perl version when that utility first appeared in core as ordered by perl version number or undef ( in scalar context ) or an empty list ( in list context ) if that utility is not in core.</dd> 
<dt>first_release_by_date( UTILITY )</dt> 
<dd>Requires a UTILITY name as an argument, returns the perl version when that utility first appeared in core as ordered by release date or undef ( in scalar context ) or an empty list ( in list context ) if that utility is not in core.</dd> 
<dt>removed_from( UTILITY )</dt> 
<dd>Takes a UTILITY name as an argument, returns the first perl version where that utility was removed from core. Returns undef if the given utility was never in core or remains in core.</dd> 
<dt>removed_from_by_date( UTILITY )</dt> 
<dd>Takes a UTILITY name as an argument, returns the first perl version by release date where that utility was removed from core. Returns undef if the given utility was never in core or remains in core.</dd>
</dl> <h2>DATA STRUCTURES</h2>
<p>These are the hash data structures that are available:</p>
<dl> 
<dt>%Module::CoreList::Utils::utilities</dt> 
<dd>A hash of hashes that is keyed on perl version as indicated in $]. The second level hash is utility / defined pairs.</dd>
</dl> <h2>AUTHOR</h2>
<p>Chris &quot;BinGOs&quot; Williams &lt;chris@bingosnet.co.uk&gt;</p>
<p>Currently maintained by the perl 5 porters &lt;perl5-porters@perl.org&gt;.</p>
<p>This module is the result of archaeology undertaken during QA Hackathon in Lancaster, April 2013.</p> <h2>LICENSE</h2>
<p>Copyright (C) 2013 Chris Williams. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>corelist, Module::CoreList, perl, &lt;http://perlpunks.de/corelist&gt;</p>
