---
title: "Config::Model::Value::UpdateFromFile(3)"
name: "config-model-value-updatefromfile"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-value-updatefromfile/"
description: "Config::Model::Value::UpdateFromFile – Retrieve data from external file"
---

<p>Config::Model::Value::UpdateFromFile – Retrieve data from external file</p> <h2>VERSION</h2>
<p>version 2.166</p> <h2>SYNOPSIS</h2>
<pre><code>    # in a model declaration:
    element =&gt; [
        data_from_some_file =&gt; {
            type =&gt; 'leaf',
            value_type =&gt; 'uniline',
            update =&gt; {
                # handled by Config::Model::Value::Update
                when_missing =&gt; 'warn',
                files =&gt; [
                    {
                        # handled by this module, Config::Model::Value::UpdateFromFile
                        type =&gt; 'ini',
                        file =&gt; "some_file.ini",
                        subpath =&gt; "foo.bar"
                    },
                    {
                        # ...
                    }
                ]
            }
        },
    ],</code></pre><h2>DESCRIPTION</h2>
<p>This class retrieves data from external file. Caller must specify the file path, the file type (e.g. JSON, Yaml...) and the path inside the file to retrieve data.</p>
<p>Depending on the file type configured in the model, some modules must be installed.</p>
<p>Supported file types and modules to be installed are:</p>
<dl> 
<dt>JSON</dt> 
<dd>JSON</dd> 
<dt>Yaml</dt> 
<dd>YAML::PP</dd> 
<dt>INI file</dt> 
<dd>Config::INI::Reader</dd> 
<dt>Toml</dt> 
<dd>TOML::Tiny</dd>
</dl> <h2>Constructor</h2>
<p>Constructor parameters are:</p>
<dl> 
<dt>file</dt> 
<dd>File path from currrent directory.</dd> 
<dt>type</dt> 
<dd>File type in lower case, either &quot;ini&quot;, &quot;json&quot;, &quot;yaml&quot; or &quot;toml&quot;.</dd> 
<dt>subpath</dt> 
<dd>Path to extract data. See examples below.</dd> 
<dt>location</dt> 
<dd>location of the calling value element. This is used to log messages.</dd>
</dl> <h2>methods</h2> <h3>get_info</h3>
<p>Return file and subpath used to extract data.</p> <h3>get_update_value</h3>
<p>This method open the file and return the data using subpath.</p> <h2>Examples</h2> <h3>INI file</h3>
<p>Using the &quot;dist.ini&quot; file:</p>

<pre>  [MetaResources]
  homepage          = https://github.com/dod38fr/config-model/wiki
  repository.url    = git://github.com/dod38fr/config-model.git
</pre>
<p>&quot;homepage&quot; can be retrieved with:</p>

<pre>   update =&gt; [{
    type =&gt; 'ini',
    file =&gt; 'dist.ini',
    subpath =&gt; 'MetaResources.homepage'
  }]
</pre>
<p>and &quot;url&quot; with:</p>

<pre>   update =&gt; [{
    type =&gt; 'ini',
    file =&gt; 'dist.ini',
    subpath =&gt; 'MetaResources.repository\.url'
  }]
</pre> <h3>YAML file</h3>
<pre>    update =&gt; {
        when_missing =&gt; 'warn',
        files =&gt; [{
             type =&gt; 'yaml',
             file =&gt; 'META.yml',
             subpath =&gt; 'resources.homepage'}
        ]
    }
</pre> <h3>Try several files</h3>
<p>If may be necessary to try several files:</p>

<pre>  update =&gt; {
    when_missing =&gt; 'ignore',
    files =&gt; [
      {
         type =&gt; 'yaml',
         file =&gt; 'META.yml',
         subpath =&gt; 'abstract'
      },
      {
         type =&gt; 'json',
         file =&gt; 'package.json'
         subpath =&gt; 'description'
      }
    ]
  }
</pre> <h2>SEE ALSO</h2>
<p>Config::Model::Value, Config::Model::Value::Update</p> <h2>AUTHOR</h2>
<p>Dominique Dumont</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2005-2022 by Dominique Dumont.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU Lesser General Public License, Version 2.1, February 1999
</pre>
