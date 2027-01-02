---
title: "EMBOSS::GUI(3)"
name: "emboss-gui"
section: "3"
letter: "e"
url: "/docs/linux/man/3-emboss-gui/"
description: "EMBOSS::GUI – provide web-based access to EMBOSS"
---

<p>EMBOSS::GUI – provide web-based access to EMBOSS</p> <h2>AUTHOR</h2>
<p>Luke McCarthy &lt;lukem@gene.pbi.nrc.ca&gt;</p> <h2>SYNOPSIS</h2>
<pre><code>  use EMBOSS::GUI;
  $emboss = EMBOSS::GUI-&gt;new();
  
  $emboss-&gt;intro_page;
  $emboss-&gt;about_page;
  $emboss-&gt;menu_page;
  $emboss-&gt;app_page;
  $emboss-&gt;help_page;
  $emboss-&gt;default_page;</code></pre><h2>DESCRIPTION</h2>
<p>EMBOSS::GUI provides a simple web-based interface to the EMBOSS suite of bioinformatics tools. The distribution should have included a sample CGI script that wraps the module appropriately.</p>
<p>Alternatively, EMBOSS::GUI can be used to gather information about the local EMBOSS installation. Public methods for that purpose are described below:</p>
<dl> 
<dt>new(%args)</dt> 
<dd>Returns a new EMBOSS::GUI object. <p>%args is a hash of optional named arguments. The following arguments are %recognized:</p> </dd>
</dl> <dl> 
<dt>html =&gt; $object</dt> 
<dd>Specifies an alternative HTML renderer object to use when generating the web interface. See EMBOSS::GUI::XHTML for the methods the replacement object must implement.</dd>
</dl> 
<dl> 
<dt><b>go()</b></dt> 
<dd>Process CGI arguments and display the corresponding page.</dd> 
<dt><b>intro_page()</b></dt> 
<dd>Generates an introductory page describing EMBOSS and the GUI.</dd> 
<dt><b>about_page()</b></dt> 
<dd>Generates a page describing the local EMBOSS configuration, including the version and filesystem location of each perl module required by the GUI.</dd> 
<dt><b>menu_page()</b></dt> 
<dd>Generates the main menu page.</dd> 
<dt><b>app_page()</b></dt> 
<dd>Generates the application-specific input page or runs an EMBOSS application and generates the output page.</dd> 
<dt><b>help_page()</b></dt> 
<dd>Generates the application-specific manual page.</dd> 
<dt><b>output_page()</b></dt> 
<dd>Generates the application output page, or a placeholder page if the application is still running.</dd> 
<dt><b>default_page()</b></dt> 
<dd>Generates a default page according to the current configuration.</dd> 
<dt><b>frameset_page()</b></dt> 
<dd>Generates a page that sets up the menu and main content frames.</dd> 
<dt><b>apps()</b></dt> 
<dd>Returns a list of available EMBOSS applications. Each element of the list is a reference to an array containing the name and description of an application.</dd> 
<dt><b>groups()</b></dt> 
<dd>Returns a list of application groups. Each element of the list is a reference to an array containing the name of the group and a list of applications belonging to that group (each application is in turn a reference to an array as described in <b>apps()</b> above.) Note that an individual application can appear in multiple groups.</dd> 
<dt>is_excluded($subject)</dt> 
<dd>Returns true if the subject is being excluded from public display, false otherwise. <p>$subject is the name of an application or application group as it appears in the output from wossname.</p> </dd> 
<dt><b>databases()</b></dt> 
<dd>Returns a list of available databases. Each element of the list is the name of a database, suitable for use in a USA.</dd>
</dl> <h2>BUGS</h2>
<p>None that I know of...</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 Luke McCarthy. All rights reserved. This program is free software. You may copy or redistribute it under the same terms as Perl itself.</p>
