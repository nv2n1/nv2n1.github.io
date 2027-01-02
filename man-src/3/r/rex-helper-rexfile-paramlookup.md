---
title: "Rex::Helper::Rexfile::ParamLookup(3)"
name: "rex-helper-rexfile-paramlookup"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rex-helper-rexfile-paramlookup/"
description: "Rex::Helper::Rexfile::ParamLookup – A command to manage task parameters."
---

<p>Rex::Helper::Rexfile::ParamLookup – A command to manage task parameters.</p>
<p>A command to manage task parameters. Additionally it register the parameters as template values.</p>
<p>This module also looks inside a CMDB (if present) for a valid key.</p> <h2>SYNOPSIS</h2>
<pre><code> task "setup", sub {
   my $var = param_lookup "param_name", "default_value";
 };</code></pre><h2>LOOKUP</h2>
<p>First <i>param_lookup</i> checks the task parameters for a valid parameter. If none is found and if a CMDB is used, it will look inside the cmdb.</p>
<p>If your module is named &quot;Rex::NTP&quot; than it will first look if the key &quot;Rex::NTP::param_name&quot; exists. If it doesn't exists it checks for the key &quot;param_name&quot;.</p>
