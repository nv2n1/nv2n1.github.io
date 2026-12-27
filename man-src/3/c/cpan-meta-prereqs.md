---
title: "CPAN::Meta::Prereqs(3)"
name: "cpan-meta-prereqs"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpan-meta-prereqs/"
description: "CPAN::Meta::Prereqs – a set of distribution prerequisites by phase and type"
---

<p>CPAN::Meta::Prereqs – a set of distribution prerequisites by phase and type</p> <h2>VERSION</h2>
<p>version 2.150010</p> <h2>DESCRIPTION</h2>
<p>A CPAN::Meta::Prereqs object represents the prerequisites for a CPAN distribution or one of its optional features. Each set of prereqs is organized by phase and type, as described in CPAN::Meta::Prereqs.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>  my $prereq = CPAN::Meta::Prereqs-&gt;new( \%prereq_spec );
</pre>
<p>This method returns a new set of Prereqs. The input should look like the contents of the &quot;prereqs&quot; field described in CPAN::Meta::Spec, meaning something more or less like this:</p>

<pre>  my $prereq = CPAN::Meta::Prereqs-&gt;new({
    runtime =&gt; {
      requires =&gt; {
        'Some::Module' =&gt; '1.234',
        ...,
      },
      ...,
    },
    ...,
  });
</pre>
<p>You can also construct an empty set of prereqs with:</p>

<pre>  my $prereqs = CPAN::Meta::Prereqs-&gt;new;
</pre>
<p>This empty set of prereqs is useful for accumulating new prereqs before finally dumping the whole set into a structure or string.</p> <h3>requirements_for</h3>
<pre>  my $requirements = $prereqs-&gt;requirements_for( $phase, $type );
</pre>
<p>This method returns a CPAN::Meta::Requirements object for the given phase/type combination. If no prerequisites are registered for that combination, a new CPAN::Meta::Requirements object will be returned, and it may be added to as needed.</p>
<p>If $phase or $type are undefined or otherwise invalid, an exception will be raised.</p> <h3>phases</h3>
<pre>  my @phases = $prereqs-&gt;phases;
</pre>
<p>This method returns the list of all phases currently populated in the prereqs object, suitable for iterating.</p> <h3>types_in</h3>
<pre>  my @runtime_types = $prereqs-&gt;types_in('runtime');
</pre>
<p>This method returns the list of all types currently populated in the prereqs object for the provided phase, suitable for iterating.</p> <h3>with_merged_prereqs</h3>
<pre>  my $new_prereqs = $prereqs-&gt;with_merged_prereqs( $other_prereqs );
  my $new_prereqs = $prereqs-&gt;with_merged_prereqs( \@other_prereqs );
</pre>
<p>This method returns a new CPAN::Meta::Prereqs objects in which all the other prerequisites given are merged into the current set. This is primarily provided for combining a distribution's core prereqs with the prereqs of one of its optional features.</p>
<p>The new prereqs object has no ties to the originals, and altering it further will not alter them.</p> <h3>merged_requirements</h3>
<pre>    my $new_reqs = $prereqs-&gt;merged_requirements( \@phases, \@types );
    my $new_reqs = $prereqs-&gt;merged_requirements( \@phases );
    my $new_reqs = $prereqs-&gt;merged_requirements();
</pre>
<p>This method joins together all requirements across a number of phases and types into a new CPAN::Meta::Requirements object. If arguments are omitted, it defaults to &quot;runtime&quot;, &quot;build&quot; and &quot;test&quot; for phases and &quot;requires&quot; and &quot;recommends&quot; for types.</p> <h3>as_string_hash</h3>
<p>This method returns a hashref containing structures suitable for dumping into a distmeta data structure. It is made up of hashes and strings, only; there will be no Prereqs, CPAN::Meta::Requirements, or &quot;version&quot; objects inside it.</p> <h3>is_finalized</h3>
<p>This method returns true if the set of prereqs has been marked &quot;finalized,&quot; and cannot be altered.</p> <h3>finalize</h3>
<p>Calling &quot;finalize&quot; on a Prereqs object will close it for further modification. Attempting to make any changes that would actually alter the prereqs will result in an exception being thrown.</p> <h3>clone</h3>
<pre>  my $cloned_prereqs = $prereqs-&gt;clone;
</pre>
<p>This method returns a Prereqs object that is identical to the original object, but can be altered without affecting the original object. Finalization does not survive cloning, meaning that you may clone a finalized set of prereqs and then modify the clone.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature using the CPAN Request Tracker. Bugs can be submitted through the web interface at &lt;http://rt.cpan.org/Dist/Display.html?Queue=CPAN-Meta&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>AUTHORS</h2>
<ul> <li>David Golden &lt;dagolden@cpan.org&gt;</li> <li>Ricardo Signes &lt;rjbs@cpan.org&gt;</li> <li>Adam Kennedy &lt;adamk@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by David Golden, Ricardo Signes, Adam Kennedy and Contributors.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
