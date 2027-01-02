---
title: "wofi-widget-builder(3)"
name: "wofi-widget-builder"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wofi-widget-builder/"
description: "wofi – Widget builder API functions"
---

<p>wofi – Widget builder API functions</p>
 <h2>DESCRIPTION</h2>
<p>The functions documented here are used for building custom widgets with more power and flexibility than previously allowed. They are defined in wofi_widget_builder_api.h</p>

<dl> 
<dt><b>struct widget_builder* wofi_widget_builder_init(struct mode* mode, size_t actions)</b></dt> 
<dd>Creates multiple widget builders. The number of builders created is specified by actions and is returned as an array. <p><b>struct mode* mode</b> - The <b>struct mode*</b> given to your mode's <b>init()</b> function.</p> <p><b>size_t actions</b> - The number of builders to create</p>  </dd> 
<dt><b>void wofi_widget_builder_set_search_text(struct widget_builder* builder, char* search_text)</b></dt> 
<dd>Sets the search text for the widget specified by the builder <p><b>struct widget_builder* builder</b> - The builder that contains the widget to set the search text for</p> <p><b>char* search_text</b> - The text to set as the search text</p>  </dd> 
<dt><b>void wofi_widget_builder_set_action(struct widget_builder* builder, char* action)</b></dt> 
<dd>Sets the action for the widget specified by the builder <p><b>struct widget_builder* builder</b> - The builder that contains the widget to set the action for</p> <p><b>char* action</b> - The text to set as the action</p>  </dd> 
<dt><b>void wofi_widget_builder_insert_text(struct widget_builder* builder, char* text, ...)</b></dt> 
<dd>Inserts text into the widget specified by the builder <p><b>struct widget_builder* builder</b> - The builder that contains the widget to add the text to</p> <p><b>char* text</b> - The text to add to the widget</p> <p><b>...</b> - The names of the CSS classes for this text. The class that will be assigned is .mode_name-css_name where mode_name is the name of the mode, i.e. drun etc. This should have a NULL sentinel</p>  </dd> 
<dt><b>void wofi_widget_builder_insert_text_with_list(struct widget_builder* builder, char* text, struct wl_list* classes)</b></dt> 
<dd>Inserts text into the widget specified by the builder <p><b>struct widget_builder* builder</b> - The builder that contains the widget to add the text to</p> <p><b>char* text</b> - The text to add to the widget</p> <p><b>struct wl_list* classes</b> - The names of the CSS classes for this text. The class that will be assigned is .mode_name-css_name where mode_name is the name of the mode, i.e. drun etc. This list should contain struct css_class nodes.</p>  </dd> 
<dt><b>void wofi_widget_builder_insert_image(struct widget_builder* builder, GdkPixbuf* pixbuf, ...)</b></dt> 
<dd>Inserts an image into the widget specified by the builder <p><b>struct widget_builder* builder</b> - The builder that contains the widget to add the image to</p> <p><b>GdkPixbuf* pixbuf</b> - The image to add to the widget</p> <p><b>...</b> - The names of the CSS classes for this image. The class that will be assigned is .mode_name-css_name where mode_name is the name of the mode, i.e. drun etc. This should have a NULL sentinel</p>  </dd> 
<dt><b>void wofi_widget_builder_insert_image_with_list(struct widget_builder* builder, GdkPixbuf* pixbuf, struct wl_list* classes)</b></dt> 
<dd>Inserts an image into the widget specified by the builder <p><b>struct widget_builder* builder</b> - The builder that contains the widget to add the image to</p> <p><b>GdkPixbuf* pixbuf</b> - The image to add to the widget</p> <p><b>struct wl_list* classes</b> - The names of the CSS classes for this image. The class that will be assigned is .mode_name-css_name where mode_name is the name of the mode, i.e. drun etc. This list should contain struct css_class nodes.</p>  </dd> 
<dt><b>struct widget_builder* wofi_widget_builder_get_idx(struct widget_builder* builder, size_t idx)</b></dt> 
<dd>Gets the widget_builder at the provided index in the array <p><b>struct widget_builder* builder</b> - The array of builders to get the builder from</p> <p><b>size_t idx</b> - The index in the array to get</p>  </dd> 
<dt><b>struct widget* wofi_widget_builder_get_widget(struct widget_builder* builder)</b></dt> 
<dd>Constructs a new widget from the specified builder, the widget can be returned by <b>struct widget* get_widget(void)</b> <p><b>struct widget_builder* builder</b> - The builder to construct a widget for</p>  </dd> 
<dt><b>void wofi_widget_builder_free(struct widget_builder* builder)</b></dt> 
<dd>Frees the specified builder <p><b>struct widget_builder* builder</b> - The builder to free</p> </dd>
</dl>
