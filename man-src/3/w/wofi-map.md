---
title: "wofi-map(3)"
name: "wofi-map"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wofi-map/"
description: "wofi – Map API functions and documentation"
---

<p>wofi – Map API functions and documentation</p>
 <h2>DESCRIPTION</h2>
<p>The functions documented here are used for interacting with wofi's config and map. They are defined in map.h.</p>
 <h2>MAP FUNCTIONS</h2>
<p>The following functions are used to interact with a <b>struct map*</b></p>

<dl> 
<dt><b>struct map* map_init(void)</b></dt> 
<dd>Allocates and returns a new string map. String maps only support string values.  </dd> 
<dt><b>struct map* map_init_void(void)</b></dt> 
<dd>Allocates and returns a new void map. A void map supports values of any type.  </dd> 
<dt><b>void map_free(struct map* map)</b></dt> 
<dd>Frees the provided map and all it's keys. Values are only freed if it is a string map.  </dd> 
<dt><b>bool map_put(struct map* map, const char* key, char* value)</b></dt> 
<dd>Returns true if the given map is a string map, otherwise returns false and prints a message to stderr. <p><b>struct map* map</b> - The map to insert into.</p> <p><b>const char* key</b> - The key to store the value under. This key is given to <b>strdup()</b> before being saved and will be freed when running <b>map_free()</b>.</p> <p><b>char* value</b> - The value to store. This value is given to <b>strdup()</b> before being saved and will be freed when running <b>map_free()</b>. If the value is <b>NULL</b> it will not be given to <b>strdup()</b>.</p>  </dd> 
<dt><b>bool map_put_void(struct map* map, const char* key, void* value)</b></dt> 
<dd>Returns true if the given map is a void map, otherwise returns false and prints a message to stderr. <p><b>struct map* map</b> - The map to insert into.</p> <p><b>const char* key</b> - The key to store the value under. This key is given to <b>strdup()</b> before being saved and will be freed when running <b>map_free()</b>.</p> <p><b>void* value</b> - The value to store. This pointer is stored in the map, it is on the caller to free this and it will not be freed when running <b>map_free()</b>.</p>  </dd> 
<dt><b>void* map_get(struct map* map, const char* key)</b></dt> 
<dd>Returns the value stored under <b>key</b> or <b>NULL</b> if no key exists. <b>NULL</b> can also be returned if it was stored there with <b>map_put()</b> or <b>map_put_void()</b>. <p><b>struct map* map</b> - The map to get the value from.</p> <p><b>const char* key</b> - The key to lookup.</p>  </dd> 
<dt><b>bool map_contains(struct map* map, const char* key)</b></dt> 
<dd>Returns true if the key exists, false otherwise. This is implemented as a <b>value != NULL</b> check so a <b>NULL</b> value is considered to not exist. <p><b>struct map* map</b> - The map to check against.</p> <p><b>const char* key</b> - The key to check for.</p>  </dd> 
<dt><b>size_t map_size(struct map* map)</b></dt> 
<dd>Returns the number of entries in this map. <p><b>struct map* map</b> - The map to get the size of.</p> </dd>
</dl>
