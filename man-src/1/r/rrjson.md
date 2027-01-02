---
title: "rrjson(1)"
name: "rrjson"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rrjson/"
description: "rrjson – convert from/to miscellaneous JSON formats"
---

<p>rrjson – convert from/to miscellaneous JSON formats</p> <h2>SYNOPSIS</h2>
<p>Usage: script/rrjson.pl [options] file</p><pre><code>  Inputs
   --execute -e         args are JSON, not filenames
   --schema=XXX         optional JSON schema
  Output modes
   --rrjson             pretty printed RRJSON output (default)
   --rjson              pretty printed RJSON output
   --json               JSON output
   --json_xs            JSON_XS output
   --yaml               YAML output
   --toml               TOML output
   --no-pretty          compact (non-pretty) output
   --indent=N           indent for output
   --order              retain order of hash keys
   --dump               dump structure (Data::Printer)
   --dumper             dump structure (Data::Dumper)
  Parser options
   --strict             see the docs
  Miscellaneous
   --ident              shows identification
   --help               shows a brief help message and exits
   --verbose            provides more verbose information
   --quiet              runs as silently as possible</code></pre><h2>OPTIONS</h2>
<p>See SYNOPSIS.</p> <h2>DESCRIPTION</h2>
<p><b>rrjson</b> will read the given file and output it in the format designated by one of the output modes, see SYNOPSIS.</p>
<p>Default output format is RRJSON; default output is standard output.</p>
<p>If a schema is supplied, descriptions from the schema will be used to supply comments in the RRJSON output.</p> <h2>NOTES</h2>
<p>This script is slightly different from the one shipped with the JSON::Relaxed package, but should be functionally equivalent.</p>
