---
title: "wofi(3)"
name: "wofi"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wofi/"
description: "wofi – Mode functions and documentation"
---

<p>wofi – Mode functions and documentation</p>
 <h2>DESCRIPTION</h2>
<p>Wofi provides a C API which can be used for developing 3rd party modes. These modes should be compiled to a shared object which should be placed in $XDG_CONFIG_HOME/wofi/plugins, /lib/wofi/plugins, or /usr/lib/wofi/plugins. If $XDG_CONFIG_HOME is not defined then it will default to ~/.config.</p>
<p>The shared objects will be loaded from the paths in the order specified above, wofi will stop searching once it finds a plugin with the name in question. For example if a plugin called libtest.so exists in $XDG_CONFIG_HOME it will mask one called libtest.so in /lib.</p>
<p>It is very important to note that this API is not stable. It's mostly stable however if something comes up that requires a substantial change things will be changed. This shouldn't happen too much but has happened in the past and might in the future.</p>
 <h2>HEADER FILES</h2>
<p>There are 2 header files required in order to use the wofi API, wofi_api.h and map.h. utils.h might be useful to include if you want a few helper functions but it is not required. utils.h will not be documented here as it's outside the scope of the mode API.</p>
 <h2>MODE FUNCTIONS</h2>
<p>The following list of functions are the functions which can be defined inside of your mode which will be called to do setup, and acquire various pieces of information from the mode.</p>

<dl> 
<dt><b>void init(struct mode* mode, struct map* config)</b></dt> 
<dd>Defining this function is required. This function is called to setup your plugin and provide it with several pointers which are described below. <p><b>struct mode* mode</b> - used to identify your mode, it is passed to a large number of the API functions to identify your mode.</p> <p><b>struct map* config</b> - all of the config options that the user defined for your mode. Information on how to access this can be found in <b>wofi-map(3)</b>.</p>  </dd> 
<dt><b>void load(struct mode* mode)</b></dt> 
<dd>Defining this function is optional. This function is called before ALL others and provides your mode pointer as early as possible. <p><b>struct mode* mode</b> - used to identify your mode, it is passed to a large number of the API functions to identify your mode.</p>  </dd> 
<dt><b>const char** get_arg_names(void)</b></dt> 
<dd>Defining this function is optional. This function is called to get an array of config options which can be set by the user. All of these options have the name of your mode prefixed on the front so if your array is for example <b>{&quot;opt1&quot;, &quot;opt2&quot;}</b> the config options defined will be <b>mode-opt1=</b><i>value</i> and <b>mode-opt2=</b><i>value</i> where mode is the name of the shared object.  </dd> 
<dt><b>size_t get_arg_count(void)</b></dt> 
<dd>Defining this function is optional. This function is called to get the number of arguments returned by <b>get_arg_names(void)</b>.  </dd> 
<dt><b>void exec(const char* cmd)</b></dt> 
<dd>Defining this function is required. This function is called when the user selects an entry. <p><b>const char* cmd</b> - The action registered to the selected entry. If your mode allows executing searches directly then this will be the search contents if no matching entries exist.</p>  </dd> 
<dt><b>struct widget* get_widget(void)</b></dt> 
<dd>Defining this function is optional. This function is called to request the next widget to be added. See <b>wofi_create_widget()</b> in <b>wofi-api(3)</b> on how to obtain a <b>struct widget*</b>. <b>NULL</b> should be returned to denote no more widgets are available.  </dd> 
<dt><b>bool no_entry(void)</b></dt> 
<dd>Defining this function is optional. This function is called to find out whether or not this mode supports running searches without any matching entries. The default is false, if you wish to allow your mode to take searches directly you must define this and return true.</dd>
</dl>
