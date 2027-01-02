---
title: "dsc-datatool(1)"
name: "dsc-datatool"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dsc-datatool/"
description: "dsc-datatool – Tool for converting, exporting, merging and transforming DSC data."
---

<p>dsc-datatool – Tool for converting, exporting, merging and transforming DSC data.</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>dsc-datatool</code></td> <td>[<b>-h</b>] [<b>-c</b> <i>CONF</i>] [<b>-s</b> <i>SERVER</i>] [<b>-n</b> <i>NODE</i>] [<b>-x</b> <i>XML</i>] [<b>-d</b> <i>DAT</i>] [<b>--dataset</b> <i>DATASET</i>] [<b>-o</b> <i>OUTPUT</i>] [<b>-t</b> <i>TRANSFORM]</i>] [<b>-g</b> <i>GENERATOR</i>] [<b>--list</b>] [<b>--skipped-key</b> <i>SKIPPED_KEY</i>] [<b>--skipped-sum-key</b> <i>SKIPPED_SUM_KEY</i>] [<b>-v</b>] [<b>-V</b>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Tool for converting, exporting, merging and transforming DSC data.</p>
<p>Please have a look at the wiki article on how to set this up using Influx DB and Grafana.</p>
<p>https://github.com/DNS-OARC/dsc-datatool/wiki/Setting-up-a-test-Grafana</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-c </b><i>CONF</i><b>, --conf </b><i>CONF</i></dt> 
<dd>Not implemented</dd> 
<dt><b>-s </b><i>SERVER</i><b>, --server </b><i>SERVER</i></dt> 
<dd>Specify the server for where the data comes from. (required)</dd> 
<dt><b>-n </b><i>NODE</i><b>, --node </b><i>NODE</i></dt> 
<dd>Specify the node for where the data comes from. (required)</dd> 
<dt><b>-x </b><i>XML</i><b>, --xml </b><i>XML</i></dt> 
<dd>Read DSC data from the given file or directory, can be specified multiple times. If a directory is given then all files ending with .xml will be read.</dd> 
<dt><b>-d </b><i>DAT</i><b>, --dat </b><i>DAT</i></dt> 
<dd>Read DSC data from the given directory, can be specified multiple times. Note that the DAT format is depended on the filename to know what type of data it is.</dd> 
<dt><b>--dataset </b><i>DATASET</i></dt> 
<dd>Specify that only the list of datasets will be processed, the list is comma separated and the option can be given multiple times.</dd> 
<dt><b>-o </b><i>OUTPUT</i><b>, --output </b><i>OUTPUT</i></dt> 
<dd><i>OUTPUT</i> has the following format that uses <i>output</i> to specify the output module and <i>sep</i> as an options separator.  <pre>  &lt;sep&gt;&lt;output&gt;[&lt;sep&gt;option=value...]&gt;
    </pre> <p>Can be specified multiple times to output to more then one.</p> <p>Use <b>dsc-datatool --list</b> to see a list of modules and the man-page of each output for information about options.</p> </dd> 
<dt><b>-t </b><i>TRANSFORM</i><b>, --transform </b><i>TRANSFORM</i></dt> 
<dd><i>TRANSFORM</i> has the following format that uses <i>name</i> to specify the transformer module and <i>sep</i> as an options separator. The <i>datasets</i> field can specify which dataset to run the transformer on, or use <i>*</i> to specify all datasets.  <pre>  &lt;sep&gt;&lt;name&gt;&lt;sep&gt;&lt;datasets&gt;[&lt;sep&gt;option=value...]&gt;
    </pre> <p>Can be specific multiple times to chain transformation, the chain will be executed in the order on command line with one exception. All transformations specified for dataset <i>*</i> will be executed before named dataset transformations.</p> <p>Use <b>dsc-datatool --list</b> to see a list of modules and the man-page of each transformer for information about options. For a list of datasets see the DSC configuration that creates the XML files or the documentation for the Presenter that creates the DAT files.</p> </dd> 
<dt><b>-g </b><i>GENERATOR</i><b>, --generator </b><i>GENERATOR</i></dt> 
<dd><i>GENERATOR</i> has two formats, one to specify a comma separated list of generators and one that uses <i>name</i> to specify the generator module and <i>sep</i> as an options separator.  <pre>  &lt;name&gt;[,&lt;name&gt;,...]
  &lt;sep&gt;&lt;name&gt;[&lt;sep&gt;option=value...]&gt;
    </pre> <p>This option can be given multiple times.</p> <p>Use <b>dsc-datatool --list</b> to see a list of modules and the man-page of each generator for information about options.</p> </dd> 
<dt><b>--list</b></dt> 
<dd>List the available generators, transformers and outputs then exit.</dd> 
<dt><b>--skipped-key </b><i>SKIPPED_KEY</i></dt> 
<dd>Set the special DSC skipped key. (default to &quot;-:SKIPPED:-&quot;)</dd> 
<dt><b>--skipped-sum-key </b><i>SKIPPED_SUM_KEY</i></dt> 
<dd>Set the special DSC skipped sum key. (default to &quot;-:SKIPPED_SUM:-&quot;)</dd> 
<dt><b>--encoding </b><i>ENCODING</i></dt> 
<dd>Set the encoding to use when reading and writing files, default to utf-8.</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>Increase the verbose level, can be given multiple times.</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Display version and exit.</dd>
</dl> <h2>EXAMPLE</h2>
<pre>dsc-datatool \
  --server &quot;$SERVER&quot; \
  --node &quot;$NODE&quot; \
  --output &quot;;InfluxDB;file=influx.txt;dml=1;database=dsc&quot; \
  --transform &quot;;Labler;*;yaml=$HOME/labler.yaml&quot; \
  --transform &quot;;ReRanger;rcode_vs_replylen;range=/64;pad_to=5&quot; \
  --transform &quot;;ReRanger;qtype_vs_qnamelen;range=/16;pad_to=3&quot; \
  --transform &quot;;ReRanger;client_port_range;key=low;range=/2048;pad_to=5&quot; \
  --transform &quot;;ReRanger;edns_bufsiz,priming_queries;key=low;range=/512;pad_to=5;allow_invalid_keys=1&quot; \
  --transform &quot;;ReRanger;priming_responses;key=low;range=/128;pad_to=4&quot; \
  --transform &quot;;NetRemap;client_subnet,client_subnet2,client_addr_vs_rcode,ipv6_rsn_abusers;net=8&quot; \
  --generator client_subnet_country \
  --generator &quot;;client_subnet_authority;fetch=yes&quot; \
  --xml &quot;$XML&quot;
</pre> <h2>SEE ALSO</h2>
<p><b>dsc-datatool.conf</b>(5), <b>dsc-datatool-</b><i>[</i><b>generator</b><i>|</i><b>transformer</b><i>|</i><b>output</b><i>]</i> <b>&lt;name&gt;</b>(7)</p> <h2>AUTHORS</h2>
<p>Jerry Lundström, DNS-OARC</p>
<p>Maintained by DNS-OARC</p>

<p><i>https://www.dns-oarc.net/tools/dsc</i></p> <h2>BUGS</h2>
<p>For issues and feature requests please use:</p>

<p><i>https://github.com/DNS-OARC/dsc-datatool/issues</i></p>
<p>For question and help please use:</p>

<p><i>https://lists.dns-oarc.net/mailman/listinfo/dsc</i></p>
