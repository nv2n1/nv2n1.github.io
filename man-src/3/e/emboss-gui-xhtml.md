---
title: "EMBOSS::GUI::XHTML(3)"
name: "emboss-gui-xhtml"
section: "3"
letter: "e"
url: "/docs/linux/man/3-emboss-gui-xhtml/"
description: "EMBOSS::GUI::XHTML – generate HTML for EMBOSS::GUI"
---

<p>EMBOSS::GUI::XHTML – generate HTML for EMBOSS::GUI</p> <h2>AUTHOR</h2>
<p>Luke McCarthy &lt;lukem@gene.pbi.nrc.ca&gt;</p> <h2>SYNOPSIS</h2>
<p>Not for public consumption. Use EMBOSS::GUI instead.</p><h2>DESCRIPTION</h2>
<p>EMBOSS::GUI::XHTML generates the HTML required by EMBOSS::GUI. The appearance of EMBOSS::GUI can be customized by editing or replacing the default style sheet. There is very little that cannot be accomplished in this way. If new HTML is absolutely required, simply create a new module that provides the methods described below and specify the new module in the EMBOSS::GUI constructor.</p>
<p>Public methods are described below:</p>
<dl> 
<dt>new(%args)</dt> 
<dd>Returns a new EMBOSS::GUI::XHTML object. <p>%args is a hash of optional named arguments. The following arguments are %recognized:</p> </dd>
</dl> <dl> 
<dt>static =&gt; $boolean</dt> 
<dd>If $boolean is true, the generated HTML will assume that, where possible, the pages of the interface have been generated statically and will be linked appropriately. See also the mkstatic script in the EMBOSS::GUI distribution.</dd> 
<dt>frames =&gt; $boolean</dt> 
<dd>If $boolean is true, the generated HTML will assume that the main menu is in its own frame and doesn't have to be added to each page.</dd> 
<dt>script_url =&gt; $url</dt> 
<dd>Specifies the URL of the main EMBOSS::GUI CGI script. This parameter is required if static pages are generated, otherwise the URL will be determined from the CGI environment.</dd> 
<dt>style_url =&gt; $url</dt> 
<dd>Specifies the URL of the style sheet to use.</dd> 
<dt>image_url =&gt; $url</dt> 
<dd>Specifies a URL prefix to place before image links.</dd> 
<dt>manual_url =&gt; $url</dt> 
<dd>Specifies a URL prefix to place before manual links. This prefix is only used if static pages are generated.</dd>
</dl> 
<dl> 
<dt><b>intro_page()</b></dt> 
<dd>Generates an introductory page describing EMBOSS and the GUI.</dd> 
<dt>menu_page(@entries)</dt> 
<dd>Generates the main menu page. <p>@entries is either a list of applications as returned by <b>EMBOSS::GUI::apps()</b>, or a list of groups as returned by <b>EMBOSS::GUI::groups()</b>.</p> </dd> 
<dt>input_page($acd, $hide_optional)</dt> 
<dd>Generates the application-specific input page. <p>$acd is an EMBOSS::ACD object that describes the application.</p> <p>$hide_optional is a boolean value that determines whether optional parameters (also called additional parameters in the EMBOSS documenation) will appear in the input page.</p> </dd> 
<dt>input_page($output_dir)</dt> 
<dd>Generates an output page based on the contents of the specified directory. <p>$output_dir is a directory containing the output of an EMBOSS application.</p> </dd> 
<dt>manual_page($app, $manual)</dt> 
<dd>Generates the application-specific manual page. <p>$app is the name of the application.</p> <p>$manual_html is the full text of the HTML application manual.</p> </dd> 
<dt>default_output_page($refresh_delay)</dt> 
<dd>Generates the default output page to be used as a placeholder until the application has finished running and the actual output is available. <p>$refresh_delay is the number of seconds to wait between page reloads.</p> </dd> 
<dt>error_page(@error)</dt> 
<dd>Generates an error page. <p>@error is the text of the error message. All elements of the list are joined into a single string, so this method has the same syntax as print, warn, die, etc.</p> </dd> 
<dt><b>frameset_page()</b></dt> 
<dd>Generates a page that sets up the menu and main content frames.</dd>
</dl> <h2>BUGS</h2>
<p>If the user has asked to see only required fields, sections containing only optional fields will still be visible, even though the fields they contain are hidden. Fixing this requires better section handling in EMBOSS::ACD.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 Luke McCarthy. All rights reserved. This program is free software. You may copy or redistribute it under the same terms as Perl itself.</p>
