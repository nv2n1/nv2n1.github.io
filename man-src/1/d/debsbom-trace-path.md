---
title: "debsbom-trace-path(1)"
name: "debsbom-trace-path"
section: "1"
letter: "d"
url: "/docs/linux/man/1-debsbom-trace-path/"
description: "debsbom-trace-path – debsbom trace-path command"
---

<p>debsbom-trace-path – debsbom trace-path command</p> <h2>SYNOPSIS</h2>
<pre><code>debsbom trace-path [-h] [-t {cdx,spdx}] [--format {text,json,ref,dot}]
                   [--mode {shortest,all-shortest,all}]
                   [bomin] source</code></pre><h2>DESCRIPTION</h2>
<p>Trace path between components</p>
<p>Processes an SBOM and a package identifier and emits paths from this package to the root. The textual outputs (text and ref) are not considered stable and should not be parsed. The JSON output is in json-lines format, whereby each line adheres to the <b>schema-download.json</b> schema.</p> <h3>JSON Output Schema</h3>
<p>When the application is run with JSON output enabled (via the <b>--json</b> flag), status messages are emitted as single-line JSON objects to standard output. Each line represents a single path from the package to the root.</p>
<p>The schema for these JSON objects is as follows:</p> 
<pre>{
  &quot;$schema&quot;: &quot;https://json-schema.org/draft/2020-12/schema&quot;,
  &quot;$id&quot;: &quot;https://raw.githubusercontent.com/siemens/debsbom/refs/heads/main/src/debsbom/schema/schema-trace-path.json&quot;,
  &quot;title&quot;: &quot;Trace Path Result&quot;,
  &quot;description&quot;: &quot;List of components on a path between a source and a destination component&quot;,
  &quot;type&quot;: &quot;array&quot;,
  &quot;items&quot;: {
    &quot;type&quot;: &quot;object&quot;,
    &quot;required&quot;: [
      &quot;name&quot;,
      &quot;ref&quot;
    ],
    &quot;properties&quot;: {
      &quot;name&quot;: {
        &quot;type&quot;: &quot;string&quot;,
        &quot;description&quot;: &quot;Name of the component&quot;
      },
      &quot;ref&quot;: {
        &quot;type&quot;: &quot;string&quot;,
        &quot;description&quot;: &quot;Reference identifier for the component&quot;
      },
      &quot;version&quot;: {
        &quot;type&quot;: [
          &quot;string&quot;,
          &quot;null&quot;
        ],
        &quot;description&quot;: &quot;Version of the component&quot;
      },
      &quot;maintainer&quot;: {
        &quot;type&quot;: [
          &quot;string&quot;,
          &quot;null&quot;
        ],
        &quot;description&quot;: &quot;Maintainer of the component&quot;
      },
      &quot;purl&quot;: {
        &quot;type&quot;: [
          &quot;string&quot;,
          &quot;null&quot;
        ],
        &quot;description&quot;: &quot;Package URL of the component&quot;
      }
    }
  }
}
</pre>
<h2>OPTIONS</h2>
<p><b>Positional Arguments</b></p>
 <dl> 
<dt><b>bomin</b></dt> 
<dd>sbom file(s) to process for 'bomin'. Use '-' to read from stdin</dd> 
<dt><b>source</b></dt> 
<dd>source node (PURL)</dd>
</dl>
<p><b>Named Arguments</b></p>
 <dl> 
<dt><b>-t<b>,</b><b> --sbom-type</b></b></dt> 
<dd>SBOM type to process (default: auto-detect), required when reading from stdin <p>Possible choices: cdx, spdx</p> </dd> 
<dt><b>--format='text'</b></dt> 
<dd>path output format (default: 'text') <p>Possible choices: text, json, ref, dot</p> </dd> 
<dt><b>--mode='shortest'</b></dt> 
<dd>Possible choices: shortest, all-shortest, all</dd>
</dl><h2>SEE ALSO</h2>
<p><b>debsbom-generate(1)</b></p> <h2>DEBSBOM</h2>
<p>Part of the <b>debsbom(1)</b> suite.</p> <h2>Author</h2>
<p>Christoph Steiger, Felix Moessbauer</p> <h2>Copyright</h2>
<p>2025, Siemens</p>
