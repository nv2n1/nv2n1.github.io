---
title: "PDF::Builder::ViewerPreferences(3)"
name: "pdf-builder-viewerpreferences"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-builder-viewerpreferences/"
description: "PDF::Builder::ViewerPreferences – How the PDF should be displayed or printed"
---

<p>PDF::Builder::ViewerPreferences – How the PDF should be displayed or printed</p> <h2>METHODS</h2>
<p>This has been split out from preferences() in PDF::Builder.</p> <h3>new</h3>
<pre>    $self = $class-&gt;new($pdf)
</pre>

<p>Creates a new ViewerPreferences object from a PDF::Builder object.</p> <h3>get_preferences</h3>
<pre>    %preferences = $self-&gt;get_preferences()
</pre>

<p>Returns a hash containing all of the viewer preferences that are defined in the PDF.</p> <h3>get_preference</h3>
<pre>    $value = $self-&gt;get_preference($name)
</pre>

<p>Returns the value of the specified viewer preference if present, or &quot;undef&quot; if not.</p> <h3>set_preferences</h3>
<pre>    $self-&gt;set_preferences(%values)
</pre>

<p>Sets one or more viewer preferences, as described in the preferences section below.</p> <h2>PREFERENCES</h2>
<p>Viewer Preferences describe how the document should be presented on screen or in print. Not all PDF viewers will respect these preferences.</p>
<p>Boolean preferences default to false and take (or return) 0 or 1 as arguments.</p>
<p>Bounding Box preferences take (or return) one of &quot;media_box&quot;, &quot;crop_box&quot;, &quot;bleed_box&quot;, &quot;trim_box&quot;, or &quot;art_box&quot;.</p>
<dl> 
<dt>hide_toolbar (boolean)</dt> 
<dd>A flag specifying whether to hide the tool bars when the document is active.</dd> 
<dt>hide_menubar (boolean)</dt> 
<dd>A flag specifying whether to hide the menu bar when the document is active.</dd> 
<dt>hide_window_ui (boolean)</dt> 
<dd>A flag specifying whether to hide the user interface elements in the document's window (such as scroll bars and navigation controls), leaving only the document's contents displayed.</dd> 
<dt>fit_window (boolean)</dt> 
<dd>A flag specifying whether to resize the document's window to fit the size of the first displayed page.</dd> 
<dt>center_window (boolean)</dt> 
<dd>A flag specifying whether to position the document's window in the center of the screen.</dd> 
<dt>display_doc_title (boolean)</dt> 
<dd>A flag specifying whether the window's title bar should display the document title taken from the Title entry of the document information directory. If false, the title bar should instead display the name of the PDF file containing the document.</dd> 
<dt>non_full_screen_page_mode (name)</dt> 
<dd>The document's page mode, specifying how to display the document on exiting full-screen mode. Options are the same as &quot;page_mode&quot; in PDF::Builder, except that the &quot;attachments&quot; and &quot;full_screen&quot; options aren't supported.</dd> 
<dt>direction ('l2r' or 'r2l')</dt> 
<dd>The predominant reading order for text (left-to-right or right-to-left). <p>This entry has no direct effect on the document's contents or page numbering but may be used to determine the relative positioning of pages when displayed side-by-side or printed n-up.</p> </dd> 
<dt>view_area (bounding box)</dt> 
<dd>The name of the page boundary representing the area of a page that shall be displayed when viewing the document on the screen.</dd> 
<dt>view_clip (bounding box)</dt> 
<dd>The name of the page boundary to which the contents of a page shall be clipped when viewing the document on the screen.</dd> 
<dt>print_area (bounding box)</dt> 
<dd>The name of the page boundary representing the area of a page that shall be rendered when printing the document.</dd> 
<dt>print_clip (bounding box)</dt> 
<dd>The name of the page boundary to which the contents of a page shall be clipped when printing the document.</dd> 
<dt>print_scaling ('none' or 'app_default')</dt> 
<dd>The page scaling option that shall be selected when a print dialog is displayed for this document. &quot;none&quot; represents no page scaling, and &quot;app_default&quot; represents the reader's default print scaling.</dd> 
<dt>duplex ('simplex', 'duplex_short', or 'duplex_long')</dt> 
<dd>The paper handling option that shall be used when printing the file from the print dialog. The duplex values represent whether the page should be flipped on its short edge or long edge, respectively.</dd> 
<dt>pick_tray_by_pdf_size (boolean)</dt> 
<dd>A flag specifying whether the PDF page size shall be used to select the input paper tray. This setting influences only the preset values used to populate the print dialog presented by the reader.</dd> 
<dt>print_page_rage (an array of integer pairs)</dt> 
<dd>The page numbers used to initialize the print dialog box when the file is printed. The array shall contain an even number of integers to be interpreted in pairs, with each pair specifying the first and last pages in a sub-range of pages to be printed. The first page of the PDF file shall be denoted by 1.</dd> 
<dt>num_copies (integer)</dt> 
<dd>The number of copies that shall be printed when the print dialog is opened for this file.</dd>
</dl>
