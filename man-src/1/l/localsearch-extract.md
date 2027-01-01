---
title: "localsearch-extract(1)"
name: "localsearch-extract"
section: "1"
letter: "l"
url: "/docs/linux/man/1-localsearch-extract/"
description: "localsearch-extract – Show metadata extractor output."
---

<p>localsearch-extract – Show metadata extractor output.</p> <h2>SYNOPSYS</h2>
<p><b>localsearch extract</b> <i>FILE</i></p> <h2>DESCRIPTION</h2>
<p><b>localsearch extract</b> reads the file provided and extracts any metadata it can from this file, then displays the metadata on standard output.</p>
<p>The metadata is displayed as RDF data, equivalent to the data inserted in the indexer database relative to the extracted file metadata. This RDF data can feasibly be imported in a compatible triple store.</p>
<p>The actual metadata extraction is done by a separate sandboxed process.</p> <h2>OPTIONS</h2>
<p><b>-o, --output-format=&lt;</b><b></b><i>FORMAT</i><b>&gt;</b></p>
<p>Choose which format to use to output results. Supported formats are <i>turtle</i>, <i>trig</i> and <i>json-ld</i>.</p> <h2>EXAMPLES</h2>
<p>Using command line to extract metadata from a file</p>
<p>$ localsearch extract /path/to/some/file.mp3</p> <h2>SEE ALSO</h2>
<p><b>localsearch status</b>(1), <b>localsearch info</b>(1).</p>
