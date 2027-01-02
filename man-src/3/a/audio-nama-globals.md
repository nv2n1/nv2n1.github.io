---
title: "Audio::Nama::Globals(3)"
name: "audio-nama-globals"
section: "3"
letter: "a"
url: "/docs/linux/man/3-audio-nama-globals/"
description: "Audio::Nama::Globals – Nama global variables"
---

<p>Audio::Nama::Globals – Nama global variables</p>
<p>Variables are listed in multiple files in the source.</p> <h3>Exported</h3>
<p>Audio::Nama::Globals exports Nama globals, which it gets by merging the contents of the following files:</p>
<dl> 
<dt><i>var_pronouns</i></dt> 
<dd>Pronouns (e.g. $this_track) and indices (e.g. %tn, get track by name)</dd> 
<dt><i>var_serialize</i></dt> 
<dd>Marshalling variables for serializing/deserializing (e.g. @tracks_data)</dd> 
<dt><i>var_singletons</i></dt> 
<dd>Simple hash structures (such as $config) or objects such as <i>$file</i><i></i> that aggregate data. The hashes can be invested with object properties as need be.</dd>
</dl> <h3>Other lists</h3>
<dl> 
<dt><i>var_config</i></dt> 
<dd>Maps keys in <i>.namarc</i> (e.g. <i>mix_to_disk_format</i>) to the corresponding Nama internal scalar (e.g. &quot;$config-&gt;{mix_to_disk_format}&quot;</dd> 
<dt><i>var_keys</i></dt> 
<dd>List of allowed singleton hash keys. <p>Keys of variables appearing in ./var_singletons should be listed in var_keys or in var_config. Undeclared keys will trigger warnings during build.</p> </dd>
</dl> <h3><i>var_lists</i></h3>
<p>Declares lists of variables used in serializing/deserializing.</p>
<dl> 
<dt>@global_effect_chain_vars</dt> 
<dd>Mainly user defined and system-wide effect chains, stored in <i>global_effect_chains.json</i> in the Nama project root directory.</dd> 
<dt>@tracked_vars</dt> 
<dd>These variables are saved to <i>State.json</i> in the project directory and placed under version control.</dd> 
<dt>@persistent_vars</dt> 
<dd>These Variables saved to <i>Aux.json</i>, <i>not</i> under version control. including project-specific effect-chain definitions, and track/version comments.</dd>
</dl>
