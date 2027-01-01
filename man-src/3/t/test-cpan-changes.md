---
title: "Test::CPAN::Changes(3)"
name: "test-cpan-changes"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-cpan-changes/"
description: "Test::CPAN::Changes – Validation of the Changes file in a CPAN distribution"
---

<p>Test::CPAN::Changes – Validation of the Changes file in a CPAN distribution</p> <h2>SYNOPSIS</h2>
<pre><code>  # in xt/author/cpan-changes.t
  use Test::More;
  use Test::CPAN::Changes;
  changes_ok;
  # checking for specific version
  use My::Module;
  use Test::More;
  use Test::CPAN::Changes;
  changes_ok({ version =&gt; My::Module-&gt;VERSION });</code></pre><h2>DESCRIPTION</h2>
<p>This module allows CPAN authors to write automated tests to ensure their changelogs match the specification.</p> <h2>SUBROUTINES</h2> <h3>changes_ok( \%args )</h3>
<p>Simple wrapper around &quot;changes_file_ok&quot;. Declares a test plan, and uses the default filename of &quot;Changes&quot;.</p> <h3>changes_file_ok( $filename, \%arg )</h3>
<p>Checks the contents of the changes file against the specification. No plan is declared and if the filename is undefined, &quot;Changes&quot; is used.</p>
<p>Four tests are performed. The file must be parsable, must have releases in it, and the versions and dates listed must be valid.</p>
<p>%arg may include a <i>version</i> entry, in which case two additional tests are performed. The entry for that version must exist and have content. This is useful to ensure that the version currently being released has documented changes.</p> <h2>SEE ALSO</h2>
<ul> <li>CPAN::Changes::Spec</li> <li>CPAN::Changes</li>
</ul> <h2>AUTHORS</h2>
<p>See CPAN::Changes for authors.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>See CPAN::Changes for the copyright and license.</p>
