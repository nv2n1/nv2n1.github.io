---
title: "CPAN::Changes::Parser(3)"
name: "cpan-changes-parser"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpan-changes-parser/"
description: "CPAN::Changes::Parser – Parse a CPAN Changelog file"
---

<p>CPAN::Changes::Parser – Parse a CPAN Changelog file</p> <h2>SYNOPSIS</h2>
<pre><code>  my $parser = CPAN::Changes::Parser-&gt;new(
    version_like =&gt; qr/\{\{\$NEXT\}\}/,
    version_prefix =&gt; qr/=head\d\s+/,
  );
  my $changelog = $parser-&gt;parse_file('Changes', ':utf8');
  my $changelog = $parser-&gt;parse_string($content);</code></pre><h2>DESCRIPTION</h2>
<p>Parses a file or string into a CPAN::Changes object. Many forms of change log are accepted.</p> <h2>ATTRIBUTES</h2> <h3>version_like</h3>
<p>A regular expression for a token that will be accepted in place of a version number. For example, this could be set to &quot;qr/\{\{\$NEXT\}\}/&quot; if the Dist::Zilla plugin [NextRelease] is managing the file.</p> <h3>version_prefix</h3>
<p>A regular expression for a prefix that will be matched before a version number. &quot;qr/=head\d\s+/&quot; could be used if the change log is using Pod headings for the release headings.</p> <h2>METHODS</h2> <h3>parse_file</h3>
<p>Parses a file into a CPAN::Changes object. Optionally accepts a string of layers to be used when reading the file.</p> <h3>parse_string</h3>
<p>Parses a string into a CPAN::Changes object.</p> <h2>AUTHORS</h2>
<p>See CPAN::Changes for authors.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>See CPAN::Changes for the copyright and license.</p>
