---
title: "purl-tool(1)"
name: "purl-tool"
section: "1"
letter: "p"
url: "/docs/linux/man/1-purl-tool/"
description: "purl-tool – Package URL tool"
---

<p>purl-tool – Package URL tool</p> <h2>SYNOPSIS</h2>
<pre><code>    purl-tool [OPTIONS]...STRING
    purl-tool --type STRING [--namespace STRING] --name STRING [--version STRING] [--subpath STRING] [--qualifier KEY=VALUE [...]]
    purl-tool [--help|--man|-v]
    Options:
          --info TYPE               Display information about provided PURL type
          --list                    Display known PURL type
          --help                    Brief help message
          --man                     Full documentation
          -v                        Print version
      -q, --quiet                   Suppress output
    "purl" string encode options:
          --type=STRING             Type
          --namespace=STRING        Namespace (optional)
          --name=STRING             Name
          --version=STRING          Version (optional)
          --qualifier KEY=VALUE     Qualifier key-value (optional)
    "purl" string decode options:
          --download-url            Download URL
          --repository-url          Repository URL
      -0, --null                    Return NULL char instead of new line
          --format=FORMAT           Output format
          --dumper                  Data::Dumper format (--format=dumper)
          --json                    JSON output format (--format=json)
          --yaml                    YAML output format (--format=yaml)
          --env                     ENV output format (--format=env)
    "purl" validation options:
          --validate                Validate a PURL string and return the exit code
    Examples:
    Parse the given Package URL string and return JSON and send the STDOUT to jq:
        purl-tool pkg:cpan/GDT/URI-PackageURL@2.24 --json | jq
    Download the package from the repository using PURL string:
        wget $(purl-tool pkg:cpan/GDT/URI-PackageURL@2.24 --download-url)
    Create a canonical PURL string
        purl-tool --type cpan \
                  --namespace GDT \
                  --name URI-PackageURL \
                  --version 2.24
    Validate a PURL string:
        if $(purl-tool $PURL_STRING --validate -q); then
            echo "PURL string is valid"
        else
            echo "PURL string is not valid"
        fi
    Display information about provided PURL type (allowed components, repository,
    examples, etc.):
        purl-tool --info rpm
    Display all known PURL types:
        purl-tool --list</code></pre><h2>DESCRIPTION</h2>
<p>&quot;purl-tool&quot; Package URL tool</p>
<p>A Package URL (aka &quot;purl&quot;) is a URL string used to identify and locate a software package in a mostly universal and uniform way across programing languages, package managers, packaging conventions, tools, APIs and databases.</p>
<p>&lt;https://github.com/package-url/purl-spec&gt;</p>
<p>A purl is a URL composed of seven components:</p>

<pre>    scheme:type/namespace/name@version?qualifiers#subpath
</pre>
<p>Components are separated by a specific character for unambiguous parsing.</p>
<p>The definition for each components is:</p>
<ul> <li>&quot;scheme&quot;: this is the URL scheme with the constant value of &quot;pkg&quot;. One of the primary reason for this single scheme is to facilitate the future official registration of the &quot;pkg&quot; scheme for package URLs. Required.</li> <li>&quot;type&quot;: the package &quot;type&quot; or package &quot;protocol&quot; such as cpan, maven, npm, nuget, gem, pypi, etc. Required.</li> <li>&quot;namespace&quot;: some name prefix such as a Maven groupid, a Docker image owner, a GitHub user or organization. Optional and type-specific.</li> <li>&quot;name&quot;: the name of the package. Required.</li> <li>&quot;version&quot;: the version of the package. Optional.</li> <li>&quot;qualifiers&quot;: extra qualifying data for a package such as an OS, architecture, a distro, etc. Optional and type-specific.</li> <li>&quot;subpath&quot;: extra subpath within a package, relative to the package root. Optional.</li>
</ul> <h2>EXAMPLES</h2>
<p>Parse the given PURL string and return JSON and send the STDOUT to jq:</p>

<pre>    purl-tool pkg:cpan/GDT/URI-PackageURL@2.24 --json | jq
</pre>
<p>Download the package from the repository using Package URL string:</p>

<pre>    wget $(purl-tool pkg:cpan/GDT/URI-PackageURL@2.24 --download-url)
</pre>
<p>Create a canonical Package URL string:</p>

<pre>    purl-tool --type cpan \
              --namespace GDT \
              --name URI-PackageURL \
              --version 2.24
</pre>
<p>Display information about provided PURL type (allowed components, repository, examples, etc.):</p>

<pre>    purl-tool --info rpm
</pre> <h2>AUTHOR</h2>
<p>Giuseppe Di Terlizzi &lt;https://metacpan.org/author/gdt&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright © 2022-2025 Giuseppe Di Terlizzi &lt;https://metacpan.org/author/gdt&gt;</p>
<p>You may use and distribute this module according to the same terms that Perl is distributed under.</p>
