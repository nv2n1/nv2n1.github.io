---
title: "Pod::Perldoc::GetOptsOO(3)"
name: "pod-perldoc-getoptsoo"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-perldoc-getoptsoo/"
description: "Pod::Perldoc::GetOptsOO – Customized option parser for Pod::Perldoc"
---

<p>Pod::Perldoc::GetOptsOO – Customized option parser for Pod::Perldoc</p> <h2>SYNOPSIS</h2>
<pre><code>    use Pod::Perldoc::GetOptsOO ();
    Pod::Perldoc::GetOptsOO::getopts( $obj, \@args, $truth )
       or die "wrong usage";</code></pre><h2>DESCRIPTION</h2>
<p>Implements a customized option parser used for Pod::Perldoc.</p>
<p>Rather like Getopt::Std's getopts:</p>
<dl> 
<dt>Call Pod::Perldoc::GetOptsOO::getopts($object, \@ARGV, $truth)</dt> 
 
<dt>Given -n, if there's a opt_n_with, it'll call $object-&gt;opt_n_with( ARGUMENT ) (e.g., &quot;-n foo&quot; =&gt; $object-&gt;opt_n_with('foo'). Ditto &quot;-nfoo&quot;)</dt> 
 
<dt>Otherwise (given -n) if there's an opt_n, we'll call it $object-&gt;opt_n($truth) (Truth defaults to 1)</dt> 
 
<dt>Otherwise we try calling $object-&gt;handle_unknown_option('n') (and we increment the error count by the return value of it)</dt> 
 
<dt>If there's no handle_unknown_option, then we just warn, and then increment the error counter</dt> 

</dl>
<p>The return value of Pod::Perldoc::GetOptsOO::getopts is true if no errors, otherwise it's false.</p> <h2>SEE ALSO</h2>
<p>Pod::Perldoc</p> <h2>COPYRIGHT AND DISCLAIMERS</h2>
<p>Copyright (c) 2002-2007 Sean M. Burke.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p> <h2>AUTHOR</h2>
<p>Current maintainer: Mark Allen &quot;&lt;mallen@cpan.org&gt;&quot;</p>
<p>Past contributions from: brian d foy &quot;&lt;bdfoy@cpan.org&gt;&quot; Adriano R. Ferreira &quot;&lt;ferreira@cpan.org&gt;&quot;, Sean M. Burke &quot;&lt;sburke@cpan.org&gt;&quot;</p>
