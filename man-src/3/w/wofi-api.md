---
title: "wofi-api(3)"
name: "wofi-api"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wofi-api/"
description: "wofi – API functions and documentation"
---

<p>wofi – API functions and documentation</p>
 <h2>DESCRIPTION</h2>
<p>The functions documented here are used for interacting with wofi. They are defined in wofi_api.h.</p>
 <h2>STRUCTURES</h2>
<p>struct cache_line {</p>
<p>char* line;
<br/>
struct wl_list link;</p><p>};</p> <h2>API FUNCTIONS</h2>
<p>The following functions are used to interact with wofi.</p>

<dl> 
<dt><b>char* wofi_parse_image_escapes(const char* text)</b></dt> 
<dd>This function takes in text containing image escapes and pango markup and will return the plain text with all of that stripped. The string returned is newly allocated and should be freed by the caller when they are done with it. <p><b>const char* text</b> - The input text containing image escapes and pango markup.</p>  </dd> 
<dt><b>void wofi_write_cache(struct mode* mode, const char* cmd)</b></dt> 
<dd>Writes an entry to the cache file. <p><b>struct mode* mode</b> - The <b>struct mode*</b> given to your mode's <b>init()</b> function.</p> <p><b>const char* cmd</b> - The entry to write to the cache file. If this entry already exists the number of times it has been written will be incremented.</p>  </dd> 
<dt><b>void wofi_remove_cache(struct mode* mode, const char* cmd)</b></dt> 
<dd>Removes an entry from the cache file. <p><b>struct mode* mode</b> - The <b>struct mode*</b> given to your mode's <b>init()</b> function.</p> <p><b>const char* cmd</b> - The entry to remove from the cache file. This does NOT decrement the number of times written, it fully removes the entry.</p>  </dd> 
<dt><b>struct wl_list* wofi_read_cache(struct mode* mode)</b></dt> 
<dd>Reads the cache and returns a <b>struct wl_list*</b> containing the entires. The list is made up of <b>struct cache_line*</b> entries. The wayland documentation should be referred to for the usage of a wl_list. <p><b>struct mode* mode</b> - The <b>struct mode*</b> given to your mode's <b>init()</b> function.</p>  </dd> 
<dt><b>struct widget* wofi_create_widget(struct mode* mode, char* text[], char* search_text, char* actions[], size_t action_count)</b></dt> 
<dd>Creates a widget from the specified information. This widget should be returned by the mode's <b>get_widget()</b> function in order to be displayed. <p><b>struct mode* mode</b> - The <b>struct mode*</b> given to your mode's <b>init()</b> function.</p> <p><b>char* text[]</b> - The array of text to display on the entry in wofi. Each element in the array represents the text for 1 action. The array should only be larger than 1 if you're creating a multi-action entry. Multi-action entries need to provide 1 string for every action the entry has.</p> <p><b>char* search_text</b> - The text which the user can search for to find this widget.</p> <p><b>char* actions[]</b> - The array of actions for the entry. An action is the text given to a mode's <b>exec()</b> function when the user selects an entry. Multi-action entries need to provide 1 action string for every action the entry has.</p> <p><b>size_t action_count</b> - The number of actions the entry will have.</p>  </dd> 
<dt><b>void wofi_insert_widgets(struct mode* mode)</b></dt> 
<dd>This will requery the mode for more widgets. <p><b>struct mode* mode</b> - The <b>struct mode*</b> given to your mode's <b>init()</b> function.</p>  </dd> 
<dt><b>char* wofi_get_dso_path(struct mode* mode)</b></dt> 
<dd>Returns the path to this mode's DSO if it's an external mode, returns NULL otherwise. <p><b>struct mode* mode</b> - The <b>struct mode*</b> given to your mode's <b>init()</b> function.</p>  </dd> 
<dt><b>bool wofi_allow_images(void)</b></dt> 
<dd>Returns true if the user enabled images, false otherwise.  </dd> 
<dt><b>bool wofi_allow_markup(void)</b></dt> 
<dd>Returns true if the user enabled pango markup, false otherwise.  </dd> 
<dt><b>uint64_t wofi_get_image_size(void)</b></dt> 
<dd>Returns the user specified image size, 32 by default. Wofi will scale images for you, this is just informational and is not required but can be helpful if multiple sizes are available.  </dd> 
<dt><b>bool wofi_mod_shift(void)</b></dt> 
<dd>Returns true if the user was holding shift when selecting an entry, false otherwise.  </dd> 
<dt><b>bool wofi_mod_control(void)</b></dt> 
<dd>Returns true if the user was holding control when selecting an entry, false otherwise.  </dd> 
<dt><b>void wofi_term_run(const char* cmd)</b></dt> 
<dd>Runs the provided cmd in a terminal emulator. The following order is used for picking a terminal emulator: The user specified terminal, kitty, alacritty, wezterm, foot, termite, gnome-terminal, weston-terminal. If none of these can be found execution will fail. <p><b>const char* cmd</b> - The command to run, this is invoked by doing <b>term -- cmd</b>.</p>  </dd> 
<dt><b>void wofi_exit(void)</b></dt> 
<dd>This function is how you should call to exit wofi. It checks the status given and only sets a custom exit code if you pass EXIT_SUCCESS. If you call the libc exit() function then the custom exit code will always be used even if an error should be reported</dd>
</dl>
