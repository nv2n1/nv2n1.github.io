---
title: "dlmodel_source(1)"
name: "dlmodel_source"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dlmodel_source/"
description: "dlmodel_source – create a structured deep learning model directory"
---

<p>dlmodel_source – create a structured deep learning model directory</p>
 <h2>SYNOPSIS</h2>
<pre><code>dlmodel_source</code></pre><h2>DESCRIPTION</h2>
<p><b>dlmodel_source</b> helps to create a structured deep learning (DL) model directory via CLI. Please refer to the specification section below for more details.</p>
<p>The structured directory will be created in /tmp.</p>
<p>Questions for collecting model information:</p>
<dl> 
<dt>Package name</dt> 
<dd>The name of the DL package, e.g. inception.</dd> 
<dt>Package version</dt> 
<dd>The version of the DL package, e.g. 3.</dd> 
<dt>Modle filepath</dt> 
<dd>Absolute or relative path of the model file.</dd> 
<dt>Label filepath</dt> 
<dd>Absolute or relative path of the label file.</dd> 
<dt>Config name</dt> 
<dd>Name of the config data source (see config filepath below). If there is not any config, leave it blank.</dd> 
<dt>Config filepath</dt> 
<dd>Absolute or relative path of the config file.</dd> 
<dt>Inference engine</dt> 
<dd>The inference engine supporting the DL model's format.  </dd>
</dl> <h2>MODEL DIRECTORY STRUCTURE</h2>
<p>Example of a structured DL model directory:</p>

<pre>    &lt;modelname-version&gt;
    |-- &lt;model-file&gt;
    |-- &lt;label-file&gt;
    |-- &lt;optional-config-files&gt;
    |-- LICENSE    # optional currently
    `-- meta.json</pre>
 <h2>METADATA FORMAT OF MODEL PACKAGE</h2>
<p>Metadata, meta.json, describes all the details in the structured model directory.</p>
<p>Example of meta.json</p>

<pre>    # Note: model directory name is fight-detection-1.0.0
    {
        &quot;name&quot;: &quot;fight-detection&quot;,
        &quot;version&quot;: &quot;1.0.0&quot;,
        &quot;inference-engine&quot;: &quot;tensorflow&quot;,
        &quot;model&quot;: &quot;model.pb&quot;,
        &quot;label&quot;: &quot;labels.txt&quot;,
        # optional configs
        &quot;config&quot;: {
            &quot;&lt;optional-key&gt;&quot;: &quot;&lt;optional-value&gt;&quot;,
            &quot;&lt;optional-key&gt;&quot;: &quot;&lt;optional-value&gt;&quot;,
            ...
        },
        &quot;checksums-sha256&quot;: {
            &quot;model.pb&quot;: &quot;&lt;sha256sum&gt;&quot;,
            &quot;labels.txt&quot;: &quot;&lt;sha256sum&gt;&quot;,
            &quot;&lt;optional-file-path&gt;&quot;: &quot;&lt;sha256sum&gt;&quot;,
            ...
        }
    }</pre>
 <h2>SEE ALSO</h2>
<p><b>dlmodel2deb</b>(1)</p>
