---
title: "Version::Next(3)"
name: "version-next"
section: "3"
letter: "v"
url: "/docs/linux/man/3-version-next/"
description: "Version::Next – increment module version numbers simply and correctly"
---

<p>Version::Next – increment module version numbers simply and correctly</p> <h2>VERSION</h2>
<p>version 1.000</p> <h2>SYNOPSIS</h2>
<pre><code>  use Version::Next qw/next_version/;
  my $new_version = next_version( $old_version );</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a simple, correct way to increment a Perl module version number. It does not attempt to guess what the original version number author intended, it simply increments in the smallest possible fashion. Decimals are incremented like an odometer. Dotted decimals are incremented piecewise and presented in a standardized way.</p>
<p>If more complex version manipulation is necessary, you may wish to consider Perl::Version.</p> <h2>USAGE</h2>
<p>This module uses Sub::Exporter for optional exporting. Nothing is exported by default.</p> <h3>&quot;next_version&quot;</h3>
<pre>  my $new_version = next_version( $old_version );
</pre>
<p>Given a string, this function make the smallest logical increment and returns it. The input string must be a &quot;lax&quot; version numbers as defined by the version module. The string &quot;undef&quot; is treated as 0 and incremented to 1. Leading or trailing periods have a 0 (or &quot;v0&quot;) prepended or appended as appropriate. For legacy reasons, given no argument or a literal &quot;undef&quot; (not the string &quot;undef&quot;), the function returns 0.</p>
<p>Decimal versions are incremented like an odometer, preserving the original number of decimal places. If an underscore is present (indicating an &quot;alpha&quot; version), its relative position is preserved. Examples:</p>

<pre>  0.001    -&gt;   0.002
  0.999    -&gt;   1.000
  0.1229   -&gt;   0.1230
  0.12_34  -&gt;   0.12_35
  0.12_99  -&gt;   0.13_00
</pre>
<p>Dotted-decimal versions have the least significant element incremented by one. If the result exceeds 999, the element resets to 0 and the next most significant element is incremented, and so on. Any leading zero padding is removed. Examples:</p>

<pre> v1.2.3     -&gt;  v1.2.4
 v1.2.999   -&gt;  v1.3.0
 v1.999.999 -&gt;  v2.0.0
</pre>
<p><b>NOTE</b>: Due to changes in the interpretation of dotted-decimal version numbers with alpha elements in version 0.9913 and later, the notion of the 'next' dotted-decimal alpha is ill-defined. Version::Next no longer supports dotted-decimals with alpha elements and a fatal exception will be thrown if one is provided to &quot;next_version&quot;.</p> <h2>SEE ALSO</h2>
<ul> <li>version</li> <li>Perl::Version</li>
</ul> <h2>SUPPORT</h2> <h3>Bugs / Feature Requests</h3>
<p>Please report any bugs or feature requests through the issue tracker at &lt;https://github.com/dagolden/Version-Next/issues&gt;. You will be notified automatically of any progress on your issue.</p> <h3>Source Code</h3>
<p>This is open source software. The code repository is available for public review and contribution under the terms of the license.</p>
<p>&lt;https://github.com/dagolden/Version-Next&gt;</p>

<pre>  git clone https://github.com/dagolden/Version-Next.git
</pre> <h2>AUTHOR</h2>
<p>David Golden &lt;dagolden@cpan.org&gt;</p> <h2>CONTRIBUTOR</h2>
<p>Grzegorz Rożniecki &lt;xaerxess@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2016 by David Golden.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
