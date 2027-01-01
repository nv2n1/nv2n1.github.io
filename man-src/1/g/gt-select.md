---
title: "gt-select(1)"
name: "gt-select"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gt-select/"
description: "gt-select – Select certain features (specified by the used options) from given GFF3 file(s)."
---

<p>gt-select – Select certain features (specified by the used options) from given GFF3 file(s).</p> <h2>SYNOPSIS</h2>
<pre><code>gt select [option ...] [GFF3_file ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>-retainids</b> [<i>yes|no</i>]</p>
<p>when available, use the original IDs provided in the source file (memory consumption is proportional to the input file size(s)) (default: no)</p>
<p><b>-seqid</b> [<i>string</i>]</p>
<p>select feature with the given sequence ID (all comments are selected). (default: undefined)</p>
<p><b>-source</b> [<i>string</i>]</p>
<p>select feature with the given source (the source is column 2 in regular GFF3 lines) (default: undefined)</p>
<p><b>-contain</b> [<i>start</i> <i>end</i>]</p>
<p>select all features which are contained in the given range (default: undefined)</p>
<p><b>-overlap</b> [<i>start</i> <i>end</i>]</p>
<p>select all features which do overlap with the given range (default: undefined)</p>
<p><b>-strand</b> [<i>string</i>]</p>
<p>select all top-level features(i.e., features without parents) whose strand equals the given one (must be one of <i>+-.?</i>) (default: undefined)</p>
<p><b>-targetstrand</b> [<i>string</i>]</p>
<p>select all top-level features (i.e., features without parents) which have exactly one target attribute whose strand equals the given one (must be one of <i>+-.?</i>) (default: undefined)</p>
<p><b>-targetbest</b> [<i>yes|no</i>]</p>
<p>if multiple top-level features (i.e., features without parents) with exactly one target attribute have the same target_id, keep only the feature with the best score. If -targetstrand is used at the same time, this option is applied after -targetstrand. Memory consumption is proportional to the input file size(s). (default: no)</p>
<p><b>-hascds</b> [<i>yes|no</i>]</p>
<p>select all top-level features which do have a CDS child (default: no)</p>
<p><b>-maxgenelength</b> [<i>value</i>]</p>
<p>select genes up to the given maximum length (default: undefined)</p>
<p><b>-maxgenenum</b> [<i>value</i>]</p>
<p>select the first genes up to the given maximum number (default: undefined)</p>
<p><b>-mingenescore</b> [<i>value</i>]</p>
<p>select genes with the given minimum score (default: undefined)</p>
<p><b>-maxgenescore</b> [<i>value</i>]</p>
<p>select genes with the given maximum score (default: undefined)</p>
<p><b>-minaveragessp</b> [<i>value</i>]</p>
<p>set the minimum average splice site probability (default: undefined)</p>
<p><b>-rule_files</b></p>
<p>specify Lua filter rule files to be used for selection (terminate list with <i>--</i>)</p>
<p><b>-rule_logic</b> [<i>...</i>]</p>
<p>select how multiple Lua files should be combined choose from AND|OR (default: AND)</p>
<p><b>-dropped_file</b> [<i>filename</i>]</p>
<p>save non-selected features to file (default: undefined)</p>
<p><b>-v</b> [<i>yes|no</i>]</p>
<p>be verbose (default: no)</p>
<p><b>-o</b> [<i>filename</i>]</p>
<p>redirect output to specified file (default: undefined)</p>
<p><b>-gzip</b> [<i>yes|no</i>]</p>
<p>write gzip compressed output file (default: no)</p>
<p><b>-bzip2</b> [<i>yes|no</i>]</p>
<p>write bzip2 compressed output file (default: no)</p>
<p><b>-force</b> [<i>yes|no</i>]</p>
<p>force writing to output file (default: no)</p>
<p><b>-help</b></p>
<p>display help and exit</p>
<p><b>-version</b></p>
<p>display version information and exit</p>
<p>File format for option <i>-rule_files</i>:</p>
<p>The files supplied to option <i>-rule_files</i> define a function for filtering by user given criteria (see example below):</p>
 <pre>function filter(gn)
  target = &quot;exon&quot;
  for curnode in gn:children() do
    if (curnode:get_type() == target) then
      return false
    end
  end
  return true
end</pre> <p>The above function iterates over all children of <i>gn</i> and checks whether there is a node of type <i>exon</i>. If there is such a node the function returns <i>false</i>, indicating that the parent node <i>gn</i> will not be sorted out.</p>
<p>NOTE: The function must be named <i>filter</i> and must return <i>false</i>, indicating that the node survived the filtering process.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to https://github.com/genometools/genometools/issues.</p>
