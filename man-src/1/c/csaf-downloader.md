---
title: "csaf-downloader(1)"
name: "csaf-downloader"
section: "1"
letter: "c"
url: "/docs/linux/man/1-csaf-downloader/"
description: "csaf-downloader – CSAF Downloader"
---

<p>csaf-downloader – CSAF Downloader</p> <h2>SYNOPSIS</h2>
<pre><code>    csaf-downloader --url URL
    csaf-downloader --config FILE
    csaf-downloader [--help|--man|--version]
    Options:
      -u, --url=URL                "provider-metadata.json", "index.txt" or ROLIE feed URL
      -d, --directory=PATH          Output directory
      -k, --insecure                Skip TLS verification
          --parallel-downloads=NUM  Number of parallel downloads (default: 10)
          --validate=[type]         Validate CSAF document (type: schema, mandatory, optional, informative)
          --signature-check         Enable GPG signature check
          --integrity-check         Enable SHA-(256|512) integrity check
          --include=REGEXP          Include file
          --exclude=REGEXP          Exclude file
          --after=DATE              Download CSAF documents more recent than a specific date
          --before=DATE             Download CSAF documents older than a specific date
      -v, --verbose                 Verbose
          --config=FILE             Configuration file
          --help                    Brief help message
          --man                     Full documentation
          --version                 Print version</code></pre><h2>DESCRIPTION</h2>
<p>&quot;csaf-downloader&quot; CSAF Downloader</p> <h2>EXAMPLES</h2>
<p>Download using &quot;index.txt&quot; file</p>

<pre>    $ csaf-downloader -u https://security.acme.tld/advisories/csaf/index.txt
</pre>
<p>Download using &quot;provider-metadata.json&quot; with ROLIE feed document:</p>

<pre>    $ csaf-downloader -u https://psirt.domain.tld/advisories/csaf/provider-metadata.json
</pre>
<p>Download using ROLIE feed document:</p>

<pre>    $ csaf-downloader -u https://psirt.domain.tld/advisories/csaf/feed-tlp-white.json
</pre>
<p>Download CSAF documents more recent than a specific date:</p>

<pre>    $ csaf-downloader -u https://psirt.domain.tld/advisories/csaf/feed-tlp-white.json --after 2024-10-01
</pre> <h2>SEE ALSO</h2>
<p>csaf-rolie</p> <h2>AUTHOR</h2>
<p>Giuseppe Di Terlizzi &lt;https://metacpan.org/author/gdt&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright © 2023-2025 Giuseppe Di Terlizzi &lt;https://metacpan.org/author/gdt&gt;</p>
<p>You may use and distribute this module according to the same terms that Perl is distributed under.</p>
