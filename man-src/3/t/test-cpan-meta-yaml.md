---
title: "Test::CPAN::Meta::YAML(3)"
name: "test-cpan-meta-yaml"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-cpan-meta-yaml/"
description: "Test::CPAN::Meta::YAML – Validate a META.yml file within a CPAN distribution."
---

<p>Test::CPAN::Meta::YAML – Validate a META.yml file within a CPAN distribution.</p> <h2>SYNOPSIS</h2>
<p>There are two forms this module can be used.</p><p>The first is a standalone test of your distribution's META.yml file:</p><pre><code>  use Test::More;
  eval "use Test::CPAN::Meta::YAML";
  plan skip_all =&gt; "Test::CPAN::Meta::YAML required for testing META.yml" if $@;
  meta_yaml_ok();</code></pre><p>Note that you may provide an optional label/comment/message/etc to the function, or one will be created automatically.</p><p>The second form allows you to test other META.yml files, or specify a specific version you wish to test against:</p><pre><code>  use Test::More tests =&gt; 6;
  use Test::CPAN::Meta::YAML;
  # specify a file and specification version
  meta_spec_ok('META.yml','1.3',$msg);
  # specify the specification version to validate the local META.yml
  meta_spec_ok(undef,'1.3',$msg);
  # specify a file, where the specification version is deduced
  # from the file itself
  meta_spec_ok('META.yml',undef,$msg);</code></pre><p>Note that this form requires you to specify the number of tests you will be running in your test script. Also note that each "meta_spec_ok" is actually two tests under the hood.</p><h2>DESCRIPTION</h2>
<p>This module was written to ensure that a <i>META.yml</i> file, provided with a standard distribution uploaded to CPAN, meets the specifications that slowly being introduced to module uploads, via the use of ExtUtils::MakeMaker, Module::Build and Module::Install.</p>
<p>See CPAN::Meta for further details of the CPAN Meta Specification.</p> <h2>FUNCTIONS</h2>
<ul> <li>meta_yaml_ok([$msg]) <p>Basic <i>META.yml</i> wrapper around &quot;meta_spec_ok&quot;.</p> </li> <li>meta_spec_ok($file, $version [,$msg]) <p>Validates the named file against the given specification version. Both $file and $version can be undefined.</p> </li>
</ul> <h2>TESTING META FILES</h2>
<p>There are currently three distributions to test META files:</p>
<dl> 
<dt>Test-CPAN-Meta</dt> 
 
<dt>Test-CPAN-Meta-JSON</dt> 
 
<dt>Test-CPAN-Meta-YAML</dt> 

</dl>
<p>All three have slightly different requirements and are intended to be used in slightly different environments.</p>
<p>Test-CPAN-Meta-YAML requires a YAML parser, and currently looks for the YAML or YAML::Syck modules. This is the original variant of the three and was intended to provide a more complete YAML validation of a <i>META.yml</i>.</p>
<p>Test-CPAN-Meta requires the Parse::CPAN::Meta module, which is now part of Perl Core as of perl-5.10.1. This version is intended to be used by those only wishing to rely on core modules to test their <i>META.yml</i> files.</p>
<p>Test-CPAN-Meta-JSON is the most recent addition to the family, and is specifically aimed at those distributions that use a <i>META.json</i> Meta file. The distribution requires the JSON module to parse the Meta file.</p> <h2>BUGS, PATCHES &amp; FIXES</h2>
<p>There are no known bugs at the time of this release. However, if you spot a bug or are experiencing difficulties that are not explained within the POD documentation, please send an email to barbie@cpan.org or submit a bug to the RT system (http://rt.cpan.org/Public/Dist/Display.html?Name=Test-CPAN-Meta-YAML). However, it would help greatly if you are able to pinpoint problems or even supply a patch.</p>
<p>Fixes are dependent upon their severity and my availability. Should a fix not be forthcoming, please feel free to (politely) remind me.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>Test::YAML::Valid</dt> 
 
<dt>Test::CPAN::Meta</dt> 
 
<dt>Test::CPAN::Meta::JSON</dt> 
 
<dt>Test::CPAN::Meta::YAML</dt> 

</dl> <h2>AUTHOR</h2>
<p>Barbie, &lt;barbie@cpan.org&gt; for Miss Barbell Productions, &lt;http://www.missbarbell.co.uk&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<pre>  Copyright (C) 2007-2015 Barbie for Miss Barbell Productions
  This distribution is free software; you can redistribute it and/or
  modify it under the Artistic Licence v2.
</pre>
