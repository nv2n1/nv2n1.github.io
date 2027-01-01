---
title: "Parse::PMFile(3)"
name: "parse-pmfile"
section: "3"
letter: "p"
url: "/docs/linux/man/3-parse-pmfile/"
description: "Parse::PMFile – parses .pm file as PAUSE does"
---

<p>Parse::PMFile – parses .pm file as PAUSE does</p> <h2>SYNOPSIS</h2>
<pre><code>    use Parse::PMFile;
    my $parser = Parse::PMFile-&gt;new($metadata, {VERBOSE =&gt; 1});
    my $packages_info = $parser-&gt;parse($pmfile);
    # if you need info about invalid versions
    my ($packages_info, $errors) = $parser-&gt;parse($pmfile);
    # to check permissions
    my $parser = Parse::PMFile-&gt;new($metadata, {
        USERID =&gt; 'ISHIGAKI',
        PERMISSIONS =&gt; PAUSE::Permissions-&gt;new,
    });</code></pre><h2>DESCRIPTION</h2>
<p>The most of the code of this module is taken from the PAUSE code as of April 2013 almost verbatim. Thus, the heart of this module should be quite stable. However, I made it not to use pipe (&quot;-|&quot;) as well as I stripped database-related code. If you encounter any issue, that's most probably because of my modification.</p>
<p>This module doesn't provide features to extract a distribution or parse meta files intentionally.</p> <h2>METHODS</h2> <h3>new</h3>
<p>creates an object. You can also pass a hashref taken from META.yml etc, and an optional hashref. Options are:</p>
<dl> 
<dt>ALLOW_DEV_VERSION</dt> 
<dd>Parse::PMFile usually ignores a version with an underscore as PAUSE does (because it's for a developer release, and should not be indexed). Set this option to true if you happen to need to keep such a version for better analysis.</dd> 
<dt>VERBOSE</dt> 
<dd>Set this to true if you need to know some details.</dd> 
<dt>FORK</dt> 
<dd>As of version 0.17, Parse::PMFile stops forking while parsing a version for better performance. Parse::PMFile should return the same result no matter how this option is set, but if you do care, set this to true to fork as PAUSE does.</dd> 
<dt>USERID, PERMISSIONS</dt> 
<dd>As of version 0.21, Parse::PMFile checks permissions of a package if both USERID and PERMISSIONS (which should be an instance of PAUSE::Permissions) are provided. Unauthorized packages are removed.</dd> 
<dt>UNSAFE</dt> 
<dd>Parse::PMFile usually parses a module version in a Safe compartment. However, this approach doesn't work smoothly under older perls (prior to 5.10) plus some combinations of recent versions of Safe.pm (2.24 and above) and version.pm (0.9905 and above) for various reasons. As of version 0.27, Parse::PMFile simply uses &quot;eval&quot; to parse a version under older perls. If you want it to use always &quot;eval&quot; (even under recent perls), set this to true.</dd>
</dl> <h3>parse</h3>
<p>takes a path to a .pm file, and returns a hash reference that holds information for package(s) found in the file.</p> <h2>SEE ALSO</h2>
<p>Parse::LocalDistribution, PAUSE::Permissions</p>
<p>Most part of this module is derived from PAUSE and CPAN::Version.</p>
<p>&lt;https://github.com/andk/pause&gt;</p>
<p>&lt;https://github.com/andk/cpanpm&gt;</p> <h2>AUTHOR</h2>
<p>Andreas Koenig &lt;andreas.koenig@anima.de&gt;</p>
<p>Kenichi Ishigaki, &lt;ishigaki@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 1995 - 2013 by Andreas Koenig &lt;andk@cpan.org&gt; for most of the code.</p>
<p>Copyright 2013 by Kenichi Ishigaki for some.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 381:</dt> 
<dd>=pod directives shouldn't be over one line long! Ignoring all 10 lines of content</dd>
</dl>
