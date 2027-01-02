---
title: "debsbom-download(1)"
name: "debsbom-download"
section: "1"
letter: "d"
url: "/docs/linux/man/1-debsbom-download/"
description: "debsbom-download – debsbom download command"
---

<p>debsbom-download – debsbom download command</p> <h2>SYNOPSIS</h2>
<pre><code>debsbom download [-h] [-t {cdx,spdx}] [--outdir OUTDIR] [--sources]
                 [--binaries] [--skip-pkgs SKIP]
                 [--resolver {debian-snapshot}]
                 [bomin]</code></pre><h2>DESCRIPTION</h2>
<p>Download referenced packages</p>
<p>Processes a SBOM and downloads the referenced packages. If no SBOM is provided, it reads line separated entries (name version arch) from stdin to define what shall be downloaded.</p> <h3>JSON Output Schema</h3>
<p>When the application is run with JSON output enabled (via the <b>--json</b> flag), status messages are emitted as single-line JSON objects to standard output. Each line represents a distinct package download operation.</p>
<p>The schema for these JSON objects is as follows:</p> 
<pre>{
  &quot;$schema&quot;: &quot;https://json-schema.org/draft/2020-12/schema&quot;,
  &quot;$id&quot;: &quot;https://raw.githubusercontent.com/siemens/debsbom/refs/heads/main/src/debsbom/schema/schema-download.json&quot;,
  &quot;title&quot;: &quot;Download Result&quot;,
  &quot;description&quot;: &quot;The result of a download operation including the status, package name, package version, file name and file path.&quot;,
  &quot;type&quot;: &quot;object&quot;,
  &quot;properties&quot;: {
    &quot;status&quot;: {
      &quot;description&quot;: &quot;The status of the download operation.&quot;,
      &quot;enum&quot;: [
        &quot;ok&quot;,
        &quot;not_found&quot;,
        &quot;checksum_mismatch&quot;
      ]
    },
    &quot;package&quot;: {
      &quot;type&quot;: &quot;object&quot;,
      &quot;description&quot;: &quot;An object identifying the package.&quot;,
      &quot;properties&quot;: {
        &quot;name&quot;: {
          &quot;type&quot;: &quot;string&quot;,
          &quot;description&quot;: &quot;The name of the package.&quot;
        },
        &quot;version&quot;: {
          &quot;type&quot;: &quot;string&quot;,
          &quot;description&quot;: &quot;The version of the package.&quot;
        },
        &quot;purl&quot;: {
          &quot;type&quot;: &quot;string&quot;,
          &quot;description&quot;: &quot;The package url of the package.&quot;
        }
      },
      &quot;required&quot;: [
        &quot;name&quot;,
        &quot;version&quot;,
        &quot;purl&quot;
      ]
    },
    &quot;filename&quot;: {
      &quot;type&quot;: &quot;string&quot;,
      &quot;description&quot;: &quot;The name of the processed file or an empty string if the package is unavailable.&quot;
    },
    &quot;path&quot;: {
      &quot;type&quot;: &quot;string&quot;,
      &quot;description&quot;: &quot;The absolute path to the downloaded file on success.&quot;
    }
  },
  &quot;required&quot;: [
    &quot;status&quot;,
    &quot;package&quot;
  ]
}
</pre>
<h3>Fields</h3> <dl> 
<dt>•</dt> 
<dd><b>status</b>: The status of the download operation. This field will contain one of the following predefined values from the <b>DownloadStatus</b> enum:</dd>
</dl> <ul> <li><b>&quot;ok&quot;</b>: The file was either successfully downloaded or found in the cache, and the checksum was verified.</li> <li><b>&quot;checksum_mismatch&quot;</b>: The downloaded file's checksum did not match the expected value.</li> <li><b>&quot;not_found&quot;</b>: The requested file or package could not be located.</li>
</ul>
<ul> <li><b>package</b>: An object identifying the package, including the name and the version as a string.</li> <li><b>filename</b>: The name of the processed file or an empty string if the package is unavailable.</li> <li><b>path</b>: The absolute path to the downloaded file or an empty string if nothing could be downloaded.</li>
</ul><h2>OPTIONS</h2>
<p><b>Positional Arguments</b></p>
 <dl> 
<dt><b>bomin</b></dt> 
<dd>sbom file(s) to process for 'bomin'. Use '-' to read from stdin</dd>
</dl>
<p><b>Named Arguments</b></p>
 <dl> 
<dt><b>-t<b>,</b><b> --sbom-type</b></b></dt> 
<dd>SBOM type to process (default: auto-detect), required when reading from stdin <p>Possible choices: cdx, spdx</p> </dd> 
<dt><b>--outdir='downloads'</b></dt> 
<dd>directory to store downloaded files</dd> 
<dt><b>--sources=False</b></dt> 
<dd>operate only on source packages (skip binaries)</dd> 
<dt><b>--binaries=False</b></dt> 
<dd>operate only on binary packages (skip sources)</dd> 
<dt><b>--skip-pkgs</b></dt> 
<dd>packages to exclude from the download, in package-list format</dd> 
<dt><b>--resolver='debian-snapshot'</b></dt> 
<dd>resolver to use to find upstream packages (default: 'debian-snapshot') <p>Possible choices: debian-snapshot</p> </dd>
</dl><h2>SEE ALSO</h2>
<p><b>debsbom-generate(1)</b></p> <h2>DEBSBOM</h2>
<p>Part of the <b>debsbom(1)</b> suite.</p> <h2>Author</h2>
<p>Christoph Steiger, Felix Moessbauer</p> <h2>Copyright</h2>
<p>2025, Siemens</p>
