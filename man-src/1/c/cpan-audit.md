---
title: "cpan-audit(1)"
name: "cpan-audit"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cpan-audit/"
description: "cpan-audit – Audit CPAN modules"
---

<p>cpan-audit – Audit CPAN modules</p> <h2>SYNOPSIS</h2>
<p>cpan-audit [command] [options]</p><p>Commands:</p><pre><code>    module         [version range]    audit module with optional version range (all by default)
    modules        [version range]    audit module list with optional version range (all by default)
    dist|release   [version range]    audit distribution with optional version range (all by default)
    deps           [directory]        audit dependencies from the directory (. by default)
    installed                         audit all installed modules
    show           [advisory id]      show information about specific advisory</code></pre><p>Options:</p><pre><code>    --ascii               use ascii output
    --fresh|f             check the database for freshness (CPAN::Audit::FreshnessCheck)
    --help|h              show the help message and exit
    --no-color            switch off colors
    --no-corelist         ignore modules bundled with perl version
    --perl                include perl advisories
    --quiet               be quiet (overrules --verbose)
    --verbose             be verbose (off if --quiet in effect)
    --version             show the version and exit
    --exit-zero           always exit with 0 even if advisories are reported
    --exclude &lt;str&gt;       exclude/ignore the specified advisory/cve (multiple)
    --exclude-file &lt;file&gt; read exclude/ignore patterns from file
    --json                output JSON</code></pre><p>Examples:</p><pre><code>    cpan-audit dist Catalyst-Runtime
    cpan-audit dist Catalyst-Runtime 7.0
    cpan-audit dist Catalyst-Runtime '&gt;5.48'
    cpan-audit module Catalyst 7.0
    cpan-audit modules "Catalyst;7.0" "Mojolicious;&gt;8.40,&lt;9.20"
    cpan-audit deps .
    cpan-audit deps /path/to/distribution
    cpan-audit installed
    cpan-audit installed local/
    cpan-audit installed local/ --exclude CVE-2011-4116
    cpan-audit installed local/ --exclude CVE-2011-4116 --exclude CVE-2011-123
    cpan-audit installed local/ --exclude-file ignored-cves.txt
    cpan-audit installed --json
    cpan-audit installed --json --exit-zero
    cpan-audit show CPANSA-Mojolicious-2018-03</code></pre><h2>DESCRIPTION</h2>
<p>&quot;cpan-audit&quot; is a command line application that checks the modules or distributions for known vulnerabilities. It is using its internal database that is automatically generated from a hand-picked database &lt;https://github.com/briandfoy/cpan-security-advisory&gt;.</p>
<p>&quot;cpan-audit&quot; does not connect to anything, that is why it is important to keep it up to date. Every update of the internal database is released as a new version. Ensure that you have the latest database by updating CPAN::Audit frequently; the database can change daily. You can use enable a warning for a possibly out-of-date database by adding &quot;--fresh&quot;, which warns if the database version is older than a month:</p>

<pre>        % cpan-audit --fresh ...
        % cpan-audit -f ...
        % env CPAN_AUDIT_FRESH_DAYS=7 cpan-audit -f ...
</pre> <h3>Finding dependencies</h3>
<p>&quot;cpan-audit&quot; can automatically detect dependencies from the following sources:</p>
<dl> 
<dt>&quot;Carton&quot;</dt> 
<dd>Parses <i>cpanfile.snapshot</i> file and checks the distribution versions.</dd> 
<dt><i>cpanfile</i></dt> 
<dd>Parses <i>cpanfile</i> taking into account the required versions.</dd>
</dl>
<p>It is assumed that if the required version of the module is less than a version of a release with a known vulnerability fix, then the module is considered affected.</p> <h3>JSON data</h3>
<p>If you request JSON output, the data looks like:</p>

<pre>    {
      &quot;meta&quot; : {
          ... meta information ...
      &quot;dists&quot;: {
        &quot;&lt;distribution1&gt;&quot;: {
          ... distribution info ...
        }
      }
      &quot;errors&quot; : [
        ... list of errors - if any ...
      ]
    }
</pre>
<p><i>Meta information</i></p>
<p>The meta data contains information about the run of &quot;cpan-audit&quot;.</p>

<pre>    {
      &quot;args&quot;: [
        &quot;Mojo::File&quot;,
        &quot;Mojo::UserAgent&quot;,
        &quot;LWP::UserAgent&quot;
      ],
      &quot;cpan_audit&quot;: {
        &quot;version&quot;: &quot;20230601.002&quot;
      },
      &quot;total_advisories&quot;: 19,
      &quot;command&quot;: &quot;modules&quot;
    }
</pre>
<p>These information are shown:</p>
<ul> <li>cpan_audit <p>The version of &quot;cpan_audit&quot; that is used for the audit</p> </li> <li>command <p>The command of &quot;cpan_audit&quot; that was run</p> </li> <li>args <p>Arguments for the command</p> </li> <li>total_advisories <p>Number of found advisories</p> </li>
</ul>
<p><i>Distribution information</i></p>
<p>For each distribution where at least one advisory was found, the JSON looks like:</p>

<pre>    &quot;Dist-Name&quot;: {
      &quot;queried_modules&quot;: [
        &quot;Queried::Namespace&quot;
      ],
      &quot;version&quot;: &quot;Any&quot;,
      &quot;advisories&quot;: [
        {
          ... advisory data as in the audit database ...
        },
          ... more advisories ...
      ]
    },
</pre>
<p>The advisory data is basically the data from the database. So this depends on what is known for the given advisory.</p>
<p>The distribution information contains:</p>
<ul> <li>version <p>The version (range) that is checked for advisories. If there's no version specified, all versions are checked and the version is report as &quot;Any&quot;.</p> </li> <li>queried_modules <p>The actual namespaces queried, either from the command line or another source, such as a <i>cpanfile</i>.</p> </li> <li>advisories <p>A list of all vulnerabilities found for the version range</p> </li>
</ul> <h3>Exit values</h3>
<p>In prior versions, &quot;cpan-audit&quot; exited with the number of advisories it found. Starting with 1.001, if there are advisories found, &quot;cpan-audit&quot; exits with 64 added to that number. The maximum number of reported advisories is 62, since values over 126 are spoken for.</p>
<p>If the option &quot;--exit-zero&quot; is set &quot;cpan-audit&quot; exits always with a normal exit code (0). This allows you to use &quot;cpan-audit&quot; in build environments together with bash exit mode activated (&quot;set -e&quot;).</p>
<ul> <li>0 - no advisories found</li> <li>2 - problem with program invocation, such as bad switches or values</li> <li>64+n - advisories found. Subtract 64 to get the advisory count, up to 62 advisories</li> <li>255 - unspecified program error</li>
</ul> <h2>LICENSE</h2>
<p>Copyright (C) Viacheslav Tykhanovskyi.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
