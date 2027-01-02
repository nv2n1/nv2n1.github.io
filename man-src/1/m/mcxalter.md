---
title: "mcxalter(1)"
name: "mcxalter"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mcxalter/"
description: "mcxalter – various network transformations"
---

<p>mcxalter – various network transformations</p> <h2>SYNOPSIS</h2>
<pre><code>mcxalter [-imx &lt;fname&gt; (specify matrix/graph input)] [-abc &lt;fname&gt; (specify label input)] [-tab &lt;fname&gt; (use tab file)] [-icl &lt;fname&gt; (specify cluster input)] [--block (use within-cluster edges)] [--blockc (use between-cluster edges)] [-o &lt;fname&gt; (output)] [-tf spec (apply tf-spec to input matrix)]</code></pre><h2>DESCRIPTION</h2><p>This utility supplies various transformations of networks.</p> <h2>OPTIONS</h2><p> <br/> <b>-abc</b> &lt;fname&gt; (<i>label input</i>) <br/> The file name for input that is in label format. <br/>
</p>
<p> <br/> <b>-imx</b> &lt;fname&gt; (<i>input matrix</i>) <br/> The file name for input that is in mcl native matrix format. <br/>
</p>
<p> <br/> <b>-tab</b> &lt;fname&gt; (<i>use tab file</i>) <br/> This option causes the output to be printed with the labels found in the tab file. With <b>-abc</b> this option will, additionally, construct a graph only on the labels found in the tab file. If this option is used in conjunction with <b>-imx</b> the tab domain and the matrix domain are required to be identical. <br/>
</p>
<p> <br/> <b>-icl</b> &lt;fname&gt; (<i>specify cluster input</i>) <br/> Read in a cluster file for use with either <b>--block</b> or <b>--blockc</b>. <br/>
</p>
<p> <br/> <b>--block</b> (<i>use within-cluster edges</i>) <br/> Remove between-cluster edges from the network. This is done first, before other transformations take effect. <br/>
</p>
<p> <br/> <b>--blockc</b> (<i>use between-cluster edges</i>) <br/> Remove within-cluster edges from the network. This is done first, before other transformations take effect. <br/>
</p>
<p> <br/> <b>-tf</b> &lt;tf-spec&gt; (<i>transform input matrix values</i>) <br/> Transform the input matrix values according to the syntax described in <b>mcxio(5)</b>. <br/>
</p>
<p> <br/> <b>-o</b> fname (<i>output file</i>) <br/> Output file. <br/>
</p> <h2>AUTHOR</h2><p>Stijn van Dongen.</p> <h2>SEE ALSO</h2><p><b>mcxio(5)</b>, <b>mcx(1)</b>, <b>mcxsubs(1)</b>, and <b>mclfamily(7)</b> for an overview of all the documentation and the utilities in the mcl family.</p>
