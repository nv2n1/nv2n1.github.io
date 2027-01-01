---
title: "Perl::Critic::Policy::Subroutines::ProhibitReturnSort(3)"
name: "perl-critic-policy-subroutines-prohibitreturnsort"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-subroutines-prohibitreturnsort/"
description: "Perl::Critic::Policy::Subroutines::ProhibitReturnSort – Behavior of \"sort\" is not defined if called in scalar context."
---

<p>Perl::Critic::Policy::Subroutines::ProhibitReturnSort – Behavior of &quot;sort&quot; is not defined if called in scalar context.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>The behavior of the builtin &quot;sort&quot; function is not defined if called in scalar context. So if you write a subroutine that directly &quot;return&quot;s the result of a &quot;sort&quot; operation, then your code will behave unpredictably if someone calls your subroutine in a scalar context. This Policy emits a violation if the &quot;return&quot; keyword is directly followed by the &quot;sort&quot; function. To safely return a sorted list of values from a subroutine, you should assign the sorted values to a temporary variable first. For example:</p>

<pre>   sub frobulate {
       return sort @list;  # not ok!
       my @sorted_list = sort @list;
       return @sorted_list # OK
   }
</pre> <h2>KNOWN BUGS</h2>
<p>This Policy is not sensitive to the &quot;wantarray&quot; function. So the following code would generate a false violation:</p>

<pre>   sub frobulate {
       if (wantarray) {
           return sort @list;
       }
       else{
           return join @list;
       }
   }
</pre> <h2>CONFIGURATION</h2>
<p>This Policy is not configurable except for the standard options.</p> <h2>CREDITS</h2>
<p>This Policy was suggested by Ulrich Wisser and the &lt;http://iis.se&gt; team.</p> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@imaginative-software.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005-2017 Imaginative Software Systems. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
