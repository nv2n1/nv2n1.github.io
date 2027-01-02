---
title: "Acme::Damn(3)"
name: "acme-damn"
section: "3"
letter: "a"
url: "/docs/linux/man/3-acme-damn/"
description: "Acme::Damn – 'Unbless' Perl objects."
---

<p>Acme::Damn – 'Unbless' Perl objects.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Acme::Damn;
  my $ref = ... some reference ...
  my $obj = bless $ref , 'Some::Class';
  ... do something with your object ...
     $ref = damn $obj;   # recover the original reference (unblessed)
  ... neither $ref nor $obj are Some::Class objects ...</code></pre><h2>DESCRIPTION</h2>
<p><b>Acme::Damn</b> provides a single routine, <b>damn()</b>, which takes a blessed reference (a Perl object), and <i>unblesses</i> it, to return the original reference.</p> <h3>EXPORT</h3>
<p>By default, <b>Acme::Damn</b> exports the method <b>damn()</b> into the current namespace. Aliases for <b>damn()</b> (see below) may be imported upon request.</p> <h3>Methods</h3>
<dl> 
<dt><b>damn</b> <i>object</i></dt> 
<dd><b>damn()</b> accepts a single blessed reference as its argument, and returns that reference unblessed. If <i>object</i> is not a blessed reference, then <b>damn()</b> will &quot;die&quot; with an error.</dd> 
<dt><b>bless</b> <i>reference</i></dt> 
 
<dt><b>bless</b> <i>reference</i> [ , <i>package</i> ]</dt> 
 
<dt><b>bless</b> <i>reference</i> [ , undef ]</dt> 
<dd>Optionally, <b>Acme::Damn</b> will modify the behaviour of &quot;bless&quot; to allow the passing of an explicit &quot;undef&quot; as the target package to invoke <b>damn()</b>:  <pre>    use Acme::Damn  qw( bless );
    my  $obj = ... some blessed reference ...;
    # the following statements are equivalent
    my  $ref = bless $obj , undef;
    my  $ref = damn $obj;
    </pre> <p><b>NOTE:</b> The modification of &quot;bless&quot; is lexically scoped to the current package, and is <i>not</i> global.</p> </dd>
</dl> <h3>Method Aliases</h3>
<p>Not everyone likes to damn the same way or in the same language, so <b>Acme::Damn</b> offers the ability to specify any alias on import, provided that alias is a valid Perl subroutine name (i.e. all characters match &quot;\w&quot;).</p>

<pre>  use Acme::Damn qw( unbless );
  use Acme::Damn qw( foo );
  use Acme::Damn qw( unblessthyself );
  use Acme::Damn qw( recant );
</pre>
<p>Version 0.02 supported a defined list of aliases, and this has been replaced in v0.03 by the ability to import any alias for damn().</p> <h2>WARNING</h2>
<p>Just as &quot;bless&quot; doesn't call an object's initialisation code, &quot;damn&quot; doesn't invoke an object's &quot;DESTROY&quot; method. For objects that need to be &quot;DESTROY&quot;ed, either don't &quot;damn&quot; them, or call &quot;DESTROY&quot; before judgement is passed.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Thanks to Claes Jacobsson &lt;claes@surfar.nu&gt; for suggesting the use of aliases, and Bo Lindbergh &lt;blgl@cpan.org&gt; for the suggested modification of &quot;bless&quot;.</p> <h2>SEE ALSO</h2>
<p>bless, perlboot, perltoot, perltooc, perlbot, perlobj.</p> <h2>AUTHOR</h2>
<p>Ian Brayshaw, &lt;ibb@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2003-2016 Ian Brayshaw</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
