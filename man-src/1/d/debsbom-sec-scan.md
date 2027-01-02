---
title: "debsbom-sec-scan(1)"
name: "debsbom-sec-scan"
section: "1"
letter: "d"
url: "/docs/linux/man/1-debsbom-sec-scan/"
description: "debsbom-sec-scan – debsbom sec-scan command"
---

<p>debsbom-sec-scan – debsbom sec-scan command</p> <h2>SYNOPSIS</h2>
<pre><code>debsbom sec-scan [-h] [-t {cdx,spdx}] [--author AUTHOR]
                 [--default-product {component,distribution}]
                 [--product PRODUCT] [--db DB] [--distro DISTRO] [--update-db]
                 [--filter FILTER] [-f {text,json,sarif,vex}]
                 [--min-urgency {high,medium,low,unimportant,end-of-life,not-yet-assigned}]
                 [--tracker TRACKER] [--with-paths-to-root]
                 [bomin]</code></pre><h2>DESCRIPTION</h2>
<p>Check sbom for security vulnerabilities</p>
<p>Scans packages from an SBOM for security vulnerabilities.</p> <h3>JSON Output Schema</h3>
<p>When the application is run with JSON output enabled (via the <b>--json</b> flag), status messages are emitted as single-line JSON objects to standard output. Each line represents a distinct scan result (e.g. vulnerability affecting a package).</p>
<p>The schema for these JSON objects is as follows:</p> 
<pre>{
  &quot;$schema&quot;: &quot;https://json-schema.org/draft/2020-12/schema&quot;,
  &quot;$id&quot;: &quot;https://raw.githubusercontent.com/siemens/debsbom/refs/heads/main/src/debsbom/schema/schema-sec-scan.json&quot;,
  &quot;title&quot;: &quot;Security Scan Result&quot;,
  &quot;definitions&quot;: {
    &quot;vulnerability&quot;: {
      &quot;type&quot;: &quot;object&quot;,
      &quot;required&quot;: [
        &quot;id&quot;,
        &quot;status&quot;,
        &quot;urgency&quot;,
        &quot;tracker&quot;
      ],
      &quot;properties&quot;: {
        &quot;id&quot;: {
          &quot;type&quot;: &quot;string&quot;,
          &quot;description&quot;: &quot;Vulnerability identifier (CVE or temporary ID)&quot;
        },
        &quot;status&quot;: {
          &quot;type&quot;: &quot;string&quot;,
          &quot;enum&quot;: [
            &quot;resolved&quot;,
            &quot;undetermined&quot;,
            &quot;open&quot;
          ],
          &quot;description&quot;: &quot;Current vulnerability status&quot;
        },
        &quot;urgency&quot;: {
          &quot;type&quot;: &quot;string&quot;,
          &quot;enum&quot;: [
            &quot;high&quot;,
            &quot;medium&quot;,
            &quot;low&quot;,
            &quot;unimportant&quot;,
            &quot;end-of-life&quot;,
            &quot;not-yet-assigned&quot;
          ],
          &quot;description&quot;: &quot;Urgency level&quot;
        },
        &quot;fixed-in&quot;: {
          &quot;type&quot;: [
            &quot;string&quot;
          ],
          &quot;description&quot;: &quot;Version in which the vulnerability is fixed&quot;
        },
        &quot;desc&quot;: {
          &quot;type&quot;: [
            &quot;string&quot;
          ],
          &quot;description&quot;: &quot;Vulnerability description&quot;
        },
        &quot;tracker&quot;: {
          &quot;type&quot;: [
            &quot;string&quot;
          ],
          &quot;format&quot;: &quot;uri&quot;,
          &quot;description&quot;: &quot;URL to the vulnerability tracker entry&quot;
        },
        &quot;debianbug&quot;: {
          &quot;type&quot;: &quot;integer&quot;,
          &quot;description&quot;: &quot;Debian bug id&quot;
        },
        &quot;bugreport&quot;: {
          &quot;type&quot;: [
            &quot;string&quot;
          ],
          &quot;format&quot;: &quot;uri&quot;,
          &quot;description&quot;: &quot;URL to the debian bug tracker entry&quot;
        },
        &quot;nodsa&quot;: {
          &quot;type&quot;: [
            &quot;string&quot;
          ],
          &quot;description&quot;: &quot;Reason why no DSA is issued&quot;
        }
      },
      &quot;additionalProperties&quot;: false
    },
    &quot;pathsToRoot&quot;: {
      &quot;type&quot;: &quot;object&quot;,
      &quot;properties&quot;: {
        &quot;allShortest&quot;: {
          &quot;type&quot;: &quot;array&quot;,
          &quot;items&quot;: {
            &quot;$ref&quot;: &quot;schema-trace-path.json&quot;
          }
        }
      }
    }
  },
  &quot;type&quot;: &quot;object&quot;,
  &quot;required&quot;: [
    &quot;package&quot;,
    &quot;purl&quot;,
    &quot;vulnerability&quot;
  ],
  &quot;properties&quot;: {
    &quot;package&quot;: {
      &quot;type&quot;: &quot;string&quot;,
      &quot;description&quot;: &quot;Package name and version&quot;
    },
    &quot;purl&quot;: {
      &quot;type&quot;: &quot;string&quot;,
      &quot;description&quot;: &quot;Package URL (PURL) identifier&quot;
    },
    &quot;vulnerability&quot;: {
      &quot;$ref&quot;: &quot;#/definitions/vulnerability&quot;
    },
    &quot;pathsToRoot&quot;: {
      &quot;$ref&quot;: &quot;#/definitions/pathsToRoot&quot;
    }
  },
  &quot;additionalProperties&quot;: false
}
</pre>
<h2>OPTIONS</h2>
<p><b>Positional Arguments</b></p>
 <dl> 
<dt><b>bomin</b></dt> 
<dd>sbom file(s) to process for 'bomin'. Use '-' to read from stdin</dd>
</dl>
<p><b>Named Arguments</b></p>
 <dl> 
<dt><b>-t<b>,</b><b> --sbom-type</b></b></dt> 
<dd>SBOM type to process (default: auto-detect), required when reading from stdin <p>Possible choices: cdx, spdx</p> </dd> 
<dt><b>--author</b></dt> 
<dd>author of the document (-f vex only)</dd> 
<dt><b>--default-product='component'</b></dt> 
<dd>controls whether the component or distribution is used as the product in VEX statements (-f vex only, default: 'component') <p>Possible choices: component, distribution</p> </dd> 
<dt><b>--product</b></dt> 
<dd>product to use in VEX statements, overwrites the behavior of --default-product (-f vex only)</dd> 
<dt><b>--db=~/.cache/debsbom/security-tracker.json</b></dt> 
<dd>path to Debian security tracker JSON database (default: ~/.cache/debsbom/security-tracker.json)</dd> 
<dt><b>--distro='trixie'</b></dt> 
<dd>Debian distribution to check (default: 'trixie')</dd> 
<dt><b>--update-db=False</b></dt> 
<dd>download the security tracker database (from --tracker) and store it at the path specified by --db</dd> 
<dt><b>--filter</b></dt> 
<dd>limit search to a specific package name</dd> 
<dt><b>-f='text'<b>,</b><b> --format='text'</b></b></dt> 
<dd>output format (default: 'text') <p>Possible choices: text, json, sarif, vex</p> </dd> 
<dt><b>--min-urgency='not-yet-assigned'</b></dt> 
<dd>filter CVEs by urgency (default: 'not-yet-assigned') <p>Possible choices: high, medium, low, unimportant, end-of-life, not-yet-assigned</p> </dd> 
<dt><b>--tracker='https://security-tracker.debian.org/tracker'</b></dt> 
<dd>URL of upstream debian security tracker (default: 'https://security-tracker.debian.org/tracker')</dd> 
<dt><b>--with-paths-to-root=False</b></dt> 
<dd>emit path from component to root per affected package (-f json only)</dd>
</dl><h2>SEE ALSO</h2>
<p><b>debsbom-generate(1)</b></p> <h2>DEBSBOM</h2>
<p>Part of the <b>debsbom(1)</b> suite.</p> <h2>Author</h2>
<p>Christoph Steiger, Felix Moessbauer</p> <h2>Copyright</h2>
<p>2025, Siemens</p>
