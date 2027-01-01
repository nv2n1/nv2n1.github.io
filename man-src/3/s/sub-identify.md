---
title: "Sub::Identify(3)"
name: "sub-identify"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sub-identify/"
description: "Sub::Identify – Retrieve names of code references"
---

<p>Sub::Identify – Retrieve names of code references</p> <h2>SYNOPSIS</h2>
<pre><code>    use Sub::Identify ':all';
    my $subname = sub_name( $some_coderef );
    my $packagename = stash_name( $some_coderef );
    # or, to get all at once...
    my $fully_qualified_name = sub_fullname( $some_coderef );
    defined $subname
        and say "this coderef points to sub $subname in package $packagename";
    my ($file, $line) = get_code_location( $some_coderef );
    $file
        and say "this coderef is defined at line $line in file $file";
    is_sub_constant( $some_coderef )
        and say "this coderef points to a constant subroutine";</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Sub::Identify&quot; allows you to retrieve the real name of code references.</p>
<p>It provides six functions, all of them taking a code reference.</p>
<p>&quot;sub_name&quot; returns the name of the code reference passed as an argument (or &quot;__ANON__&quot; if it's an anonymous code reference), &quot;stash_name&quot; returns its package, and &quot;sub_fullname&quot; returns the concatenation of the two.</p>
<p>&quot;get_code_info&quot; returns a list of two elements, the package and the subroutine name (in case of you want both and are worried by the speed.)</p>
<p>In case of subroutine aliasing, those functions always return the original name.</p>
<p>&quot;get_code_location&quot; returns a two-element list containing the file name and the line number where the subroutine has been defined.</p>
<p>&quot;is_sub_constant&quot; returns a boolean value indicating whether the subroutine is a constant or not.</p> <h3>Pure-Perl version</h3>
<p>By default &quot;Sub::Identify&quot; tries to load an XS implementation of the &quot;get_code_info&quot;, &quot;get_code_location&quot; and (on perl versions 5.16.0 and later) &quot;is_sub_constant&quot; functions, for speed; if that fails, or if the environment variable &quot;PERL_SUB_IDENTIFY_PP&quot; is defined to a true value, it will fall back to a pure perl implementation, that uses perl's introspection mechanism, provided by the &quot;B&quot; module.</p> <h2>SEE ALSO</h2>
<p>Sub::Util, part of the module distribution Scalar::List::Utils since version 1.40. Since this will be a core module starting with perl 5.22.0, it is encouraged to migrate to Sub::Util when possible.</p>
<p>Sub::Name</p> <h2>SOURCE</h2>
<p>A git repository for the sources is at &lt;https://github.com/rgs/Sub-Identify&gt;.</p> <h2>LICENSE</h2>
<p>(c) Rafael Garcia-Suarez (rgs at consttype dot org) 2005, 2008, 2012, 2014, 2015</p>
<p>This program is free software; you may redistribute it and/or modify it under the same terms as Perl itself.</p>
