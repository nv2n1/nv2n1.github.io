---
title: "Type::Tiny::Manual::Policies(3)"
name: "type-tiny-manual-policies"
section: "3"
letter: "t"
url: "/docs/linux/man/3-type-tiny-manual-policies/"
description: "Type::Tiny::Manual::Policies – Type::Tiny policies"
---

<p>Type::Tiny::Manual::Policies – Type::Tiny policies</p> <h2>MANUAL</h2> <h3>Type::Tiny Stability Policy</h3>
<p>Type::Tiny 1.000000+ is considered stable. Any changes to the API that are big enough to <i>require</i> changes to the test suite will be preceded by a <i>six month</i> notice period, with the following exceptions:</p>
<ul> <li>Any changes which are necessary to maintain compatibility with new releases of Moose, Moo, and other software that Type::Tiny needs to integrate with.</li> <li>Changes to maintain compatibility with future versions of Perl itself.</li> <li>Where a change fixes a contradiction between the implementation and documentation of Type::Tiny.</li> <li>Where a feature is explicitly documented as being &quot;experimental&quot; or &quot;unstable&quot;.</li> <li>Improvements to the text of error messages.</li>
</ul> <h3>Notice: Planned Changes in Type::Tiny 3</h3>
<p>Type::Tiny 3 is expected to be released in the second half of 2026. It is likely to introduce coercions to some common type constraints such as <b>HashRef</b>, <b>ArrayRef</b>, and <b>Str</b>. If your code specifically relies on these types not having coercions, you may need to change your code. (The &quot;no_coercions&quot; method can give you a copy of any type minus all coercions.)</p> <h3>Experimental and Unstable Type::Tiny Features</h3>
<p>The following list is currently non-exhaustive.</p>
<dl> 
<dt>•</dt> 
<dd>The following type checks result may vary based on your version of Perl and whether Type::Tiny::XS is installed. Their outcome is currently considered undefined, and may change in future versions.</dd>
</dl> <ul> <li>Using <b>Object</b> and similar type checks on unblessed regular expression references, the outcome is undefined.</li> <li>On all current versions of Perl, false (&quot;!!0&quot;) stringifies to the empty string (but using Devel::Peek you can tell the difference between this value and a normal empty string), so <b>Int</b> and subtypes of <b>Int</b> do not consider it to be an integer. If Perl's behaviour ever changes, you might not be able to rely on this outcome. True (&quot;!!1&quot;) stringifies as &quot;1&quot;, so is considered an integer.</li> <li>A glob (not a globref but an actual glob) currently passes the <b>StringLike</b> type constraint but not the <b>Str</b> type constraint.</li> <li>The <b>BoolLike</b> type is intended to extend <b>Bool</b> to cover overloaded boolean objects, but the exact mechanism it uses may change.</li>
</ul> 
<ul> <li>Type::Tiny's &quot;my_methods&quot; attribute and the functionality it provides is experimental.</li> <li>The parameterizable coercion API is subject to change.</li> <li>The interaction of deep coercions and mutable coercions currently results in ill-defined behaviour. This could change at any time.</li> <li>Type::Registry's ability to import MooseX::Types and MouseX::Types type libraries is experimental.</li> <li>The &quot;signature_for_func&quot; and &quot;signature_for_method&quot; keywords provided by Type::Params may change their behaviour slightly in the future. Once stable, they are expected to be added to Types::Common's exports.</li> <li>The &quot;Types::Standard::Dict::combine&quot; function.</li> <li>These modules are considered part of Type::Tiny's internals, and not covered by the stability policy: Devel::TypeTiny::Perl58Compat, Type::Coercion::FromMoose, Type::Params::Alternatives, Type::Params::Parameter, Type::Params::Signature, Type::Tiny::_HalfOp, Types::Standard::ArrayRef, Types::Standard::CycleTuple, Types::Standard::Dict, Types::Standard::HashRef, Types::Standard::Map, Types::Standard::ScalarRef, Types::Standard::StrMatch, Types::Standard::Tied, and Types::Standard::Tuple.</li> <li>The use of some of the modules in the previous list item as exporters of shortcuts for parameterized types is not stable yet.</li> <li>Reply::Plugin::TypeTiny is not covered by the stability policy.</li>
</ul> <h3>Type::Tiny Security Policy</h3>
<p>The latest stable release on CPAN &lt;https://metacpan.org/release/Type-Tiny&gt; is supported for security updates. (By convention, releases with an underscore in their version number are not considered to be stable releases.)</p>
<p>If you are using an older release, you are advised to upgrade.</p>
<p>A list of changes between versions can be found in the Changes file on CPAN &lt;https://metacpan.org/changes/distribution/Type-Tiny&gt; with security-related changes tagged &quot;SECURITY&quot; in capital letters.</p>
<p><i>Reporting a Vulnerability</i></p>
<p>Please report any issues via GitHub Issues &lt;https://github.com/tobyink/p5-type-tiny/issues&gt;.</p>
<p>If you are concerned that some of the details of your report may lead to an exploit being made public, then keep your issue report vague, and email the details to me directly. My email address can be found on my GitHub profile &lt;https://github.com/tobyink&gt;.</p> <h3>Type::Tiny Versioning Policy</h3>
<p>As of 1.000000, this distribution follows a versioning scheme similar to Moo, which is based on a semver &lt;http://semver.org/&gt;-like three component version number, but with the last two components each represented by three decimal digits in the fractional part of the version number. That is, version 1.003002 of the software represents &quot;1.3.2&quot;.</p>
<p>Additionally, releases where the second component is an odd number will be considered unstable/trial releases. (These will also include an underscore in the version number as per the usual CPAN convention.)</p> <h3>Perl Version Support</h3>
<p>Type::Tiny 0.000_01 to Type::Tiny 0.015_04 required Perl 5.8.1.</p>
<p>Type::Tiny 0.015_05+ and Type::Tiny 1.000000+ requires Perl 5.6.1.</p>
<p>Type::Tiny 2.000000+ will require Perl 5.8.1.</p> <h2>NEXT STEPS</h2>
<p>Here's your next step:</p>
<dl> 
<dt>•</dt> 
<dd>Type::Tiny::Manual::Contributing <p>Contributing to Type::Tiny development.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2013-2014, 2017-2025 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
