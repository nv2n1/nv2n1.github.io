---
title: "UR::ModuleBuild(3)"
name: "ur-modulebuild"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ur-modulebuild/"
description: "UR::ModuleBuild – a Module::Build subclass with UR extensions"
---

<p>UR::ModuleBuild – a Module::Build subclass with UR extensions</p> <h2>VERSION</h2>
<p>This document describes UR::ModuleBuild version 0.47.</p> <h2>SYNOPOSIS</h2>
<p>In your Build.PL:</p>
<p>use UR::ModuleBuild;</p>
<p>my $build = UR::ModuleBuild-&gt;new( <br/> module_name =&gt; 'MyApp', <br/> license =&gt; 'perl', <br/> dist_version =&gt; '0.01', <br/> dist_abstract =&gt; 'my app rocks because I get to focus on the problem, not the crud', <br/> build_requires =&gt; { <br/> 'UR' =&gt; '0.32', <br/> }, <br/> requires =&gt; { <br/> 'Text::CSV_XS' =&gt; '', <br/> 'Statistics::Distributions' =&gt; '', <br/> }, );</p>
<p>$build-&gt;create_build_script;</p>
