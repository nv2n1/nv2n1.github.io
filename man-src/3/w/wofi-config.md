---
title: "wofi-config(3)"
name: "wofi-config"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wofi-config/"
description: "wofi – Config functions and documentation"
---

<p>wofi – Config functions and documentation</p>
 <h2>DESCRIPTION</h2>
<p>The functions documented here are used for manipulating maps that represent config entries. They are defined in config.h.</p>
 <h2>CONFIG FUNCTIONS</h2>
<p>The following functions are used to work with configs.</p>

<dl> 
<dt><b>void config_put(struct map* map, char* line)</b></dt> 
<dd>Parses a single config line and inserts the result into the map <p><b>struct map* map</b> - The map to insert into.</p> <p><b>char* line</b> - The config line to insert. Should be in the format of <b>key=</b><i>value</i>.</p>  </dd> 
<dt><b>void config_load(struct map* map, const char* config)</b></dt> 
<dd>Loads a config file into the given map <p><b>struct map* map</b> - The map to load the config into.</p> <p><b>const char* config</b> - The path to a config file. Should contain lines with the format of <b>key=</b><i>value</i>.</p>  </dd> 
<dt><b>char* config_get(struct map* config, const char* key, char* def_opt)</b></dt> 
<dd>Gets a config entry, if the entry is not set then it returns <b>def_opt</b>. <p><b>struct map* config</b> - The map to get the value from.</p> <p><b>const char* key</b> - The key to lookup.</p> <p><b>char* def_opt</b> - The default value to be returned if the key does not exist.</p>  </dd> 
<dt><b>int config_get_mnemonic(struct map* config, const char* key, char* def_opt, int num_choices, ...)</b></dt> 
<dd>Gets an enum value from the config. If the value is not set then it returns <b>def_opt</b>. <p><b>struct map* config</b> - The map to get the value from.</p> <p><b>const char* key</b> - The key to lookup.</p> <p><b>char* def_opt</b> - The default value to be returned if the key does not exist.</p> <p><b>int num_choices</b> - The number of enum options available.</p> <p><b>varargs</b> - The list of enum options available.</p> </dd>
</dl>
