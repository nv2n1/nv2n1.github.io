---
title: "gt_mpi_gather(1)"
name: "gt_mpi_gather"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gt_mpi_gather/"
description: "gt_mpi_gather – MPI gatherer for GenomicsDB"
---

<p>gt_mpi_gather – MPI gatherer for GenomicsDB</p> <h2>SYNOPSIS</h2>
<pre><code>gt_mpi_gather [options]</code></pre><h2>OPTIONS</h2>
<dl> 
 
<dd>--help, -h</dd> 
 
<dd>Print a usage message summarizing options available and exit</dd> 
 
<dd>--json-config=&lt;query json file&gt;, -j &lt;query json file&gt;</dd> 
 
<dd>Can specify workspace, array, query_column_ranges, query_row_ranges, vid_mapping_file, callset_mapping_file, query_attributes, query_filter, reference_genome, etc. as fields in the json file e.g.</dd>
</dl>
<dl> 
<dt>{ &quot;workspace&quot; : &quot;/tmp/ws&quot;,</dt> 
<dd>&quot;array&quot; : &quot;t0_1_2&quot;, &quot;query_column_ranges&quot; : [ [ [0, 100 ], 500 ] ], &quot;query_row_ranges&quot; : [ [ [0, 2 ] ], &quot;vid_mapping_file&quot; : &quot;/tests/inputs/vid.json&quot;, &quot;callset_mapping_file&quot;: &quot;/tests/inputs/callset_mapping.json&quot;, &quot;query_attributes&quot; : [ &quot;REF&quot;, &quot;ALT&quot;, &quot;BaseQRankSum&quot;, &quot;MQ&quot;, &quot;MQ0&quot;, &quot;ClippingRankSum&quot;, &quot;MQRankSum&quot;, &quot;ReadPosRankSum&quot;, &quot;DP&quot;, &quot;GT&quot;, &quot;GQ&quot;, &quot;SB&quot;, &quot;AD&quot;, &quot;PL&quot;, &quot;DP_FORMAT&quot;, &quot;MIN_DP&quot; ] }</dd>
<dd>--loader-json-config=&lt;loader json file&gt;, -l &lt;loader json file&gt;</dd> 
 
<dd>Optional, if vid_mapping_file and callset_mapping_file fields are specified in the query json file</dd> 
 
<dd>--workspace=&lt;workspace dir&gt;, -w &lt;GenomicsDB workspace dir&gt;</dd> 
 
<dd>Optional, if workspace is specified in any of the json config files</dd> 
 
<dd>--array=&lt;array dir&gt;, -A &lt;GenomicsDB array dir&gt;</dd> 
 
<dd>Optional, if array is specified in any of the json config files</dd> 
 
<dd>--print-calls</dd> 
 
<dd>Optional, prints VariantCalls in a JSON format</dd> 
 
<dd>--print-csv</dd> 
 
<dd>Optional, outputs CSV with the fields and the order of CSV lines determined by the query attributes</dd> 
 
<dd>--produce-Broad-GVCF</dd> 
 
<dd>Optional, produces combined gVCF from the GenomicsDB data constrained by the query configuration --output-format=&lt;output_format&gt;, -O &lt;output_format&gt;</dd></dl>
<dl> 
<dt>used with --produce-Broad-GVCF</dt> 
<dd>Output format can be one of the following strings: &quot;z[0-9]&quot; (compressed VCF),&quot;b[0-9]&quot; (compressed BCF) or &quot;bu&quot; (uncompressed BCF). Default is uncompressed VCF if not specified.</dd>
<dd>--produce-histogram</dd> 
 
<dd>Optional</dd> 
 
<dd>--produce-interesting-positions</dd> 
 
<dd>Optional</dd> 
 
<dd>--version Print version and exit</dd> 
 
<dd>If none of the print/produce arguments are specified, the tool prints all the Variants constrained by the query configuration in a JSON format</dd> 
 
<dd>Parallel Querying</dd> 
 
<dd>MPI could be used for parallel querying, e.g. mpirun <b>-n</b> &lt;num_processes&gt; <b>-hostfile</b> &lt;hostfile&gt; ./bin/gt_mpi_gather <b>-j</b> &lt;query.json&gt; <b>-l</b> &lt;loader.json&gt; [&lt;other_args&gt;]</dd></dl>
