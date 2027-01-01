---
title: "Perl::Critic::Policy::Subroutines::ProhibitExplicitReturnUndef(3)"
name: "perl-critic-policy-subroutines-prohibitexplicitreturnundef"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-subroutines-prohibitexplicitreturnundef/"
description: "Perl::Critic::Policy::Subroutines::ProhibitExplicitReturnUndef – Return failure with bare \"return\" instead of \"return undef\"."
---

<p>Perl::Critic::Policy::Subroutines::ProhibitExplicitReturnUndef – Return failure with bare &quot;return&quot; instead of &quot;return undef&quot;.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>Returning &quot;undef&quot; upon failure from a subroutine is pretty common. But if the subroutine is called in list context, an explicit &quot;return undef;&quot; statement will return a one-element list containing &quot;(undef)&quot;. Now if that list is subsequently put in a boolean context to test for failure, then it evaluates to true. But you probably wanted it to be false.</p>

<pre>  sub read_file {
      my $file = shift;
      -f $file || return undef;  #file doesn't exist!
      #Continue reading file...
  }
  #and later...
  if ( my @data = read_file($filename) ){
      # if $filename doesn't exist,
      # @data will be (undef),
      # but I'll still be in here!
      process(@data);
  }
  else{
      # This is my error handling code.
      # I probably want to be in here
      # if $filename doesn't exist.
      die &quot;$filename not found&quot;;
  }
</pre>
<p>The solution is to just use a bare &quot;return&quot; statement whenever you want to return failure. In list context, Perl will then give you an empty list (which is false), and &quot;undef&quot; in scalar context (which is also false).</p>

<pre>  sub read_file {
      my $file = shift;
      -f $file || return;  #DWIM!
      #Continue reading file...
  }
</pre> <h2>CONFIGURATION</h2>
<p>This Policy is not configurable except for the standard options.</p> <h2>NOTES</h2>
<p>You can fool this policy pretty easily by hiding &quot;undef&quot; in a boolean expression. But don't bother trying. In fact, using return values to indicate failure is pretty poor technique anyway. Consider using &quot;die&quot; or &quot;croak&quot; with &quot;eval&quot;, or the Error module for a much more robust exception-handling model. Conway has a real nice discussion on error handling in chapter 13 of PBP.</p> <h2>SEE ALSO</h2>
<p>There's a discussion of the appropriateness of this policy at &lt;http://perlmonks.org/index.pl?node_id=741847&gt;.</p> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@imaginative-software.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005-2011 Imaginative Software Systems. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
