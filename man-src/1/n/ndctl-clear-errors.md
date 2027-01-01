---
title: "ndctl-clear-errors(1)"
name: "ndctl-clear-errors"
section: "1"
letter: "n"
url: "/docs/linux/man/1-ndctl-clear-errors/"
description: "ndctl-clear-errors – clear all errors (badblocks) on the given namespace"
---

<p>ndctl-clear-errors – clear all errors (badblocks) on the given namespace</p> <h2>SYNOPSIS</h2>
<pre><code>ndctl clear-errors &lt;namespace&gt; [&lt;options&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>A namespace may have one or more <i>media errors</i>, either known to the kernel or in a latent state. These error locations, or <i>badblocks</i> can cause poison consumption events if read in an unsafe manner.</p>
<p>Moreover, these badblocks also indicate that due to media corruption, any data that may have been in these locations has been unrecoverably lost.</p>
<p>Normally, in the presence of such errors, the administrator is expected to recover the data from out of band means (such as backups), destroy the namespace, recreate it, and then restore the data. When the data is re-written, the writes will allow any errors to be cleared as they are encountered. In such a workflow, one should <b>never</b> need to use the <i>clear-errors</i> command.</p>
<p>However, there may be special use cases, where the data currently on the namespace does not matter - for example, if a <i>devdax</i> mode namespace is being prepared for use as <i>system-ram</i>. In such cases, it may be desirable to clear any errors on the namespace prior to switching its mode to prevent disruptive machine checks due to poison consumption.</p>

<p><br/>
<b>Note</b></p><p><b>Only</b> use this command when the data on the namespace is immaterial. <br/> For any blocks that are cleared via this command, any data on the blocks in question will be lost, and replaced with content that is implementation (platform) defined, and unpredictable.</p>
 
<p><br/>
<b>Warning</b></p><p>This is a DANGEROUS command, and should only be used after fully <br/> understanding its implications and consequences. This WILL erase your data.</p>
 <p>For namespaces in one of <i>fsdax</i> or <i>devdax</i> modes, this command will only consider the <i>data</i> area for error clearing. Namespace metadata, such as info-blocks, will not be touched. For namespaces in <i>raw</i> mode, the full available capacity of the namespace is considered for error clearing. Namespaces that are in <i>sector</i> mode are not supported, and will be skipped.</p>

<p><br/>
<b>Note</b></p><p>It is expected that the command is run with the namespace <i>enabled</i>. <br/> A namespace in the <i>disabled</i> state will appear as, and will be treated as a <i>raw</i> namespace, and error clearing will be performed for the full available capacity of the namespace, including any potential metadata areas. If there happen to be errors in the metadata area, clearing them may result in unpredictable outcomes. You have been warned!</p>
 <p>Known errors are ones that the kernel has encountered before, either via a previous scrub, or by an attempted read from those locations. These can be listed by running <i>ndctl list --media-errors</i> for a given namespace. Latent errors, as the name indicates, are unknown to the kernel. These can be found by running a scrub operation on the NVDIMMs in question. By default, the ndctl-clear-errors command only clears known errors. This can be overridden using the <i>--scrub</i> option to clear <b>all</b> errors.</p>

<p><br/>
<b>Note</b></p><p>If a scrub is in progress when the command is called, it will <br/> unconditionally wait for it to complete.</p>
 <h2>EXAMPLES</h2>
<p>Clear errors on namespace 0.0</p>

<pre>    ndctl clear-errors namespace0.0</pre>
<p>Clear errors on all namespaces belonging to region1, including scrubbing for latent errors</p>

<pre>    ndctl clear-errors --scrub --region=region1 all</pre> <h2>OPTIONS</h2>
<p>-s, --scrub</p>
<p>Perform a <i>scrub</i> on the bus prior to clearing errors. This allows for the clearing of any latent media errors in addition to errors the kernel already knows about.</p>

<p><br/>
<b>Note</b></p><p>This will cause the command to start and wait for a full scrub, and this <br/> can potentially be a very long-running operation.</p>
 <p>-v, --verbose</p>
<p>Emit debug messages.</p>
<p>-r, --region=</p>
<p>A <i>regionX</i> device name, or a region id number. Restrict the operation to the specified region(s). The keyword <i>all</i> can be specified to indicate the lack of any restriction, however this is the same as not supplying a --region option at all.</p>
<p>-b, --bus=</p>
<p>A bus id number, or a provider string (e.g. &quot;ACPI.NFIT&quot;). Restrict the operation to the specified bus(es). The keyword <i>all</i> can be specified to indicate the lack of any restriction, however this is the same as not supplying a --bus option at all.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2016 - 2022, Intel Corporation. License GPLv2: GNU GPL version 2 <i></i> &lt;http://gnu.org/licenses/gpl.html&gt;. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>ndctl-start-scrub(1), <a href="/docs/linux/man/1-ndctl-list/">ndctl-list</a>(1)</p>
