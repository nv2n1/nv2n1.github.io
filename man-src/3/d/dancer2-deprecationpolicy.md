---
title: "Dancer2::DeprecationPolicy(3)"
name: "dancer2-deprecationpolicy"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer2-deprecationpolicy/"
description: "Dancer2::DeprecationPolicy – Define the process by which outdated, broken, or unused code is removed from Dancer2"
---

<p>Dancer2::DeprecationPolicy – Define the process by which outdated, broken, or unused code is removed from Dancer2</p> <h2>VERSION</h2>
<p>version 2.1.0</p> <h2>DESCRIPTION</h2>
<p>While there are conflicting ideas about deprecation, in Dancer2, deprecated code is code that:</p>
<ul> <li>Is in the way of implementing important features or fixes that provide more value.</li> <li>Has a negative impact on the integrity and security of user code, whether by misusing it to not.</li> <li>Provides a negative experience for the users.</li>
</ul>
<p>Deprecated code is code we either had to write and can now remove or we thought was a good idea and were wrong. It is code that doesn't overall benefit users or the developers.</p>
<p>Deprecated code is code that is marked for eventual removal and we do not intend to keep in the Dancer2 codebase.</p> <h2>DEPRECATION PROCESS</h2>
<ul> <li>Code to be deprecated is posted/discussed publicly (see below)</li> <li>Deprecated code enters soft deprecation phase</li> <li>After 12 months or 2 major releases, code is hard deprecated</li> <li>After 6 months or 1 major release, hard deprecated code is removed</li>
</ul>
<p>Deprecated code is marked with warnings and the version and/or date in which it will no longer be available.</p> <h3>Public Notice</h3>
<p>When a feature/code is to be deprecated, the Dancer Core Team will create a new GitHub issue for the code/feature to be deprecated, and announce this in a public manner (blog post, Twitter, and the mailing list, at minimum). The notice should provide the reason for the deprecation, what Dancer2/the community is gaining as a result of the deprecation, and what the officially recognized alternative to the deprecated code is.</p>
<p>The public notice period will provide the developer/user base an opportunity to voice objections or provide feedback or alternatives to deprecation. It also allows the Core Team to better assess the potential long range effects of deprecation.</p>
<p>While the deprecated feature/code can be discussed by community, the decision will be ultimately made by the Dancer Core Team. There is no definitive time for the public notice period to end; some deprecations are more urgent than others, and each situation is left to the discretion of the Core Team, with feedback from the community.</p> <h3>Soft Deprecation</h3>
<p>When code is soft deprecated, a warning will be thrown to indicate that the code is to be considered deprecated. Apps will continue to function normally otherwise.</p> <h3>Hard Deprecation</h3>
<p>After 12 months or two major releases (whichever comes first), the code is considered to be hard deprecated. An error will continue to be thrown, but unlike soft deprecation, continued usage of the deprecated code will cause the application to die.</p>
<p>There is one caveat to this: code will <b>never</b> be deprecated for less than 6 months. So if we deprecate code after v0.500000, become unusually productive, and produce Dancer 0.600000 and 0.700000 in a two month timeframe, no deprecated code will be removed because 6 months hasn't elapsed.</p> <h3>Removal</h3>
<p>Six months following hard deprecation, or one major release after hard deprecation, the deprecated code is removed from Dancer2.</p> <h2>EXCEPTIONS</h2>
<p>In special cases, based on community feedback, these timelines may be extended. But we expect this to be a rare occurrence, at best.</p> <h2>PLUGINS</h2>
<p>We strongly encourage (but cannot/do not require) plugin authors to adopt the same policy.</p> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
