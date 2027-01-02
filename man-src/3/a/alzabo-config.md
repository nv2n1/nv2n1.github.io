---
title: "Alzabo::Config(3)"
name: "alzabo-config"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alzabo-config/"
description: "Alzabo::Config – Alzabo configuration information"
---

<p>Alzabo::Config – Alzabo configuration information</p> <h2>SYNOPSIS</h2>
<pre><code>  use Alzabo::Config
  print Alzabo::Config::schema_dir;</code></pre><h2>DESCRIPTION</h2>
<p>This module contains functions related to Alzabo configuration information.</p> <h2>FUNCTIONS</h2> <h3>root_dir ($root)</h3>
<p>If a value is passed to this method then the root is temporarily changed. This change lasts as long as your application remains in memory. However, since changes are not written to disk it will have to be changed again.</p>
<p>Returns the root directory for your Alzabo installation.</p> <h3>schema_dir</h3>
<p>If no root_dir is defined, this function throws an exception.</p>
<p>Returns the directory under which Alzabo schema objects are stored in serialized form.</p> <h3>available_schemas</h3>
<p>If no root_dir is defined, this function throws an exception.</p>
<p>Returns a list containing the names of the available schemas. There will be one directory for each schema under the directory returned. Directories which cannot be read will not be included in the list.</p>
<p>Throws: &quot;Alzabo::Exception::System&quot;</p>
