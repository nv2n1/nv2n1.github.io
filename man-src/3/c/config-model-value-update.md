---
title: "Config::Model::Value::Update(3)"
name: "config-model-value-update"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-value-update/"
description: "Config::Model::Value::Update – Retrieve data from several external files"
---

<p>Config::Model::Value::Update – Retrieve data from several external files</p> <h2>VERSION</h2>
<p>version 2.166</p> <h2>SYNOPSIS</h2>
<pre><code>    # in a model declaration:
    element =&gt; [
        data_from_some_file =&gt; {
            type =&gt; 'leaf',
            value_type =&gt; 'uniline',
            update =&gt; {
                # handled by this module, Config::Model::Value::Update
                when_missing =&gt; 'warn',
                files =&gt; [
                    {
                        # handled by Config::Model::Value::UpdateFromFile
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
<p>This class retrieves data from external files. For each file, caller must specify the file path, the file type (e.g. JSON, Yaml...) and the path inside the file to retrieve data.</p> <h2>Constructor</h2>
<p>Constructor parameters are:</p>
<dl> 
<dt>files</dt> 
<dd>Configuration data to build an array of Config::Model::Value::UpdateFromFile objects.</dd> 
<dt>when_missing</dt> 
<dd>Behavior when no data is found in any file. Can be &quot;ignore&quot;, &quot;warn&quot; or &quot;die&quot;.</dd> 
<dt>location</dt> 
<dd>location of the calling value element. This is used to log messages.</dd>
</dl> <h2>methods</h2> <h3>get_info</h3>
<p>Return all files and subpaths used to extract data.</p> <h3>get_update_value</h3>
<p>Try to get data from the external files. The files are tried in the same order as the &quot;files&quot; parameter. Data is returned at the first successful try. If no data can be found, either if all files are missing or all subpath do not yield data, this function either returns, warns or die, depending on the value of &quot;when_missing&quot; parameter.</p> <h2>Examples</h2>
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
<p>Config::Model::Value, Config::Model::Value::UpdateFromFile</p> <h2>AUTHOR</h2>
<p>Dominique Dumont</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2005-2022 by Dominique Dumont.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU Lesser General Public License, Version 2.1, February 1999
</pre>
