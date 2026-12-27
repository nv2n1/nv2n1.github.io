---
title: "CPAN::Meta::History(3)"
name: "cpan-meta-history"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpan-meta-history/"
description: "CPAN::Meta::History – history of CPAN Meta Spec changes"
---

<p>CPAN::Meta::History – history of CPAN Meta Spec changes</p> <h2>VERSION</h2>
<p>version 2.150010</p> <h2>DESCRIPTION</h2>
<p>The CPAN Meta Spec has gone through several iterations. It was originally written in HTML and later revised into POD (though published in HTML generated from the POD). Fields were added, removed or changed, sometimes by design and sometimes to reflect real-world usage after the fact.</p>
<p>This document reconstructs the history of the CPAN Meta Spec based on change logs, repository commit messages and the published HTML files. In some cases, particularly prior to version 1.2, the exact version when certain fields were introduced or changed is inconsistent between sources. When in doubt, the published HTML files for versions 1.0 to 1.4 as they existed when version 2 was developed are used as the definitive source.</p>
<p>Starting with version 2, the specification document is part of the CPAN-Meta distribution and will be published on CPAN as CPAN::Meta::Spec.</p>
<p>Going forward, specification version numbers will be integers and decimal portions will correspond to a release date for the CPAN::Meta library.</p> <h2>HISTORY</h2> <h3>Version 2</h3>
<p>April 2010</p>
<ul> <li>Revised spec examples as perl data structures rather than YAML</li> <li>Switched to JSON serialization from YAML</li> <li>Specified allowed version number formats</li> <li>Replaced 'requires', 'build_requires', 'configure_requires', 'recommends' and 'conflicts' with new 'prereqs' data structure divided by <i>phase</i> (configure, build, test, runtime, etc.) and <i>relationship</i> (requires, recommends, suggests, conflicts)</li> <li>Added support for 'develop' phase for requirements for maintaining a list of authoring tools</li> <li>Changed 'license' to a list and revised the set of valid licenses</li> <li>Made 'dynamic_config' mandatory to reduce confusion</li> <li>Changed 'resources' subkey 'repository' to a hash that clarifies repository type, url for browsing and url for checkout</li> <li>Changed 'resources' subkey 'bugtracker' to a hash for either web or mailto resource</li> <li>Changed specification of 'optional_features':</li>
</ul> <ul> <li>Added formal specification and usage guide instead of just example</li> <li>Changed to use new prereqs data structure instead of individual keys</li>
</ul> 
<ul> <li>Clarified intended use of 'author' as generalized contact list</li> <li>Added 'release_status' field to indicate stable, testing or unstable status to provide hints to indexers</li> <li>Added 'description' field for a longer description of the distribution</li> <li>Formalized use of &quot;x_&quot; or &quot;X_&quot; for all custom keys not listed in the official spec</li>
</ul> <h3>Version 1.4</h3>
<p>June 2008</p>
<ul> <li>Noted explicit support for 'perl' in prerequisites</li> <li>Added 'configure_requires' prerequisite type</li> <li>Changed 'optional_features'</li>
</ul> <ul> <li>Example corrected to show map of maps instead of list of maps (though descriptive text said 'map' even in v1.3)</li> <li>Removed 'requires_packages', 'requires_os' and 'excluded_os' as valid subkeys</li>
</ul>  <h3>Version 1.3</h3>
<p>November 2006</p>
<ul> <li>Added 'no_index' subkey 'directory' and removed 'dir' to match actual usage in the wild</li> <li>Added a 'repository' subkey to 'resources'</li>
</ul> <h3>Version 1.2</h3>
<p>August 2005</p>
<ul> <li>Re-wrote and restructured spec in POD syntax</li> <li>Changed 'name' to be mandatory</li> <li>Changed 'generated_by' to be mandatory</li> <li>Changed 'license' to be mandatory</li> <li>Added version range specifications for prerequisites</li> <li>Added required 'abstract' field</li> <li>Added required 'author' field</li> <li>Added required 'meta-spec' field to define 'version' (and 'url') of the CPAN Meta Spec used for metadata</li> <li>Added 'provides' field</li> <li>Added 'no_index' field and deprecated 'private' field. 'no_index' subkeys include 'file', 'dir', 'package' and 'namespace'</li> <li>Added 'keywords' field</li> <li>Added 'resources' field with subkeys 'homepage', 'license', and 'bugtracker'</li> <li>Added 'optional_features' field as an alternate under 'recommends'. Includes 'description', 'requires', 'build_requires', 'conflicts', 'requires_packages', 'requires_os' and 'excluded_os' as valid subkeys</li> <li>Removed 'license_uri' field</li>
</ul> <h3>Version 1.1</h3>
<p>May 2003</p>
<ul> <li>Changed 'version' to be mandatory</li> <li>Added 'private' field</li> <li>Added 'license_uri' field</li>
</ul> <h3>Version 1.0</h3>
<p>March 2003</p>
<ul> <li>Original release (in HTML format only)</li> <li>Included 'name', 'version', 'license', 'distribution_type', 'requires', 'recommends', 'build_requires', 'conflicts', 'dynamic_config', 'generated_by'</li>
</ul> <h2>AUTHORS</h2>
<ul> <li>David Golden &lt;dagolden@cpan.org&gt;</li> <li>Ricardo Signes &lt;rjbs@cpan.org&gt;</li> <li>Adam Kennedy &lt;adamk@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by David Golden, Ricardo Signes, Adam Kennedy and Contributors.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
