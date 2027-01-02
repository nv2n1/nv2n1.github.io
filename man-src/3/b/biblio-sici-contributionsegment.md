---
title: "Biblio::SICI::ContributionSegment(3)"
name: "biblio-sici-contributionsegment"
section: "3"
letter: "b"
url: "/docs/linux/man/3-biblio-sici-contributionsegment/"
description: "Biblio::SICI::ContributionSegment – The contribution segment of a SICI"
---

<p>Biblio::SICI::ContributionSegment – The contribution segment of a SICI</p> <h2>VERSION</h2>
<p>version 0.04</p> <h2>SYNOPSIS</h2>
<pre><code>  my $sici = Biblio::SICI-&gt;new();
  $sici-&gt;contribution-&gt;location('6-21');</code></pre><h2>DESCRIPTION</h2>
<p><i>Please note:</i> You are expected to not directly instantiate objects of this class!</p>
<p>The contribution segment of a SICI contains information about a contribution to an item, e.g. about an article published in a journal issue. A SICI can be valid without containing data on a contribution so this segment may be empty / unused.</p>
<p>For further information please have a look at the standard.</p> <h2>ATTRIBUTES</h2>
<p>For each attribute, clearer (&quot;clear_&quot;) and predicate (&quot;has_&quot;) methods are provided.</p>
<dl> 
<dt>&quot;location&quot;</dt> 
<dd>The location of the contribution within the item. A typical example would be the range of pages an article was printed on.</dd> 
<dt>&quot;titleCode&quot;</dt> 
<dd>A special code of no more than 6 characters, derived from the title of the contribution. Rules for the construction of the code are provided in the standard.</dd> 
<dt>&quot;localNumber&quot;</dt> 
<dd>An opaque number that somehow describes the contribution in the context of its item.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>STRING &quot;to_string&quot;()</dt> 
<dd>Returns a stringified representation of the data in the contribution segment.</dd> 
<dt>&quot;reset&quot;()</dt> 
<dd>Resets all attributes to their default values. <p>Resetting the contribution segment also resets the value of the &quot;csi&quot; attribute in the control segment!</p> </dd> 
<dt>BOOL &quot;is_valid&quot;()</dt> 
<dd>Checks if the data for the contribution segment conforms to the standard.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Biblio::SICI::Role::ValidSegment</p> <h2>AUTHOR</h2>
<p>Heiko Jansen &lt;hjansen@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Heiko Jansen.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
