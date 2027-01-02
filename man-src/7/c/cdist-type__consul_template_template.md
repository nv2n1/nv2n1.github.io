---
title: "cdist-type__consul_template_template(7)"
name: "cdist-type__consul_template_template"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__consul_template_template/"
description: "cdist-type__consul_template_template – Manage consul-template templates"
---

<p>cdist-type__consul_template_template – Manage consul-template templates</p> <h2>DESCRIPTION</h2>
<p>Generate and deploy template definitions for a consul-template. See &lt;https://github.com/hashicorp/consul-template#examples&gt; for documentation. Templates are written in the Go template format. Either the --source or the --source-file parameter must be given.</p> <h2>REQUIRED PARAMETERS</h2> <dl> 
<dt><b>destination</b></dt> 
<dd>the destination where the generated file should go.</dd>
</dl><h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>command</b></dt> 
<dd>an optional command to run after rendering the template to its destination.</dd> 
<dt><b>source</b></dt> 
<dd>path to the template source. Conflicts --source-file.</dd> 
<dt><b>source-file</b></dt> 
<dd>path to a local file which is uploaded using the __file type and configured as the source. If source is '-' (dash), take what was written to stdin as the file content. Conflicts --source.</dd> 
<dt><b>state</b></dt> 
<dd>if this template is 'present' or 'absent'. Defaults to 'present'.</dd> 
<dt><b>wait</b></dt> 
<dd>The <i>minimum(:maximum)</i> time to wait before rendering a new template to disk and triggering a command, separated by a colon (<i>:</i>). If the optional maximum value is omitted, it is assumed to be 4x the required minimum value. This is a numeric time with a unit suffix (&quot;5s&quot;). There is no default value. The wait value for a template takes precedence over any globally-configured wait.</dd>
</dl><h2>EXAMPLES</h2> 
<pre># configure template on the target
__consul_template_template nginx \
   --source /etc/my-consul-templates/nginx.ctmpl \
   --destination /etc/nginx/nginx.conf \
   --command 'service nginx restart'
# upload a local file to the target and configure it
__consul_template_template nginx \
   --wait '2s:6s' \
   --source-file &quot;$__manifest/files/nginx.ctmpl&quot; \
   --destination /etc/nginx/nginx.conf \
   --command 'service nginx restart'
</pre>
<h2>SEE ALSO</h2>
<p><b>cdist-type__consul_template</b>(7), <b>cdist-type__consul_template_config</b>(7)</p> <h2>AUTHORS</h2>
<p>Steven Armstrong &lt;&lt;steven-cdist--@--armstrong.cc&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2015-2016 Steven Armstrong. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
