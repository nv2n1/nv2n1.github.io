---
title: "gnmmanage(1)"
name: "gnmmanage"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gnmmanage/"
description: "gnmmanage – Manages networks"
---

<p>gnmmanage – Manages networks</p> <h2>SYNOPSIS</h2>
<pre><code>Usage: gnmmanage [--help][--help-general][-q][-quiet][--long-usage]
                 [info]
                 [create [-f &lt;format_name&gt;] [-t_srs &lt;srs_name&gt;] [-dsco &lt;NAME&gt;=&lt;VALUE&gt;]... ]
                 [import &lt;src_dataset_name&gt;] [-l &lt;layer_name&gt;]
                 [connect &lt;gfid_src&gt; &lt;gfid_tgt&gt; &lt;gfid_con&gt; [-c &lt;cost&gt;] [-ic &lt;inv_cost&gt;] [-dir &lt;dir&gt;]]
                 [disconnect &lt;gfid_src&gt; &lt;gfid_tgt&gt; &lt;gfid_con&gt;]
                 [rule &lt;rule_str&gt;]
                 [autoconnect &lt;tolerance&gt;]
                 [delete]
                 [change [-bl &lt;gfid&gt;][-unbl &lt;gfid&gt;][-unblall]]
                 &lt;gnm_name&gt; [&lt;layer&gt; [&lt;layer&gt;]...]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gnmmanage</b> program can perform various managing operations on geographical networks in GDAL. In addition to creating and deleting networks this includes capabilities of managing network's features, topology and rules.</p> <dl> 
<dt><b>--help</b></dt> 
<dd>Show this help message and exit</dd>
</dl><dl> 
<dt><b>--help-general</b></dt> 
<dd>Gives a brief usage message for the generic GDAL commandline options and exit.</dd>
</dl><dl> 
<dt><b>-info</b></dt> 
<dd>Different information about network: system and class layers, network metadata, network spatial reference.</dd>
</dl><dl> 
<dt><b>create</b></dt> 
<dd>Create network.</dd>
</dl> <dl> 
<dt><b>-f &lt;format_name&gt;</b></dt> 
<dd>Output file format name.</dd>
</dl>

<dl> 
<dt><b>-t_srs &lt;srs_name&gt;</b></dt> 
<dd>Spatial reference input.</dd>
</dl>

<dl> 
<dt><b>-dsco &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Network creation option set as pair name=value.</dd>
</dl>
<dl> 
<dt><b>import &lt;src_dataset_name&gt;</b></dt> 
<dd>Import layer with dataset name to copy.</dd>
</dl> <dl> 
<dt><b>-l &lt;layer_name&gt;</b></dt> 
<dd>Layer name in dataset. If unset, 0 layer is copied.</dd>
</dl>
<dl> 
<dt><b>connect &lt;gfid_src&gt; &lt;gfid_tgt&gt; &lt;gfid_con&gt;</b></dt> 
<dd>Make a topological connection, where the gfid_src and gfid_tgt are vertices and gfid_con is edge (gfid_con can be -1, so the system edge will be inserted). <p>Manually assign the following values:</p> </dd>
</dl> <dl> 
<dt><b>-c &lt;cost&gt;</b></dt> 
<dd>Cost / weight</dd>
</dl>

<dl> 
<dt><b>-ic &lt;invcost&gt;</b></dt> 
<dd>Inverse cost</dd>
</dl>

<dl> 
<dt><b>-dir &lt;dir&gt;</b></dt> 
<dd>Direction of the edge.</dd>
</dl>
<dl> 
<dt><b>disconnect &lt;gfid_src&gt; &lt;gfid_tgt&gt; &lt;gfid_con&gt;</b></dt> 
<dd>Removes the connection from the graph.</dd>
</dl><dl> 
<dt><b>rule &lt;rule_str&gt;</b></dt> 
<dd>Creates a rule in the network by the given rule_str string.</dd>
</dl><dl> 
<dt><b>autoconnect &lt;tolerance&gt;</b></dt> 
<dd>Create topology automatically with the given double tolerance and layer names. In no layer name provided all layers of network will be used.</dd>
</dl><dl> 
<dt><b>delete</b></dt> 
<dd>Delete network.</dd>
</dl><dl> 
<dt><b>change</b></dt> 
<dd>Change blocking state of network edges or vertices.</dd>
</dl> <dl> 
<dt><b>-bl &lt;gfid&gt;</b></dt> 
<dd>Block feature before the main operation. Blocking features are saved in the special layer.</dd>
</dl>

<dl> 
<dt><b>-unbl &lt;gfid&gt;</b></dt> 
<dd>Unblock feature before the main operation.</dd>
</dl>

<dl> 
<dt><b>-unblall</b></dt> 
<dd>Unblock all blocked features before the main operation.</dd>
</dl>
<dl> 
<dt><b>&lt;gnm_name&gt;</b></dt> 
<dd>The network to work with (path and name).</dd>
</dl><dl> 
<dt><b>&lt;layer&gt;</b></dt> 
<dd>The network layer name.</dd>
</dl><h2>RETURN STATUS CODE</h2>
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>AUTHOR</h2>
<p>Mikhail Gusev &lt;gusevmihs@gmail.com&gt;, Dmitry Baryshnikov &lt;polimax@mail.ru&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
