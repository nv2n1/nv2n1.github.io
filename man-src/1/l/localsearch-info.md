---
title: "localsearch-info(1)"
name: "localsearch-info"
section: "1"
letter: "l"
url: "/docs/linux/man/1-localsearch-info/"
description: "localsearch-info – Retrieve information available for files and resources."
---

<p>localsearch-info – Retrieve information available for files and resources.</p> <h2>SYNOPSIS</h2>
<pre><code>localsearch info [options...] &lt;file1&gt; [[file2] ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>localsearch info</b> asks for all the known metadata available for the given <i>file</i>.</p>
<p>Multiple <i>file</i> arguments can be provided to retrieve information about multiple files.</p>
<p>The <i>file</i> argument can be either a local path or a URI. It also does not have to be an absolute path.</p> <h2>OPTIONS</h2>
<p><b>-f, --full-namespaces</b></p>
<p>By default, all keys and values reported about any given <i>file</i> are returned in shortened form, for example, <i>nie:title</i> is shown instead of <i>http://tracker.api.gnome.org/ontology/v3/nie#title</i>. This makes things much easier to see generally and the output is less cluttered. This option reverses that so FULL namespaces are shown instead.</p>
<p><b>-c, --plain-text-content</b></p>
<p>If the resource being displayed has nie:PlainTextContent (i.e. information about the content of the resource, which could be the contents of a file on the disk), then this option displays that in the output.</p>
<p><b>-m, --mount=&lt;</b><b></b><i>FILE</i><b>&gt;</b></p>
<p>If a removable device mount path is specified, the information will be retrieved from the specific database for this mount point. If it is not specified, the data will be obtained from the main instance.</p>
<p><b>-o, --output-format=&lt;</b><b></b><i>FORMAT</i><b>&gt;</b></p>
<p>Choose which format to use to output results. Supported formats are <i>turtle</i>, <i>trig</i> and <i>json-ld</i>.</p>
<p><b>-e, --eligible=&lt;</b><b></b><i>FILE</i><b>&gt;</b></p>
<p>Checks whether a file is eligible for indexing. There might be a number of factors why it is not, e.g. being in a non-indexed folder, via configuration or filters.</p> <h2>SEE ALSO</h2>
<p><b>tinysparql sparql</b>(1).</p>
<p><b>http://nepomuk.semanticdesktop.org/</b> <b>http://www.w3.org/TR/rdf-sparql-query/</b></p>
