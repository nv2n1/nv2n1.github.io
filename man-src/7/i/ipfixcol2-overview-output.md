---
title: "ipfixcol2-overview-output(7)"
name: "ipfixcol2-overview-output"
section: "7"
letter: "i"
url: "/docs/linux/man/7-ipfixcol2-overview-output/"
description: "ipfixcol2-overview-output – Overview (output plugin)"
---

<p>ipfixcol2-overview-output - Overview (output plugin)</p> <h2>Description</h2>
<p>Provides an overview of elements that the collector is receiving.</p>
<p>This can be useful if you need to quickly figure out the IPFIX fields your flow probe is sending to the collector.</p>
<p>The overview is printed to stdout upon exit as a JSON.</p> <h2>Example output</h2> 
<pre>{
    &quot;total_number_of_records&quot;: 24985802,
    &quot;elements&quot;: [
        {
            &quot;pen&quot;: 0,
            &quot;id&quot;: 136,
            &quot;data_type&quot;: &quot;unsigned8&quot;,
            &quot;name&quot;: &quot;iana:flowEndReason&quot;,
            &quot;aliases&quot;: [ ],
            &quot;in_number_of_records&quot;: 1112239,
            &quot;in_percent_of_records&quot;: 4.45
        },
        {
            &quot;pen&quot;: 0,
            &quot;id&quot;: 1,
            &quot;data_type&quot;: &quot;unsigned64&quot;,
            &quot;name&quot;: &quot;iana:octetDeltaCount&quot;,
            &quot;aliases&quot;: [ &quot;bytes&quot; ],
            &quot;in_number_of_records&quot;: 1112239,
            &quot;in_percent_of_records&quot;: 4.45
        },
        ...
    ]
}
</pre>
<p>If a certain field only has a <i>pen</i> and <i>id</i> set with certain fields such as <i>name</i> being <i>null</i>, it means that the collector is missing a definition of the field. Field definitions are defined as XML files and can be by default found in <i>/etc/libfds/</i> if ipfixcol2 is installed system-wide.</p>
<p>Definitions that come with ipfixcol2 are stored in <i>/etc/libfds/system</i> directory. Your own definitions can be supplied in the <i>/etc/libfds/user</i> directory. See one of the files in <i>/etc/libfds/system</i> for the structure of the XML files.</p> <h2>Example configuration</h2> 
<pre>&lt;output&gt;
    &lt;name&gt;Overview output&lt;/name&gt;
    &lt;plugin&gt;overview&lt;/plugin&gt;
    &lt;params&gt;
        &lt;skipOptionTemplates&gt;false&lt;/skipOptionTemplates&gt; &lt;!-- default value --&gt;
    &lt;/params&gt;
&lt;/output&gt;
</pre>
<h2>Parameters</h2> <dl> 
<dt><b><b>skipOptionsTemplates</b></b></dt> 
<dd>Options templates and options template records are skipped. [default: false]</dd>
</dl><h2>Author</h2>
<p>Michal Sedlak (sedlakm@cesnet.cz)</p> <h2>Copyright</h2>
<p>Copyright © 2025 CESNET, z.s.p.o.</p>
